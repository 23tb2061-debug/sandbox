from pathlib import Path
import csv

print('Hello from the AI branch!')
path = Path(__file__).resolve().parents[1] / 'data' / 'sample.csv'
with path.open(encoding='utf-8', newline='') as f:
    for row in csv.DictReader(f):
        print(row['item'], row['value'])
