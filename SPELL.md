# Blood Presence — the spell

**Status:** Cast

## Purpose

The runtime stance, worn openly. A Blood program declares every service it may touch in its source — Blood Presence reads that source and renders the **stance card**:

```
PRESENCE services=Host,Stdio class=stdio digest=17368314680039028062
STANCE clean
```

## The card

- **Classes:** `pure` (no services — the kernels), `stdio` (Stdio/Host only), `io` (filesystem, environment, time…), `open` (network present).
- **Law flags** — shapes the house does not stand in: `net_with_fs` (the exfiltration shape), `net_with_env` (the secret-stealer's shape).
- **Digest:** the stance's fingerprint — Mark of Blood's fold over the canonical service list. Same stance, same digest; the stance drifts, the digest moves.

## Scan rules

- The scan stops at the first test block: tests are the sparring ring — they name forbidden shapes as fixtures — not the stance.
- `IoError` is ignored: it rides in `fails {}` clauses as the error type, not a service.
- The scan is byte-wise (multi-byte comment characters demand it).

## Honest limit

This is a source scan — a readable card. The compiler's own service wiring remains the proof. The card tells you what a program *declares*; it is evidence about the source, not a cage around a binary built from other source.

## The court's presence

At the cast, `presence.py court` scanned every cast spell in the org: every program stood in the same presence — `Host,Stdio`, class `stdio`, one shared digest `17368314680039028062`, all STANCE clean. The book has grown since; the scan is re-runnable, and its claim is only ever as wide as its last run.

## The web surface

The repo also carries the spell's core as a zero-import wasm module (`web/`, built by `build.sh`) for the SanguineOS Wave 1 Hand Tools.
