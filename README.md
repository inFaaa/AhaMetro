# AhaMetro

[简体中文](README.zh-CN.md)

Give your agent a paper. Follow one line through the methods the authors used. Change lines to see how several papers answered the same question.

[Read the illustrated guide on Jinfa’s blog](https://infaaa.github.io/blog/aha-metro/) · [Download the skill](https://github.com/inFaaa/AhaMetro/releases/latest/download/aha-metro.zip)

<a href="https://infaaa.github.io/blog/aha-metro/"><img src="https://infaaa.github.io/blog/aha-metro/figs/interchange-1200.webp" width="720" alt="Two papers send tracks to the same station. Open the illustrated guide."></a>

## Try a station

| Paper | Start here |
| --- | --- |
| Transformer | [What made self-attention practical in 2017?](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en#story=3) |
| ResNet | [Why did a 56-layer network fit the training data worse than a 20-layer network?](https://infaaa.github.io/AhaMetro/maps/resnet.html?lang=en#story=2) |

Select a connection to see what passed between two papers and where the later paper says so. At Longformer, change from distant clues to GPU memory. Both questions led to the same design. [Try the transfer](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en&question=long-clue&change=2020-04-10~longformer&by=method)

The forward map shows what researchers knew on a date you choose. A star marks a paper to consider alongside the one you started with. Compare the choices in [June 2017](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en#future=publication) and [April 2020](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en#future=2020-04-10).

## Use it with your own paper

1. Download the ZIP and unzip it.
2. Copy the whole `aha-metro` folder to your agent’s skills directory. For a Codex project, use `.agents/skills/`.
3. Send the agent your paper link or PDF with the prompt below.

> Use $aha-metro on this paper. Give me an interactive map in English.

One agent can make the map. Add “discussion mode” to have several connected agents read the papers independently. The map opens from left to right on a computer and from top to bottom on a phone. [Skill guide](aha-metro/SKILL.md) · [Maps and recordings](https://infaaa.github.io/AhaMetro/)

## Edit an example

From the repository root, run this command with Python 3. Open the resulting HTML file in a browser.

```sh
python3 aha-metro/scripts/render_map.py examples/resnet.json resnet-local.html
```

The map works offline. Links to the papers open online. [Data format](aha-metro/references/map-format.md) · [Apache License 2.0](LICENSE) · [Credits](CREDITS.md)
