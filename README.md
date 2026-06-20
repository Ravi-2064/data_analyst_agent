# AI Data Visualizer

Cursor agent project for CSV analysis and interactive dashboards, powered by the `csv-data-analyst` skill.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

1. Drop CSV files into `data/`
2. In Cursor Agent mode, ask: **"Analyze data/sales.csv — monthly revenue trend and top products"**
3. The agent loads the `csv-data-analyst` skill when you mention CSV analysis or tabular data

## Profile a file manually

```powershell
python scripts/profile_csv.py data/your_file.csv
```

## Sample data

A sample dataset is included at `data/sample_sales.csv` for testing.

## Outputs

Generated charts and reports go in `reports/`.
