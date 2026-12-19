"""Build data/lake-mendota-ice-winters.csv (one row per winter) and data/lake-mendota-ice-periods.csv (one row per
freeze-over period; some winters freeze, thaw and freeze again) from the State Climatology Office's table.

Days of ice cover are as the page gives them (the total for the winter, written on one of its rows). Winters with a
freeze date but no thaw yet (the current winter) get a blank thaw date and blank days.

    python3 scripts/build.py
"""
import csv, datetime, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DASH = {"", "–", "-", "—"}


def cells(row):
    return [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip() for x in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, re.S)]


def date(s, winter):
    if s in DASH:
        return None
    m = re.fullmatch(r"([A-Z][a-z]+)\.? (\d{1,2})", s)
    if not m:
        raise SystemExit(f"unexpected date {s!r} in {winter}")
    month = datetime.datetime.strptime(m[1][:3], "%b").month
    return datetime.date(int(winter[:4]) + (month < 7), month, int(m[2]))


def main():
    t = (ROOT / "archive" / "lake-mendota-ice.html").read_text(encoding="utf-8", errors="replace")
    table = re.findall(r"<table.*?</table>", t, re.S)[0]
    rows = [cells(r) for r in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S)]
    if rows[0] != ["Winter", "Freeze-Over Date", "Thaw Date", "Days of Ice Cover"]:
        raise SystemExit(f"unexpected header {rows[0]}")
    periods, winters = [], {}
    for winter, fr, th, days in rows[1:]:
        if not re.fullmatch(r"\d{4}-\d{2}", winter) or (int(winter[:4]) + 1) % 100 != int(winter[5:]):
            raise SystemExit(f"unexpected winter {winter}")
        f, h = date(fr, winter), date(th, winter)
        periods.append({"winter": winter, "freeze_date": f or "", "thaw_date": h or ""})
        w = winters.setdefault(winter, {"winter": winter, "start_year": int(winter[:4]), "freeze_date": None, "thaw_date": None, "ice_days": "", "freezes": 0})
        if days.strip():
            if w["ice_days"] != "":
                raise SystemExit(f"two day counts for {winter}")
            w["ice_days"] = int(days)
        w["freezes"] += 1 if f else 0
        w["freeze_date"] = min(x for x in (w["freeze_date"], f) if x) if (w["freeze_date"] or f) else None
        w["thaw_date"] = max(x for x in (w["thaw_date"], h) if x) if (w["thaw_date"] or h) else None
        if f and not h:
            w["open"] = True  # frozen again (or still frozen): no final thaw yet
    out = sorted(winters.values(), key=lambda w: w["start_year"])
    years = [w["start_year"] for w in out]
    if years != list(range(years[0], years[-1] + 1)):
        raise SystemExit("gap in winters")
    for i, w in enumerate(out):
        if w.pop("open", False) and int(w["start_year"]) > 1854:
            w["thaw_date"] = None
        w["freeze_date"] = w["freeze_date"] or ""
        w["thaw_date"] = w["thaw_date"] or ""
        last = [x["ice_days"] for x in out[max(0, i - 9): i + 1] if x["ice_days"] != ""]
        w["ice_days_10_winter_avg"] = round(sum(last) / 10, 1) if len(last) == 10 else ""
    (ROOT / "data").mkdir(exist_ok=True)
    for name, data in (("lake-mendota-ice-winters.csv", out), ("lake-mendota-ice-periods.csv", sorted(periods, key=lambda p: (p["winter"], str(p["freeze_date"]))))):
        with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as fh:
            wr = csv.DictWriter(fh, fieldnames=list(data[0].keys()), lineterminator="\n")
            wr.writeheader()
            wr.writerows(data)
    print(len(out), "winters,", len(periods), "periods")


if __name__ == "__main__":
    main()
