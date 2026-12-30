"""Clean a raw Titanic CSV and write data/titanic_cleaned.csv.

Usage:
    python clean_data.py path/to/titanic.csv
"""
from pathlib import Path
import sys
import pandas as pd

if len(sys.argv) < 2:
    raise SystemExit("Usage: python clean_data.py path/to/raw_titanic.csv")

source = Path(sys.argv[1])
if not source.exists():
    raise SystemExit(f"Input file not found: {source}")

df = pd.read_csv(source)
df.columns = [str(c).strip() for c in df.columns]
df = df.drop_duplicates().copy()

# Standardize common Titanic column names.
rename = {
    "PassengerId": "PassengerId", "passengerid": "PassengerId",
    "Pclass": "Pclass", "pclass": "Pclass",
    "Sex": "Sex", "sex": "Sex", "Gender": "Sex",
    "Age": "Age", "age": "Age", "Fare": "Fare", "fare": "Fare",
    "Survived": "Survived", "survived": "Survived",
    "SibSp": "SibSp", "Parch": "Parch", "Embarked": "Embarked"
}
df = df.rename(columns={c: rename[c] for c in df.columns if c in rename})

for col in ["Age", "Fare"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        if df[col].notna().any():
            df[col] = df[col].fillna(df[col].median())

for col in ["Sex", "Embarked"]:
    if col in df.columns:
        df[col] = df[col].astype("string").str.strip().str.title()
        if df[col].notna().any():
            df[col] = df[col].fillna(df[col].mode().iloc[0])

if "Survived" in df.columns:
    df["Survived"] = pd.to_numeric(df["Survived"], errors="coerce")
    df = df.dropna(subset=["Survived"])
    df["Survived"] = df["Survived"].astype(int)

out = Path(__file__).parent / "data" / "titanic_cleaned.csv"
out.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(out, index=False)
print(f"Saved {len(df)} cleaned rows to {out}")
