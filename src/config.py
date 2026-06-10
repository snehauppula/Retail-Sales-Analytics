from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"
FIGURES_DIR = OUTPUT_DIR / "figures"
SQL_DIR = ROOT / "sql"

RAW_CSV = DATA_DIR / "superstore.csv"
CLEAN_CSV = DATA_DIR / "superstore_clean.csv"
DATABASE = OUTPUT_DIR / "superstore.db"
