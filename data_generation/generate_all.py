"""Generate synthetic economic datasets for the econ-cursor-demo project."""
from __future__ import annotations

from pathlib import Path
from typing import Callable

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
YEARS = np.arange(2000, 2025)
RNG = np.random.default_rng(2025)


def _ensure_data_dir() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def _generate_gdp() -> pd.DataFrame:
    base = 12000  # billions USD
    trend = base * (1.03 ** (YEARS - YEARS[0]))
    noise = RNG.normal(0, 400, size=YEARS.size)
    values = trend + noise
    return pd.DataFrame({"year": YEARS, "gdp_value": values.round(2)})


def _generate_inflation() -> pd.DataFrame:
    inflation = RNG.normal(2.4, 0.8, size=YEARS.size)
    inflation = np.clip(inflation, 0.5, 5.5)
    return pd.DataFrame({"year": YEARS, "inflation_rate": inflation.round(2)})


def _generate_employment() -> pd.DataFrame:
    employment = RNG.normal(63, 2.5, size=YEARS.size)
    employment = np.clip(employment, 55, 70)
    return pd.DataFrame({"year": YEARS, "employment_rate": employment.round(2)})


def _generate_interest_rates() -> pd.DataFrame:
    interest = RNG.normal(3.0, 1.2, size=YEARS.size)
    interest = np.clip(interest, 0.2, 8.0)
    return pd.DataFrame({"year": YEARS, "interest_rate": interest.round(2)})


def _generate_population() -> pd.DataFrame:
    base = 282  # millions of people
    trend = base + 1.2 * (YEARS - YEARS[0])
    noise = RNG.normal(0, 1.0, size=YEARS.size)
    population = trend + noise
    return pd.DataFrame({"year": YEARS, "population_millions": population.round(2)})


def _write_csv(df: pd.DataFrame, filename: str) -> None:
    path = DATA_DIR / filename
    df.to_csv(path, index=False)
    print(f"Saved {filename} with {len(df)} rows to {path.relative_to(Path.cwd())}")


def generate_all() -> None:
    _ensure_data_dir()
    datasets: dict[str, Callable[[], pd.DataFrame]] = {
        "gdp.csv": _generate_gdp,
        "inflation.csv": _generate_inflation,
        "employment.csv": _generate_employment,
        "interest_rates.csv": _generate_interest_rates,
        "population.csv": _generate_population,
    }

    for filename, generator in datasets.items():
        df = generator()
        _write_csv(df, filename)


if __name__ == "__main__":
    generate_all()
