"""
Load NHS England RTT "Incomplete Provider" monthly Excel files into SQLite.

Put this script in the same folder as your downloaded files, e.g.
    Incomplete-Provider-Sep26-XLSX-9M-ojyW5x.xlsx
(no renaming needed). Then run:  python load_data.py
Output:    nhs_rtt.db  (table: rtt)
"""
import glob
import re
import sqlite3

import pandas as pd

SHEET = "Provider"

# Map the (whitespace-normalised) Excel headers to clean column names
COLUMN_MAP = {
    "Region Code": "region_code",
    "Provider Code": "provider_code",
    "Provider Name": "provider_name",
    "Treatment Function Code": "specialty_code",
    "Treatment Function": "specialty",
    "Total number of incomplete pathways": "total_pathways",
    "Total within 18 weeks": "within_18_weeks",
    "% within 18 weeks": "pct_within_18_weeks",
    "Average (median) waiting time (in weeks)": "median_wait_weeks",
    "92nd percentile waiting time (in weeks)": "p92_wait_weeks",
    "Total 52 plus weeks": "waiting_52_plus",
    "Total 65 plus weeks": "waiting_65_plus",
    "Total 78 plus weeks": "waiting_78_plus",
    "% 52 plus weeks": "pct_52_plus",
}

TEXT_COLS = ["region_code", "provider_code", "provider_name", "specialty_code", "specialty"]


def clean(text):
    """Collapse line breaks and repeated spaces in a header cell."""
    return re.sub(r"\s+", " ", str(text)).strip()


MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], start=1)}


def get_month(path):
    """Turn a file name containing e.g. 'Sep26' into '2026-09'."""
    m = re.search(r"-(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)(\d{2})-", path, re.I)
    if not m:
        raise ValueError(f"Could not work out the month from the file name: {path}")
    return f"20{m.group(2)}-{MONTHS[m.group(1).lower()]:02d}"


def load_month(path):
    month = get_month(path)
    raw = pd.read_excel(path, sheet_name=SHEET, header=None)

    # Find the header row (the row containing "Region Code" in any column)
    header_row = None
    for i in range(len(raw)):
        if any(clean(cell) == "Region Code" for cell in raw.iloc[i]):
            header_row = i
            break
    if header_row is None:
        raise ValueError(f"Could not find the header row in {path}")

    headers = [clean(h) for h in raw.iloc[header_row]]
    df = raw.iloc[header_row + 1:].copy()
    df.columns = headers
    df = df.loc[:, ~df.columns.duplicated()]

    # Keep only the columns we know about (ignores the hidden weekly columns)
    keep = [c for c in COLUMN_MAP if c in df.columns]
    df = df[keep].rename(columns=COLUMN_MAP)

    # Drop blank or footer rows
    df = df[df["provider_code"].notna()]

    # Turn the "-" placeholders into proper blanks (NULL) in the number columns
    for col in df.columns:
        if col not in TEXT_COLS:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df.insert(0, "month", month)
    return df


def main():
    files = sorted(glob.glob("[Ii]ncomplete-[Pp]rovider-*.xlsx"), key=get_month)
    if not files:
        raise SystemExit("No files found. Check the file names and that you are in the right folder.")

    frames = []
    for f in files:
        print("Reading", f)
        frames.append(load_month(f))

    data = pd.concat(frames, ignore_index=True)

    con = sqlite3.connect("nhs_rtt.db")
    data.to_sql("rtt", con, if_exists="replace", index=False)
    con.close()

    print(f"\nDone. Loaded {len(data):,} rows from {len(files)} files into nhs_rtt.db (table: rtt).")


if __name__ == "__main__":
    main()
