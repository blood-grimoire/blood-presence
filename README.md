<p align="center"><img src="assets/logo.png" alt="Blood Presence" width="280"></p>

# Blood Presence

**Status:** ✅ CAST — built and verified 2026-12-25
**Capabilities:** `std.sys.Stdio` only — it practices what it reads.

The runtime stance, worn openly. A Blood program declares every service it may touch in its source — Blood Presence reads that source and renders the **stance card**:

```
PRESENCE services=Host,Stdio class=stdio digest=17368314680039028062
STANCE clean
```

- **Classes:** `pure` (no services — the kernels), `stdio` (Stdio/Host only), `io` (filesystem, environment, time…), `open` (network present)
- **Law flags** — shapes the house does not stand in: `net_with_fs` (the exfiltration shape), `net_with_env` (the secret-stealer's shape)
- **Digest:** the stance's fingerprint — Mark of Blood's fold over the canonical service list. Same stance, same digest; the stance drifts, the digest moves

Scan rules: the scan stops at the first test block (tests are the sparring ring — they name forbidden shapes as fixtures — not the stance), and `IoError` is ignored (it rides in `fails {}` clauses as the error type, not a service). Honest limit: this is a source scan — a readable card. The compiler's own service wiring remains the proof.

## The court's presence (2026-12-25)

`presence.py court` scans every cast spell in the org. The result is the house's whole claim on one line, nine times over: **every program in the book stands in the same presence — `Host,Stdio`, class `stdio`, one shared digest `17368314680039028062`, all STANCE clean.** Nothing in the book can read a file, read the environment, or touch the network — and now there is a tool that reads the book and says so.

## Receipts

- `blood check` ok · `blood lint` 0 findings · `blood test` **4/4** — pure kernels, stdio spells, both law flags, digest stability and drift
- Court scan: 9/9 programs present and accounted for; the Python cross-check **AGREEs on all nine cards**
- The build itself caught two scan truths worth the price: multi-byte comment characters demand a byte-wise scan, and a naive scan reads test fixtures and error types as services

## The law

Blood is early pre-alpha: no backward compatibility before 1.0, an ownership checker with known gaps, unaudited cryptography/TLS. Everything in this org is **laboratory work** — no keys, no payments, no production, no real secrets. Claims are only what the receipts show.
