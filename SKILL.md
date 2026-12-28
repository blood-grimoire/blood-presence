# Blood Presence — agent brief

You call this spell through the Python host `presence.py` or by piping source to the binary `blood_presence`. You never modify the spell.

## Call

```
python3 presence.py scan <file.blood>   # the stance card for one program
python3 presence.py court               # scan every cast spell in the org
blood_presence < source.blood           # the binary alone, source on stdin
```

## Output

Two lines: `PRESENCE services=<list> class=<class> digest=<fold>` and `STANCE clean` — or the law flags the stance earns.

## Rules for the caller

- The card reports what the source *declares*. The compiler's wiring is the proof; the card is the readable summary. Say which one you are standing on.
- A digest is comparable, not meaningful: same digest, same stance; different digest, the stance moved. It does not say the new stance is worse.
- Never present a court scan's result beyond the run you actually made.
