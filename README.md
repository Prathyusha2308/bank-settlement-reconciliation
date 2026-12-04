# Bank Settlement Reconciliation

Reconcile authorization and settlement extracts by payment ID with integer cents. Preserve missing payments on either side and classify amount differences.

## Run

Use Python 3.12+ and SQLite 3.39+ (included with most Python 3.12 distributions). Run `python demo.py` inside this folder. The script checks its output before printing it. See [example output](example-output.txt). All data is synthetic.

## Scope

This local demo illustrates the transformation and its edge cases. Cloud deployment and orchestration are outside this demo.
