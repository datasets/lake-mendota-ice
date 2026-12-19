"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
pkg = {
    "name": "lake-mendota-ice",
    "title": "Lake Mendota Ice Cover since 1855",
    "description": "Lake Mendota in Madison, Wisconsin, now stays frozen about 76 days a winter, down from 114 in the second half of the 1800s: it freezes about two weeks later and thaws about two weeks earlier. Freeze-over date, thaw date and days of ice cover for every winter since 1852-53, one of the longest lake-ice records in North America, from the Wisconsin State Climatology Office.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "Lake Mendota ice", "Lake Mendota freeze date", "Lake Mendota ice-on ice-off", "Madison lake ice history",
        "lake ice cover climate change", "Wisconsin lake freeze thaw dates", "days of ice cover per winter",
        "Lake Mendota frozen 2026", "longest lake ice record", "Wisconsin State Climatology Office", "ice-out dates", "lake ice phenology",
    ],
    "licenses": [{"name": "other-pd", "title": "Freeze and thaw dates are facts, not copyrightable in the US; the Wisconsin State Climatology Office states no licence (UW-Madison copyright notice on the site). Credit the State Climatology Office.",
                  "path": "https://climatology.nelson.wisc.edu/first-order-station-climate-data/madison-climate/lake-ice/history-of-ice-freezing-and-thawing-on-lake-mendota/"}],
    "sources": [{"title": "Wisconsin State Climatology Office (University of Wisconsin-Madison), History of Ice Freezing and Thawing on Lake Mendota",
                 "path": "https://climatology.nelson.wisc.edu/first-order-station-climate-data/madison-climate/lake-ice/history-of-ice-freezing-and-thawing-on-lake-mendota/"}],
    "upkeep": {"mode": "living", "refresh": "weekly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
               "gate": {"resources": {"winters": {"key": ["winter"], "maxKeyLoss": 0, "minRows": 170},
                                      "freeze-periods": {"key": ["winter", "freeze_date"], "maxKeyLoss": 0, "minRows": 175}}}},
    "resources": [
        {"path": "data/lake-mendota-ice-winters.csv", "name": "winters", "title": "Lake Mendota ice, one row per winter since 1852-53",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("winter", "string", "Winter, e.g. 2025-26."),
             F("start_year", "integer", "Year the winter starts (2025 for 2025-26)."),
             F("freeze_date", "date", "First freeze-over date of the winter (blank if not recorded)."),
             F("thaw_date", "date", "Final thaw date of the winter (blank if not recorded, or not yet thawed)."),
             F("ice_days", "integer", "Days of ice cover in the winter, as the Climatology Office gives them (all freeze-over periods together)."),
             F("freezes", "integer", "Number of freeze-over periods recorded (some winters freeze, thaw and freeze again)."),
             F("ice_days_10_winter_avg", "number", "Average days of ice cover over this and the nine previous winters (blank unless all ten have a day count)."),
         ], "primaryKey": ["winter"]}},
        {"path": "data/lake-mendota-ice-periods.csv", "name": "freeze-periods", "title": "Lake Mendota freeze-over periods, one row per freeze and thaw",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("winter", "string", "Winter, e.g. 2024-25."),
             F("freeze_date", "date", "Freeze-over date (blank if not recorded)."),
             F("thaw_date", "date", "Thaw date (blank if not recorded, or not yet thawed)."),
         ]}},
    ],
    "views": [{
        "name": "ice-days",
        "title": "Lake Mendota is frozen about 40 days less each winter than in the 1800s",
        "description": "Days of ice cover on Lake Mendota, Madison, Wisconsin, each winter since 1855-56 (dots) and the 10-winter average (line). The average fell from about 114 days in 1855-1899 to 76 in the last ten winters.",
        "resourceName": "winters",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 45,
            "x": {"tickFormat": "d", "label": "Winter starting"},
            "y": {"grid": True, "label": "Days of ice cover", "domain": [0, 170]},
            "marks": [
                {"type": "dot", "x": "start_year", "y": "ice_days", "fill": "#93c5fd", "r": 2.5, "filter": [{"field": "ice_days", "notNull": True}]},
                {"type": "line", "x": "start_year", "y": "ice_days_10_winter_avg", "stroke": "#1e3a8a", "strokeWidth": 2.5, "tip": False, "filter": [{"field": "ice_days_10_winter_avg", "notNull": True}]},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
