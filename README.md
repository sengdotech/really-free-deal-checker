# Really Free? Deal Checker 真免費？優惠真假檢查器

**"Free $100 credits!" — really free, or free\*?**

Paste any Chinese or English deal, airdrop, AI-tool offer or "free" promotion,
and get a verdict in seconds: **truly free**, **conditional**,
**not really free**, or **unclear** — with a really-free score (0–100) and the
exact evidence phrases that triggered it.

- 🌐 **Live demo:** https://muse.ai/s/you-hui-zhen-jia-jian-cha-qi-dxu6nxqxxgxi5xpxn/_xy2qxzERgg4hiLeKqIm0KMgCVVwrWC4QxF3-ONeqWw
- 🧪 Zero login, zero dependencies, works offline as a CLI/library.

## Why

"Free" offers routinely hide the real price: a deposit, a trading-volume
requirement, a card-bound trial that auto-renews, an invite chain, credits
that can never be withdrawn, or an in-person-only check-in. This project
names those conditions explicitly, in both English and Chinese, so people
can decide before they sign up, deposit, or hand over a card.

## Quick start

```bash
python really_free_checker.py "Free $100 credits, no card required"
# Verdict: truly_free  (really-free score: 100/100)

python really_free_checker.py "免费领取100美元额度，邀请3位好友解锁，需绑卡"
# Verdict: conditional  (really-free score: 20/100)
#   - requires a bank/credit card
#   - requires inviting other people
#   - credits, not withdrawable cash

echo "Deposit $50 and trade to unlock your free bonus" | python really_free_checker.py -
# Verdict: not_really_free  (really-free score: 40/100)
```

As a library:

```python
from really_free_checker import check_offer

result = check_offer("Free 30-day trial, credit card required, auto-renews")
print(result.verdict, result.score, result.conditions)
```

## What it checks

| Condition | Examples (EN / 中文） |
|---|---|
| Requires a deposit | deposit, top up / 入金、充值、首充 |
| Requires trading volume | trading volume / 交易量、刷量 |
| Payment first / minimum spend | pay first / 先付款、最低消费 |
| Free trial, not free forever | free trial / 试用 |
| Card required | credit card / 绑卡 |
| Invite chain | invite, referral / 邀请好友、拉人 |
| In-person only | check-in only / 现场、到店 |
| Credits, not cash | non-withdrawable / 额度、不能提现 |
| New users only | new users only / 新用户 |
| Limited time / spots | limited spots / 名额有限 |
| Identity verification | KYC / 实名 |
| Subscription / auto-renew | auto-renew / 自动续费 |

Negations are handled: "no card required" and 「无需绑卡」 do **not**
trigger the card rule.

## Status

- v1 shipped December 2026 during the Merry Shipmas open-build hackathon;
  public demo live, peer tester feedback received and being incorporated.
- Maintained solo by [@sengdotech](https://github.com/sengdotech), who also
  publishes verified free-deal checks publicly as
  [@SengdoTech on X](https://x.com/SengdoTech).
- Roadmap: more condition patterns (region locks, gas-fee traps, points
  expiry), a JSON output mode, and a browser extension.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Contributing

False positives and missed traps are the most valuable reports — see
[CONTRIBUTING.md](CONTRIBUTING.md). Please include the exact offer text.

## License

[MIT](LICENSE)
