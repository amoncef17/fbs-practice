import csv
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    with (root / 'data_dictionary.csv').open(encoding='utf-8', newline='') as source:
        dictionary = csv.DictReader(source)
        fields = dictionary.fieldnames
        rows = list(dictionary)

    matches = [
        row for row in rows
        if row['table'] == 'customers' and row['column'] == 'annual_income_gbp'
    ]
    if len(matches) != 1:
        raise ValueError(f'Expected one dictionary entry, found {len(matches)}.')

    report = root / 'outputs' / 'session_01' / 'data_quality_report.csv'
    report.parent.mkdir(parents=True, exist_ok=True)
    with report.open('w', encoding='utf-8', newline='') as output:
        writer = csv.DictWriter(output, fieldnames=fields, lineterminator='\n')
        writer.writeheader()
        writer.writerows(matches)

    print(f'Dictionary rows before filtering: {len(rows)}. Rows in the report: {len(matches)}.')


if __name__ == '__main__':
    main()
