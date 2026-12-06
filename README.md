# news-image-20261206-main

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/xszee/news-image-20261206-main/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/xszee/news-image-20261206-main/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image summing up the world's news of **Sunday 6 December 2026**:
30 sourced stories across all 6 continents, in a newspaper front page.

## What is in the picture

- **3 lead stories** — the first US military execution since 1961 (Fort Hood
  firing squad), the siege at Barrick's Reko Diq gold mine in Pakistan ending
  with 8 hostages dead, and the tunnel fire in Fujian, China, that killed 26.
- **12 panels** — the Saudi coalition's reply to the Houthis, the friendly-fire
  probe into the F-16 lost near Hormuz, the UK spy chief's 600,000 Russian
  dead, the Democrats' Iran-war leverage, China's satellite missile-intercept
  test, the AI-found flaws in web cryptography, Nvidia's delayed 10-Q, TSMC's
  fifth Arizona fab, Trump's 300% tariff warning, Mangione's "not a hero"
  letter, the ICE shooting in San Antonio, and Guterres warning of "global
  impunity" at the Doha Forum.
- **Today's diary** — the Abu Dhabi Grand Prix finale, Premier League derby
  Sunday (Spurs-Arsenal, Newcastle-Sunderland, Everton-Fulham), the Doha Forum
  closing, Karol G's third night in Bogota, and Palmeiras v Gremio in Brasilia.
- **9 briefs** (stories 22–30), a world map pinning the 15 lead and panel
  stories, a numbers bar, and a **DATE CHECK** strip naming the big near-misses
  that were deliberately left out because they happened on other days
  (Buffett's death, the Bolton sentence, the Sarov fire, the Waltz appointment
  and the John Wayne forest renaming on 4 Dec; the Fujairah tanker attack on
  5 Dec; the 258-seat House majority on 22 Nov; the Shenzhen summit on
  19–21 Nov; the BioWare closure on 21 Oct).

Every story happened, or was first reported, on 6 December 2026 in some
time zone. Scenes are editorial illustrations drawn for this page, not
photographs. `research.md` in the build work directory lists every story
with its source and the date it was verified against.

## Files

- `entry.png` — the entry: 1024×1024 PNG, 173,963 bytes.
- `main.ts` — copies `entry.png` to the output directory (Node 22, stdlib
  only). It resolves the picture from its own file URL, so it works from
  any working directory, and chmods the copy to 0644.
- `render.py` — the script that draws the front page from the researched
  stories (Pillow, no network, deterministic).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=vc8zjzcm&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
