# The World in One Day — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/caothiquynh26-source/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/caothiquynh26-source/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

make.fun bounty: https://make.fun/bounty/news-image-20261206

A one-page newspaper front page that sums up Sunday 6 December
2026 in a single image: six stories plus an "also today" strip.
Every headline was checked against at least two independent news
sources and confirmed to belong to 6 December 2026 (or to Saturday
5 December as Sunday's morning papers carry it) before it was
drawn. See `news06-headlines.md` for the verification notes.

![The World in One Day — 6 December 2026](entry.png)

## The six stories

1. **Execution carried out: first US military execution in 65
   years** — Nidal Hasan, 56, was executed by firing squad at
   1.17 p.m. local time on Saturday at Fort Hood, Texas, for killing
   13 soldiers in 2009. The first US military execution since 1961,
   and the first by firing squad since 1945. *(US Army, AP,
   Military.com, Army Times, NPR)*
2. **Tunnel fire kills 26 in China** — A truck fire inside the
   Jikeng Tunnel on the Shenyang–Haikou Expressway late on Friday
   killed 26 people and injured 25; 47 vehicles were involved.
   *(Xinhua, AFP, CCTV, BBC)*
3. **Eight hostages killed as troops end mine siege** — Eight
   captives — one Australian, two South Africans and five
   Pakistanis — were killed after militants stormed Barrick's Reko
   Diq camp in Balochistan on Friday. Troops killed all seven
   attackers and evacuated more than 1,000 workers. *(Associated
   Press, Ground News, NewsCentralTV)*
4. **Riyadh targeted for a third straight night** — Saudi-led
   forces intercepted a ballistic missile aimed at the Riyadh region
   early on Saturday, the third night in a row the capital has been
   targeted. A separate strike hit a Red Sea port pier; nobody was
   hurt. *(Reuters, Pakistan Point, Al Arabiya)*
5. **F-16 down near Hormuz; pilot rescued by drone boat** — A US
   F-16 went down near the Strait of Hormuz on Friday. The pilot
   ejected near Oman and was picked up by an uncrewed drone boat, in
   good condition. What brought the jet down is under investigation.
   *(Aviation Week, CBS News, US Central Command, Institute for the
   Study of War, Xinhua)*
6. **Bitcoin sinks to $43,230** — Bitcoin fell below $50,000 on
   Friday for the first time since August 2024, down more than 60%
   from its $126,000 peak. A US quantum warning set off the rout.
   *(Finnhub live price 6 Dec 00:34 UTC, Reuters, The Block)*

Also today: Chess — Game 10 today in Geneva, Sindarov leads Gukesh
5.5–3.5; Doha Forum, day two in Doha.

## How it works

`build_image.py` (Python 3, Pillow) draws the front page as
`entry.png` (1024×1024, under 1 MiB). `main.py` (standard library
only, no network) validates the PNG — signature, IHDR, every
chunk's CRC, IEND — and copies it to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png`). Running `build_image.py` twice
produces byte-identical output, and running `main.py` twice writes
byte-identical copies.

```sh
python3 build_image.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
