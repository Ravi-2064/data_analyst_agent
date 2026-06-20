---
name: csv-data-analyst
description: >-
  Analyzes CSV files with pandas and DuckDB: profiling, aggregations, trends,
  outliers, and insights. Use when the user asks to analyze, explore, summarize,
  visualize, or find patterns in CSV or tabular data files.
---

# CSV Data Analyst

## Workflow

Follow this order for every analysis request:

1. **Clarify the question** — Restate the business question in one sentence. If ambiguous, ask one focused question before analyzing.
2. **Load and profile** — Run `python scripts/profile_csv.py <file>` or inspect with pandas. Note row count, columns, dtypes, null rates, and date ranges.
3. **Analyze** — Run targeted queries/aggregations that answer the question. Avoid generic EDA unless the user asked for exploration.
4. **Validate** — Check sample size, null impact, outliers, and whether conclusions hold across segments.
5. **Deliver** — Executive summary → key metrics → findings → caveats → one recommended follow-up.

## Stack

- **Default:** Python + pandas for files under ~500MB
- **Large files or SQL-style queries:** DuckDB (`duckdb.sql("SELECT ... FROM read_csv_auto('path')")`)
- **Charts:** matplotlib; save to `reports/` when the user wants a file

## Rules

- Always cite the source file and row count in conclusions.
- Show null rates for columns used in metrics.
- Never invent numbers — compute them or say what's missing.
- Flag small samples (n < 30) and correlation ≠ causation when relevant.
- Do not log or echo PII columns unless the user explicitly asks.
- Prefer reproducible scripts over one-off shell one-liners for non-trivial analysis.

## Output format

```markdown
## Summary
<1-3 sentence answer>

## Key metrics
| Metric | Value |
|--------|-------|

## Findings
- ...

## Caveats
- ...

## Suggested next step
- ...
```

Use a **Canvas** when presenting 5+ metrics, multiple charts, or interactive exploration.

## Quick patterns

**Profile:**
```bash
python scripts/profile_csv.py data/your_file.csv
```

**Pandas load:**
```python
import pandas as pd
df = pd.read_csv("data/your_file.csv")
```

**DuckDB on CSV:**
```python
import duckdb
duckdb.sql("SELECT * FROM read_csv_auto('data/your_file.csv') LIMIT 5").show()
```

**Group and aggregate:**
```python
df.groupby("category")["revenue"].agg(["sum", "mean", "count"])
```

**Time trend (if date column exists):**
```python
df["date"] = pd.to_datetime(df["date"])
monthly = df.set_index("date").resample("ME")["revenue"].sum()
```

## Examples

**User:** "What's driving revenue decline in sales.csv?"
→ Profile → monthly revenue trend → breakdown by product/region → top declining segments → summary with caveats.

**User:** "Find duplicates in customers.csv"
→ Profile → check unique keys → `duplicated()` on email/id → count and sample rows.

**User:** "Compare Q1 vs Q2"
→ Parse dates → filter quarters → side-by-side metrics table → % change.
