# <img src="docs/media/aha-metro.svg" width="30" height="30" alt=""> AhaMetro

[简体中文](README.zh-CN.md)

Give your agent a paper. Follow one line through the methods the authors used. Change lines to see how several papers answered the same question.

[Explore AhaMetro](https://infaaa.github.io/AhaMetro/) · [Download the skill](https://github.com/inFaaa/AhaMetro/releases/latest/download/aha-metro.zip)

<a href="https://infaaa.github.io/AhaMetro/"><img src="https://infaaa.github.io/AhaMetro/media/interchange-1200.webp" width="720" alt="Two papers send tracks to the same station. Open AhaMetro."></a>

## Explore a map

| Paper | Start here |
| --- | --- |
| Transformer | [Ride the attention and shortcut lines](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en) |
| ResNet | [Follow the design of a residual block](https://infaaa.github.io/AhaMetro/maps/resnet.html?lang=en) |

Each stop has a passage from the paper. At Longformer, change from distant clues to GPU memory. Both questions led to the same design. [Try the transfer](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en&question=long-clue&change=2020-04-10~longformer&by=method)

The first view shows the incoming lines, their junction at the paper, and the paths that follow. Tap a station to see what changed there. Follow the line into the year of the paper, then the year of the survey. A current-year paper gets one setting. In each setting, open a recent method or an idea from 20 to 30 years earlier. Follow [the memory question](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en&question=memory&change=2026-12-04~cuda&by=method) to see how a 1999 algorithm gives a coding agent something concrete to try.

## Use it with your own paper

1. Download the ZIP and unzip it.
2. Copy the whole `aha-metro` folder to your agent’s skills directory. For a Codex project, use `.agents/skills/`.
3. Send the agent your paper link or PDF with the prompt below.

> Use $aha-metro on this paper. Give me an interactive map in English.

One agent can make the map. Add “discussion mode” to have several connected agents read the papers independently. The map opens from left to right on a computer and from top to bottom on a phone. [Skill guide](aha-metro/SKILL.md) · [Try the map and recording](https://infaaa.github.io/AhaMetro/#try)

## Edit an example

From the repository root, run this command with Python 3. Open the resulting HTML file in a browser.

```sh
python3 aha-metro/scripts/render_map.py examples/resnet.json resnet-local.html
```

The map works offline. Links to the papers open online. [Data format](aha-metro/references/map-format.md) · [Apache License 2.0](LICENSE) · [Credits](CREDITS.md)
