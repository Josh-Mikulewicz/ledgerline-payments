from ledgerline.settlement import Charge, run_settlement


def test_settlement_totals_payouts_per_merchant():
    charges = [
        Charge("ch_1", "m_1001", 1000),
        Charge("ch_2", "m_1001", 4999),
        Charge("ch_3", "m_1002", 2000),
    ]
    payouts = run_settlement(charges)
    assert payouts == {"m_1001": 971 + 4854, "m_1002": 1930}
