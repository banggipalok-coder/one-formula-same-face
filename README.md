# One Formula, Same Face: Mira Solen, 5 Slots, 5 Palette Hexes, 3 Scenes, 10 Checks

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/banggipalok-coder/one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/banggipalok-coder/one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

One reusable image formula locking face, style, and light at once: Mira Solen (age 28-32) with a 6-invariant face lock (1.35:1 oval, facial thirds 32/34/34, 3mm mole 8mm below the left eye, 70:30 left parting), a flat-gouache style lock with 5 palette hexes, and a 45-degree 3200K light lock at 3:1 key:fill. Fill only 5 slots (`{scene}`, `{action}`, `{wardrobe}`, `{prop}`, `{mood}`), keep the locks byte-identical, and run the 10-check QC list (mole drift <=2mm, iris delta-E <6, palette delta-E <=8, catchlight at 10 o'clock) before keeping any image. The same locks are instantiated in 3 scenes: Lisbon tram 08:00, Kyoto market 17:30, Reykjavik harbour 21:00.

## Run

```bash
python3 main.py [output_dir]
```

Writes `entry.txt` (3122 chars, 36 lines) to `$MAKEFUN_OUTPUT_DIR`, else the argument, else `/output`, else `./output`; validates locks, slots, palette discipline, scenes, and QC thresholds, compares against the committed `entry.txt`, and prints `RESULT PASS` (exit 0) or `RESULT FAIL` (exit 1). Python 3.13 standard library only; deterministic.

MIT licensed. See `LICENSE`.
