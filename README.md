# World in Brief — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/duclucky/world-news-20261126-20261126-161923-r01/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/duclucky/world-news-20261126-20261126-161923-r01/reward.svg)](https://make.fun/bounty/news-image-20261126)

An illustrated one-page news edition, drawn in SVG. The lead story covers the UN's forecast for seaborne trade. Four briefs cover monetary policy, coastal flooding, migration and spaceflight.

![World in Brief, 26 November 2026: UN forecasts no seaborne trade growth, South Korea raises its key rate to 3.25%, a storm floods the Jersey Shore, UK net migration falls to a provisional 77,000, and Progress 97 docks at the ISS.](entry.png)

## Run

```sh
python3.13 main.py
python3.13 main.py --output-dir ./out
```

The writer copies the shipped image byte for byte, with no dependencies or network access. It writes just `entry.png` into the directory selected by `--output-dir`, then `MAKEFUN_OUTPUT_DIR`, then `/output`. It can run from a different working directory.

## Artwork and reporting

`design.svg` is the editable artwork. For a development render, display the SVG at 1024 × 1024 CSS pixels and device scale 1 in a browser that has Georgia and Arial, without page margins or browser chrome. The writer does not render SVG at runtime.

Reporting references: [UN Trade and Development](https://unctad.org/system/files/press-material/pr26020_rmt26_en.pdf), [Bank of Korea](https://www.bok.or.kr/eng/bbs/E0000634/view.do?menuNo=400069&nttId=11067086), [Associated Press](https://apnews.com/article/e8bc9bc454c933dacffe89b1139c4d3c), [Office for National Statistics](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/bulletins/longterminternationalmigrationprovisional/yearendingjune2026), and [NASA](https://www.nasa.gov/blogs/spacestation/2026/11/26/progress-cargo-craft-docks-to-station-on-thanksgiving-day/). All illustrations are original vectors, not source photographs.

Licensed under [MIT](LICENSE).
