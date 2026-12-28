# Security — Blood Presence

The spell declares one capability: standard input and output. It practices what it reads — its own stance is `Host,Stdio`, class `stdio`.

Its limit is stated in its own card: this is a source scan. It renders what a program declares in the source it is fed. It cannot see a binary built from different source, a service reached by indirection the scan rules do not cover, or a compiler defect — and the upstream project states the ownership checker has known defects. Treat the card as a readable summary that agrees with the compiler's wiring where both were checked, never as a substitute for the wiring itself.

Blood is an early pre-alpha language with unaudited cryptography/TLS. This spell uses no cryptographic function; its digest is the FNV-1a fold — a fingerprint for comparison, not a signature. It holds no keys, signs nothing, and moves no money.
