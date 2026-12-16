# bounty-settlement-contract

Ledger for the Sledged bug bounty programme. Tracks submissions and routes
settled payouts using the values in payout.json.

## Payouts
Payout routing is recorded in `payout.json`; the settlement job reads it at
disbursal time.
