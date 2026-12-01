import pytest

from ledgerline.fees import FeeSplit
from ledgerline.ledger import Entry, Ledger, LedgerImbalanceError


def test_balanced_posting_is_recorded():
    ledger = Ledger()
    ledger.post_charge("ch_1", "m_1001", FeeSplit(gross=1000, fee=29, net=971))
    assert ledger.balance("revenue:processing_fees") == -29
    assert ledger.balance("payable:merchant:m_1001") == -971


def test_unbalanced_posting_is_rejected():
    ledger = Ledger()
    with pytest.raises(LedgerImbalanceError):
        ledger.post([Entry("cash:clearing", 100), Entry("revenue:processing_fees", -99)], "bad")
