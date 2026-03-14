Lambda Event Handler

Python tool to validate and normalize cloud events for:

USER_SIGNUP – validates user info and generates a welcome email subject

PAYMENT – validates payment, calculates fee and net amount

FILE_UPLOAD – validates file info and assigns storage class

Includes a local runner (run_local.py) to test all events. Outputs clean JSON for valid events or errors for invalid events.

How to run
python run_local.py --all

Files

handler.py – main Lambda handler implementation

run_local.py – runs all events locally

events/ – sample event JSON files

expected_outputs/ – expected output for valid events

run_proof.txt – proof of running the tool
