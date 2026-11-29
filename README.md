# The World Today — Sunday 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kui123456789/makefun-news-image-29/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kui123456789/makefun-news-image-29/reward.svg)](https://make.fun/c/news-image-20261129)

One image summing up the world news of Sunday 29 November 2026, for the
[make.fun](https://make.fun/c/news-image-20261129) competition
`news-image-20261129`.

## The five stories

1. **Spain votes in a snap election** — Spaniards vote for a new
   parliament; polls point to a PP–Vox majority that could end eight
   years of Socialist rule. (Reuters, first reported 29 Nov 2026)
2. **Beijing: reunification “cannot be stopped”** — China responds to
   Taiwan's local elections, in which the ruling DPP doubled the
   counties it controls but lost the Taipei mayoral race.
   (Reuters, 29 Nov 2026)
3. **Netanyahu and Eisenkot meet today** — Israel's prime minister offers
   his rival the first turn as premier in a unity government to break
   the post-election deadlock. (Reuters; the meeting is 29 Nov, the
   offer was first reported 28 Nov)
4. **Race day at the Qatar Grand Prix** — George Russell starts on pole
   ahead of champion Kimi Antonelli in Formula 1's penultimate race of
   the season at Lusail. (Reuters; race 29 Nov, pole position 28 Nov)
5. **Mets lock up Benge for $130m** — New York agrees an eight-year,
   $130 million extension with young outfielder Carson Benge.
   (Archynetys live wire, first reported 29 Nov 2026)

Only stories that happened, or were first reported, on 29 November 2026
were used. Two stories that dominated the morning wires — the Los Angeles
earthquake and the Afghanistan school explosion — both happened on
28 November and were left out on purpose.

## How it was made

`draw.py` draws the image from scratch with Pillow: a navy header naming
the day, five rows, each with its own original flat illustration, a
headline and one line of explanation, and a footer stating every story's
first-report date and source. `main.py` (standard library only) copies
the shipped `entry.png` to the output directory, so two runs write
identical bytes.

## Run it

```sh
python3 draw.py          # re-render entry.png (needs Pillow)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

## Licence

MIT — see [LICENSE](LICENSE).
