def test_record():
    from bounty.ledger import record
    assert record(1, 100)["amount"] == 100
