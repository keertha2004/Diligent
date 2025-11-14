# econ-cursor-demo

Synthetic economic data pipeline inspired by the structure of the Diligent analytics project. The repo ships with deterministic generators, SQLite ingestion, and ready-to-run SQL analysis so you can demo an end-to-end data workflow inside Cursor.

## Project structure

```
data/
  *.csv                # generated economic indicators
data_generation/
  generate_all.py      # master script that creates five datasets
scripts/
  ingest_sqlite.py     # loads CSVs into sqlite database and runs join query
sql/
  join_query.sql       # sample join across key indicators
README.md
```

## Prerequisites

- Python 3.10+
- pip-installed dependencies: `pandas`, `numpy`
- SQLite CLI available on your PATH (bundled with most Python installs)

Install deps quickly:

```bash
python -m pip install --upgrade pip
pip install pandas numpy
```

## Run the full workflow

Execute the pipeline from the repo root:

```bash
python data_generation/generate_all.py
python scripts/ingest_sqlite.py
```

The first command emits five CSV files under `data/`. The second command builds `econ_data.db` with one table per dataset and automatically executes the join query, displaying results for 2010-2020.

**Optional:** To run the SQL query manually (e.g., for custom analysis), use:
- **PowerShell:** `Get-Content sql/join_query.sql | sqlite3 econ_data.db`
- **Bash/Git Bash:** `sqlite3 econ_data.db < sql/join_query.sql`

## SQLite query preview

`sql/join_query.sql` retrieves the joined `year`, `gdp_value`, `inflation_rate`, and `employment_rate` slices for the 2010-2020 window. Results are ordered chronologically so downstream notebooks or dashboards can plot directly.

## Git workflow

Use the standard sequence to wire this repo to GitHub:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<your-user>/econ-cursor-demo.git
git push -u origin main
```

Replace `<your-user>` with your GitHub handle when creating the remote repository.
