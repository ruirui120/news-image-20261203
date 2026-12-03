# news-image-20261203 — The world in one day: 3 December 2026

One image that sums up 3 December 2026 in six headlines:

1. **Buffett dies at 96** — Warren Buffett has died at 96.
2. **Kim in Beijing** — Kim Jong Un arrives in Beijing by armoured train, his first state visit in 15 years.
3. **China space weapon test** — Reuters reports an October Chinese orbital space-weapons test, confirmed by the Pentagon.
4. **Alaska quake 7.5** — a magnitude 7.5 earthquake strikes the Aleutian Islands; a tsunami warning follows.
5. **Michael Caine dies at 93** — actor Michael Caine has died at 93.
6. **MSF medics killed in Gaza** — an airstrike hits a Gaza clinic; two Médecins Sans Frontières medics are killed.

## How to run

```sh
python3 main.py
```

The runner sets `MAKEFUN_OUTPUT_DIR`. The program copies the bundled
`entry.png` into that directory, byte for byte, and prints where it wrote it.

## Verification

Run it twice into a scratch directory and compare hashes: the copy's
SHA-256 matches `entry.png` exactly (252,797 bytes), and the program also
checks the copied file's size before it reports success.
