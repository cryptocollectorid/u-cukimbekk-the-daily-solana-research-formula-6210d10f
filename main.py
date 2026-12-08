"""The Daily Solana Research Formula.

Writes a practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt.

Gate: UTF-8 text, 1-600 characters, not only whitespace.
This entry is 599 characters.

Revised: tighter filters (liquidity >$75k, RugCheck >75, token age
>24h), tighter alerts (whale >$50k, briefs top 5 instead of top 10),
clearer ops wording (last-good data, page on-call).
"""

import os

FORMULA = (
    "SOLANA DAILY RESEARCH FORMULA, 06:00 UTC: "
    "1) INGEST: Helius webhooks, Birdeye price/liquidity, "
    "DexScreener new pairs, LunarCrush sentiment -> Postgres. "
    "2) FILTER: liquidity >$75k, holders >500, age >24h, mint/freeze revoked, "
    "RugCheck >75. "
    "3) RANK: 24h volume delta + smart-money buys (GMGN) + holder "
    "growth; GPT-4o-mini briefs top 5. "
    "4) ALERT: Telegram iff score>=7 AND (vol +200% or whale >$50k); "
    "4h cooldown/token, max 5/day, 18:00 digest; "
    "quiet day = digest only. "
    "5) OPS: 429 -> backoff 60s x3 then skip; missing feed -> "
    "last-good data, page on-call; LLM cap $3/day; log every run; "
    "failures page."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
