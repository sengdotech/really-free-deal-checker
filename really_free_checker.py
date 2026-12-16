"""Really Free? Deal Checker — classify whether a "free" offer is really free.

Paste any Chinese or English deal/offer text and get a verdict, a
really-free score (0-100), and the evidence phrases that triggered it.

Verdicts:
    truly_free        no conditions found
    conditional       free, but with conditions (trial, card, invite, ...)
    not_really_free   requires deposit / trading volume / payment
    unclear           not enough information in the text

No dependencies. Python 3.9+.

CLI:
    python really_free_checker.py "Free $100 credits, no card required"
    echo "免费领取，邀请3位好友解锁" | python really_free_checker.py -
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field

# (pattern, label, score penalty, hard_fail)
RULES: list[tuple[str, str, int, bool]] = [
    # Requires money in -> not really free
    (r"deposit|入金|充值|存入|首充|top[ -]?up", "requires a deposit", 60, True),
    (r"trading volume|交易量|刷量|trade (?:at least|\$)|合约交易", "requires trading volume", 60, True),
    (r"pay(?:ment)? (?:required|first)|先付款|付费解锁|购买后", "requires payment first", 60, True),
    (r"minimum (?:spend|purchase)|最低消费|满\d+元?减", "minimum spend required", 45, True),
    # Conditional
    (r"free trial|试用|試用|trial period", "free trial, not free forever", 35, False),
    (r"credit card|绑卡|綁卡|银行卡|card required|add (?:a )?card", "requires a bank/credit card", 30, False),
    (r"invite|邀请|邀請|referral|拉人|好友助力", "requires inviting other people", 30, False),
    (r"in[ -]person|现场|現場|到店|check[ -]?in only|签到领取", "in-person / check-in only", 25, False),
    (r"credits? (?:only|not cash)|额度|額度|不能提现|不可提現|non[ -]?withdrawable", "credits, not withdrawable cash", 20, False),
    (r"new users? only|新用户|新用戶|首单|首單", "new users only", 15, False),
    (r"limited (?:time|spots)|限时|限時|名额有限|名額有限|先到先得", "limited time / limited spots", 10, False),
    (r"kyc|实名|實名|identity verification|身份验证", "identity verification required", 15, False),
    (r"subscription|订阅|訂閱|auto[ -]?renew|自动续费|自動續費", "subscription / auto-renew", 30, False),
]

FREE_SIGNALS = [
    r"no card required", r"no credit card", r"无需绑卡", r"無需綁卡",
    r"no deposit", r"无需入金", r"無需入金", r"completely free",
    r"完全免费", r"完全免費", r"no strings", r"无条件", r"無條件",
]

FREE_WORDS = re.compile(r"free|免费|免費|白嫖|0元|零元|贈送|赠送|送你", re.IGNORECASE)


@dataclass
class Result:
    verdict: str
    score: int
    evidence: list[str] = field(default_factory=list)
    conditions: list[str] = field(default_factory=list)

    def summary(self) -> str:
        lines = [f"Verdict: {self.verdict}  (really-free score: {self.score}/100)"]
        for c in self.conditions:
            lines.append(f"  - {c}")
        return "\n".join(lines)


def check_offer(text: str) -> Result:
    """Classify one offer text. Evidence phrases are quoted from the text."""
    if not text or not text.strip():
        return Result("unclear", 0, conditions=["empty text"])
    if not FREE_WORDS.search(text):
        return Result("unclear", 0, conditions=["no 'free' claim found in the text"])

    score = 100
    evidence: list[str] = []
    conditions: list[str] = []
    hard_fail = False

    for pattern, label, penalty, is_hard in RULES:
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            # "no card required" must not trigger the card rule, etc.
            window = text[max(0, m.start() - 12):m.start()].lower()
            if re.search(r"\bno\s*$|无需|無需|不用|免$", window):
                continue
            score -= penalty
            evidence.append(m.group(0))
            conditions.append(label)
            hard_fail = hard_fail or is_hard

    for pattern in FREE_SIGNALS:
        if re.search(pattern, text, re.IGNORECASE):
            score = min(100, score + 10)
            evidence.append(re.search(pattern, text, re.IGNORECASE).group(0))

    score = max(0, min(100, score))
    if hard_fail:
        verdict = "not_really_free"
    elif conditions:
        verdict = "conditional"
    else:
        verdict = "truly_free"
    return Result(verdict, score, evidence, conditions)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    text = sys.stdin.read() if argv[1] == "-" else " ".join(argv[1:])
    print(check_offer(text).summary())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
