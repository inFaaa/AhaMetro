# <img src="docs/media/aha-metro.svg" width="30" height="30" alt=""> AhaMetro

[简体中文](README.zh-CN.md)

Give your agent a paper. Follow one line through the methods the authors used. Change lines to see how several papers answered the same question.

[Explore AhaMetro](https://infaaa.github.io/AhaMetro/) · [Download the skill](https://github.com/inFaaa/AhaMetro/releases/latest/download/aha-metro.zip)

<a href="https://infaaa.github.io/AhaMetro/"><img src="https://infaaa.github.io/AhaMetro/media/interchange-1200.webp?v=43623f8a73d3" width="720" alt="Two papers send tracks to the same station. Open AhaMetro."></a>

## Explore a map

| Paper | Start here |
| --- | --- |
| Transformer | [Open the Transformer map](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en&overview=1) |
| ResNet | [Open the ResNet map](https://infaaa.github.io/AhaMetro/maps/resnet.html?lang=en&overview=1) |
| BVSR | [Open the AI scientist map](https://infaaa.github.io/AhaMetro/maps/bvsr.html?lang=en&overview=1) |

Each stop has a passage from the paper. At Longformer, change from distant clues to GPU memory. Both questions led to the same design. [Try the transfer](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en&question=long-clue&change=2020-04-10~longformer&by=method)

The HTML opens on the route overview, including offline. Colored branches show different methods. Dashed lines mark proposed links. Follow a question across papers or select Methods to follow a technical choice. Tap a stop to read its evidence. In “Read stop by stop”, explore what the authors could do at publication and what a researcher can try today. Follow [the memory question](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en&question=memory&change=2026-12-04~cuda&by=method) to see what a coding agent can borrow from a 1999 algorithm.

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
