"""Ingest generated economic CSV files into a SQLite database."""
from __future__ import annotations

from pathlib import Path
import sqlite3

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "econ_data.db"

TABLES = {
    "gdp": "gdp.csv",
    "inflation": "inflation.csv",
    "employment": "employment.csv",
    "interest_rates": "interest_rates.csv",
    "population": "population.csv",
}


def ingest() -> None:
    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data directory {DATA_DIR} does not exist. Run the generators first.")

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        for table, csv_name in TABLES.items():
            csv_path = DATA_DIR / csv_name
            if not csv_path.exists():
                raise FileNotFoundError(f"Missing CSV file: {csv_path}")

            df = pd.read_csv(csv_path)
            df.to_sql(table, conn, if_exists="replace", index=False)
            conn.commit()
            print(f"Loaded {csv_name} into table {table}")

        _print_join_results(conn)

    print(f"SQLite database ready at {DB_PATH}")


def _print_join_results(conn: sqlite3.Connection) -> None:
    query = """
    SELECT
        gdp.year,
        gdp.gdp_value,
        inflation.inflation_rate,
        employment.employment_rate
    FROM gdp
    INNER JOIN inflation ON gdp.year = inflation.year
    INNER JOIN employment ON gdp.year = employment.year
    WHERE gdp.year BETWEEN 2010 AND 2020
    ORDER BY gdp.year ASC;
    """
    result_df = pd.read_sql_query(query, conn)
    print("\nEconomic snapshot (2010-2020):")
    print(result_df.to_string(index=False))


if __name__ == "__main__":
    ingest()
