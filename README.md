# SCI App

Seed-driven app for managing Talks, Scriptures, and Citations content. This repository includes CSV files that bootstrap the application's initial data.

## Overview
- Purpose: Provide structured seed data for the app to ingest and use in development or initial production setup.
- Seeds: Three CSVs under `sci-app/data/` — `seed_talks.csv`, `seed_scriptures.csv`, and `seed_citations.csv`.
- Format: UTF-8 CSV with a header row; quoted fields for text that may contain commas.

## Repository Layout
- `sci-app/`:
  - `data/`
    - `seed_talks.csv`
    - `seed_scriptures.csv`
    - `seed_citations.csv`

## CSV Conventions
- Encoding: UTF-8 with BOM discouraged.
- Header row: Present and stable; downstream code should match on header names.
- Text with commas: Wrap in quotes (e.g., `"Talk, Part 1"`). Escape quotes inside text by doubling them (e.g., `He said ""go"""`).
- Dates/times: Prefer ISO-8601 (e.g., `2024-09-15` or `2024-09-15T10:30:00Z`).
- URLs: Absolute HTTP(S) when possible.

## Using the Seeds
The exact seeding command depends on your app. Common patterns you can adapt:

- Python example (pseudo): read CSVs with `csv.DictReader` and upsert into your datastore.
- Node example (pseudo): use `csv-parse`/`papaparse` and insert via your ORM/driver.

If you already have a seed script or CLI, document it here. For example:

```
# Example placeholders — replace with your actual commands
python scripts/seed.py --talks sci-app/data/seed_talks.csv --scriptures sci-app/data/seed_scriptures.csv --citations sci-app/data/seed_citations.csv

# or
npm run seed
```

## Validation Tips
- Spot-check: Open each CSV and confirm header names and a few rows.
- Lint: Run a quick validator to catch malformed rows (e.g., mismatched quotes, wrong column count).
- Idempotency: Ensure your seed process can run multiple times without duplicating rows.

## Contributing
- Propose changes to CSV headers in a PR so downstream code can be updated in sync.
- Keep CSVs small and readable; consider splitting very large datasets.

## Next Steps
- Add the actual seeding command(s) you use.
- Document the expected columns for each CSV (names, types, and required/optional).
- Link to any application code that reads these files.

