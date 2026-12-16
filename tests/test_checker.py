import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from really_free_checker import check_offer


class TestCheckOffer(unittest.TestCase):
    def test_truly_free_english(self):
        r = check_offer("Free $100 credits, no card required, no deposit")
        self.assertEqual(r.verdict, "truly_free")
        self.assertEqual(r.score, 100)

    def test_truly_free_chinese(self):
        r = check_offer("完全免费，无需绑卡，无需入金")
        self.assertEqual(r.verdict, "truly_free")

    def test_deposit_is_not_really_free(self):
        r = check_offer("Deposit $50 to unlock your free bonus")
        self.assertEqual(r.verdict, "not_really_free")

    def test_trading_volume_is_not_really_free(self):
        r = check_offer("免费空投，完成交易量要求后领取")
        self.assertEqual(r.verdict, "not_really_free")

    def test_trial_with_card_is_conditional(self):
        r = check_offer("Free 30-day trial, credit card required, auto-renews")
        self.assertEqual(r.verdict, "conditional")
        self.assertLess(r.score, 70)

    def test_invite_chain_chinese(self):
        r = check_offer("免费领取额度，邀请3位好友解锁")
        self.assertEqual(r.verdict, "conditional")
        self.assertTrue(any("inviting" in c for c in r.conditions))

    def test_no_free_claim_is_unclear(self):
        r = check_offer("Our new pricing starts at $20 per month")
        self.assertEqual(r.verdict, "unclear")

    def test_empty_is_unclear(self):
        self.assertEqual(check_offer("").verdict, "unclear")

    def test_evidence_quotes_text(self):
        r = check_offer("Free bonus, deposit required")
        self.assertTrue(r.evidence)


if __name__ == "__main__":
    unittest.main()
