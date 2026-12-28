# Evidence — Blood Presence

Original receipts recorded 2026-12-25 at the cast; retrofit receipts re-run fresh 2026-12-27 (Milestone 3). Toolchain: blood 0.0.23 (#304e45c1, store vintage #ce5d0f30).

- `blood check` — pass.
- `blood lint` — 0 findings.
- `blood test` — 4 of 4 pass: pure kernels, stdio spells, both law flags, digest stability and drift.
- Binary: `blood_presence`, 162,904 bytes, native ELF.
- Fixture: `fixtures/stance.blood` (a minimal Host-only program) → `PRESENCE services=Host class=stdio digest=7711844645199659343`, `STANCE clean`.
- Independent implementation: at the cast, the Python host agreed on all nine court cards; the court's nine cast programs shared one digest (17368314680039028062), all STANCE clean. The build itself caught two scan truths: multi-byte comment characters demand a byte-wise scan, and a naive scan reads test fixtures and error types as services.
- Independent review: pending. The spell stands at Cast, not Verified.
