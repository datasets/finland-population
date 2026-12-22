"""Build Finland's population, births, deaths, marriages and infant mortality every year since 1749 from
Statistics Finland's open StatFin database (PxWeb API).

Tables: kuol/12at (vital statistics and population), kuol/12aq (infant mortality, by sex), synt/12dj (live births, by sex).
Writes data/population.csv and data/births-infant-deaths-by-sex.csv.
Standard library only. Run: python3 scripts/build.py   (add --archive to also save the raw responses in archive/)
"""
import csv
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://pxdata.stat.fi/PXWeb/api/v1/en/StatFin"
UA = "DataHub (+https://datahub.io)"
YEAR, SEX, WHAT = "timeperiod_y", "sukupuoli_9_20180101", "contentscode"

# column: (Statistics Finland's code, its label, first year with a figure)
MAIN = {
    "population": ("kuol-vaesto", "Population", 1749),
    "births": ("kuol-vm01", "Live births", 1749),
    "deaths": ("kuol-vm11", "Deaths", 1749),
    "natural_increase": ("kuol-luonvalisays", "Natural increase", 1749),
    "immigration": ("kuol-vm41", "Immigration to Finland", 1945),
    "emigration": ("kuol-vm42", "Emigration from Finland", 1945),
    "net_migration": ("kuol-vm4142", "Net migration", 1945),
    "population_change": ("kuol-kokmuutos", "Total change", 1750),
    "marriages": ("kuol-vm2126_as", "Marriages", 1749),
    "divorces": ("kuol-vm3136_as", "Divorces", 1878),
}
INFANT = {
    "infant_deaths": ("vm11_0", "Infant deaths", 1866),
    "infant_mortality_rate": ("imr", "Infant mortality, per mille", 1751),
}
BIRTHS = {"births": ("synt-vm01", "Live births", 1751)}
SEXES = {"SSS": ("Total", None), "1": ("Males", "Boys"), "2": ("Females", "Girls")}


def table(tid, wanted, by_sex):
    """{(sex, year, column): value}, after checking the labels, years and starting points are the ones we expect."""
    query = [{"code": SEX, "selection": {"filter": "item", "values": list(SEXES)}}] if by_sex else []
    body = json.dumps({"query": query, "response": {"format": "json-stat2"}}).encode()
    req = urllib.request.Request(f"{API}/{tid}.px", data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                raw = r.read()
            break
        except OSError:
            if attempt == 3:
                raise
            time.sleep(10 * (attempt + 1))
    if "--archive" in sys.argv:
        (ROOT / "archive" / (tid.replace("/", "-") + ".json")).write_bytes(raw)
    time.sleep(1)
    d = json.loads(raw)
    codes = {}
    for dim in d["id"]:
        index = d["dimension"][dim]["category"]["index"]
        codes[dim] = sorted(index, key=index.get)
    assert set(d["id"]) == ({YEAR, SEX, WHAT} if by_sex else {YEAR, WHAT}), d["id"]
    labels = d["dimension"][WHAT]["category"]["label"]
    for code, label, _ in wanted.values():
        assert labels[code] == label, (tid, code, labels[code])
    if by_sex:
        assert {k: v[0] for k, v in SEXES.items()} == d["dimension"][SEX]["category"]["label"]
    years = [int(y) for y in codes[YEAR]]
    first = min(w[2] for w in wanted.values())
    assert years == list(range(first, years[-1] + 1)) and years[-1] >= 2025, (tid, years[0], years[-1])
    column = {spec[0]: (name, spec[2]) for name, spec in wanted.items()}
    out, pos = {}, 0
    # json-stat2 lists values with the last dimension changing fastest
    combos = [()]
    for dim in d["id"]:
        combos = [c + (code,) for c in combos for code in codes[dim]]
    assert len(combos) == len(d["value"])
    for combo, value in zip(combos, d["value"]):
        c = dict(zip(d["id"], combo))
        if c[WHAT] not in column:
            continue
        name, start = column[c[WHAT]]
        year = int(c[YEAR])
        if name == "infant_mortality_rate" and c.get(SEX, "SSS") != "SSS":
            start = 1866  # by sex the rate starts with the infant death counts
        assert (value is not None) == (year >= start), (tid, name, year, value)
        out[(c.get(SEX, "SSS"), year, name)] = value
    return out


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows({k: "" if v is None else v for k, v in r.items()} for r in rows)


def main():
    vital = table("kuol/12at", MAIN, False)
    infant = table("kuol/12aq", INFANT, True)
    births = table("synt/12dj", BIRTHS, True)
    v = lambda y, c: vital.get(("SSS", y, c))
    last = max(y for _, y, _ in vital)

    rows = []
    for y in range(1749, last + 1):
        r = {"year": y, **{c: v(y, c) for c in MAIN}}
        assert r["births"] - r["deaths"] == r["natural_increase"], y
        if y > 1749:
            assert r["population"] - v(y - 1, "population") == r["population_change"], y
        if y >= 1945:
            assert r["immigration"] - r["emigration"] == r["net_migration"], y
        if y >= 1751:
            assert r["births"] == births[("SSS", y, "births")], y
        # Rates use the average of the start- and end-of-year population. 1749 has no earlier figure; at the end of 1811
        # the Vyborg province joined Finland, and its births and deaths are not in that year's counts.
        base = r["population"] if y == 1749 else v(1810, "population") if y == 1811 else (v(y - 1, "population") + r["population"]) / 2
        r["birth_rate"] = round(r["births"] / base * 1000, 2)
        r["death_rate"] = round(r["deaths"] / base * 1000, 2)
        for c in INFANT:
            r[c] = infant.get(("SSS", y, c))
        rows.append(r)

    sexed = []
    last_infant = min(max(y for _, y, _ in infant), max(y for _, y, _ in births))
    for y in range(1751, last_infant + 1):
        for code, (_, sex) in SEXES.items():
            b, n, rate = births[(code, y, "births")], infant.get((code, y, "infant_deaths")), infant[(code, y, "infant_mortality_rate")]
            if n is not None:
                assert abs(n / b * 1000 - rate) < 0.06, (y, sex, n, b, rate)
            if code == "SSS":
                continue  # both sexes together are in population.csv
            sexed.append({"year": y, "sex": sex, "births": b, "infant_deaths": n, "infant_mortality_rate": rate})
        assert births[("1", y, "births")] + births[("2", y, "births")] == births[("SSS", y, "births")], y

    write("population.csv", rows)
    write("births-infant-deaths-by-sex.csv", sexed)
    print(f"{len(rows)} years 1749-{last}; {len(sexed)} year-sex rows 1751-{last_infant}")


if __name__ == "__main__":
    main()
