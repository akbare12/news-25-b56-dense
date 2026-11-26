# THE WORLD TODAY — Wednesday, 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b56-dense/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b56-dense/reward.svg)](https://make.fun/bounty/news-image-20261125)

A dense front page with **50 stories across 10 regions** for Wednesday, 25 November 2026.

## Top stories

1. **Trump tariffs hit 14 partners, China faces 20%** — Washington sets new tariffs on 14 trading partners, with goods from China facing 20%.
2. **AI chip selloff: Kospi plunges 6.16% to 4,697.51** — Samsung falls 9.87% and SK Hynix drops 11.05% in a broad AI-chip rout.
3. **Shenzhou-24 carries first foreign astronaut to Tiangong** — Pakistan's Muhammad Zeeshan Ali joins China's space station crew.

Also inside: the Bogor gold mine collapse (9 dead, 17 trapped) and COP31 opening in Antalya. Every card carries a number badge, a region label and a status letter: C = confirmed, R = reported, CL = claim.

## How it is built

- `gen.py` renders `entry.png` (1024x1024) with Pillow at build time.
- `main.py` is standard-library only: it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## License

MIT — see `LICENSE`.
