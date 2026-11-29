# TypeSafe Jev local-runtime vendor response

**Checked:** 2026-11-29 Asia/Ho_Chi_Minh (UTC+07:00)

**Source:** owner mailbox thread **“Inquiry: authentic local Jev runtime and deployment terms”**.
The response was received from `support@typesafe.ai` at `2026-11-28T23:07:15Z`
(2026-11-29 06:07:15 ICT) and was addressed to `noobtan77@gmail.com`.
The message was authenticated by Gmail with passing SPF, DKIM, and DMARC
results. No BTC data, credentials, API keys, or private project artifacts were
included in the inquiry or reply.

## Vendor finding

TypeSafe Support states that Jev is currently available only through the
hosted TypeSafe API. It also states that TypeSafe cannot provide an
on-premises, VPC, or local package that runs without calls to TypeSafe
services.

This is a direct vendor response to the exact local-runtime question. It closes
the current local-deployment gate for this project: an authentic Jev runtime
that can run fully offline is not available through the contacted TypeSafe
support channel. The response does not provide local-use terms, a runtime
manifest, or model-weight hashes because no local package is offered.

## Project decision

- Keep authentic Jev identified as **hosted TypeSafe Jev** only.
- Keep the hosted Jev call as an opt-in, synthetic, paper-only connectivity
  seam. It must not receive BTC packets, MiniRAG citations, credentials, or
  private project data.
- Finish and verify the local backend completely before any deployment work:
  local model identity, pinned runtime and artifacts, persistence/replay,
  resource limits, health and egress checks, and typed failure/abstention
  behavior.
- Keep the local Qwen assessor explicitly named as Qwen, not Jev. Do not use
  hosted Jev output to train, tune, or evaluate that substitute.
- Reopen the local Jev question only if TypeSafe later supplies a new written
  offer and a vendor-authenticated runtime/weight manifest.

See the [live hosted probe evidence](../evidence/jev-hosted-synthetic-connectivity-2026-11-29.json),
[BTC MiniRAG/Jev boundary](../BTC-MINIRAG-JEV-EVIDENCE-PATH.md), and
[next-work handoff](../NEXT-WORK-HANDOFF.md).
