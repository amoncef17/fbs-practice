# Assessment checklist

Use these items to check a data-quality report: Codex's, a colleague's or your own.

For each item, mark: met / not met / not relevant. Write one line of evidence.

## Data quality

1. **Row meaning.** The output states what one row means in each table.
2. **Counts.** Rows and distinct IDs are reported. Duplicates are found and explained.
3. **Missing values.** Missing values are counted for each column used. The treatment is stated.
4. **Ranges and units.** Each numeric column is checked against a plausible range, and impossible values are counted. Units are checked against the data dictionary: per cent or decimal, £ or £ thousands or £ million.
5. **Joins.** The expected number of rows is stated before the join. The actual number is compared with it. Unmatched records are counted.
6. **Time.** Each value is known at the point of prediction (see `data_dictionary.csv`). In a time series, every period appears once.
