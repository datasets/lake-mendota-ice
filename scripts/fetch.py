"""Download the Wisconsin State Climatology Office's Lake Mendota ice history page into archive/.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = "https://climatology.nelson.wisc.edu/first-order-station-climate-data/madison-climate/lake-ice/history-of-ice-freezing-and-thawing-on-lake-mendota/"


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read()
    if b"Freeze-Over Date" not in body or b"1855-56" not in body:
        raise SystemExit("page has no ice table")
    (ROOT / "archive" / "lake-mendota-ice.html").write_bytes(body)


if __name__ == "__main__":
    main()
