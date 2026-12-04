# Bank Settlement Reconciliation

Reconcile authorization and settlement extracts by payment ID with integer cents. Preserve missing payments on either side and classify amount differences.

## Run

Use Python 3.12+ and SQLite 3.39+ (included with most Python 3.12 distributions). Run `python demo.py` inside this folder. The script checks its output before printing it. See [example output](example-output.txt). All data is synthetic.

## Verified sample results

Join by payment ID and keep every ID from both sources. Amounts are stored in cents.

| Payment | Ledger | Settlement | Result |
|---|---:|---:|---|
| A | 1,000 | 1,000 | Matched |
| B | 750 | 700 | Amount mismatch |
| C | 500 | — | Ledger only |
| D | — | 900 | Settlement only |

## Scope

This local demo illustrates the transformation and its edge cases. Cloud deployment and orchestration are outside this demo.
