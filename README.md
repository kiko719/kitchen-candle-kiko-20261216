# Frost Over Dark Wood - an inspired-by Mahogany Teakwood candle

[![bounty](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/kiko719/kitchen-candle-kiko-20261216/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/kiko719/kitchen-candle-kiko-20261216/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

An original DIY scented-candle recipe inspired by Mahogany Teakwood, built
only from its public notes (rich mahogany, black teakwood, dark oak, frosted
lavender) - never the proprietary formula. Frosted lavender is the cold
opening over dark woods; amounts are weighable and add up (200 g wax + 20 g
fragrance at a 10% load = 220 g pour).

## Output

`main.py` (Python standard library only) writes this exact text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), 987 characters:

```
Frost Over Dark Wood - an inspired-by Mahogany Teakwood candle

My own blend from the public notes only, not the proprietary formula: frosted lavender opens cold, then rich mahogany, black teakwood and dark oak settle warm and dry.

You need 200 g soy container wax and 20 g fragrance oil, a 10% load on the wax: 7 g rich mahogany oil, 6 g black teakwood oil, 4 g frosted lavender oil, 3 g dark oak oil (parts add up to 20 g). Plus one tabbed CD-12 cotton wick (~1 g) and a 240 ml heat-safe jar (~7 cm wide). Total pour: 200 + 20 = 220 g.

1. Stick the wick at the jar's centre; hold it straight with a clothespin on the rim.
2. Melt wax in a jug in simmering water to 75 C, never direct flame.
3. Off heat, cool to 65 C; stir in the oils slowly for 2 minutes to bind.
4. Pour near 57 C, slowly down the side; tap out bubbles, leave overnight.
5. Cure 7-10 days before first burn, so the woods deepen.

Safety: trim wick to 6 mm before each burn, max 4 hours, never leave it unattended.
```

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
