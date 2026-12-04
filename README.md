# AhaMetro · 灵感地铁

Give your agent a paper. Trace its history by technical subfield, then follow a question through the same papers. At a junction, ask what made that choice possible at the time. The question map takes inspiration from the Feynman learning technique.

[Explore the maps and videos](https://infaaa.github.io/AhaMetro/?lang=en) · [Download the skill](https://github.com/inFaaa/AhaMetro/releases/latest/download/aha-metro.zip) · [Why I built it](LAUNCH.en.md)

一张图沿技术子领域找来路，一张图沿老问题看解法怎样变。这个读法受费曼学习法启发。到了同一站，都可以问[为什么是当时](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh#story=3)。沿时间再往前，★ 标出当时可以接上的研究。

[看地图和实录](https://infaaa.github.io/AhaMetro/) · [下载技能](https://github.com/inFaaa/AhaMetro/releases/latest/download/aha-metro.zip) · [下一站，1997 年](LAUNCH.zh-CN.md)

## Take a ride · 先逛一圈

[Compare the same five papers by technical subfield or question](https://infaaa.github.io/AhaMetro/compare-en.html) · [同篇 Transformer，技术子领域图与问题图并排比较](https://infaaa.github.io/AhaMetro/compare.html)

Pick a lasting research question. Select a method to see where several lines meet and what remained open after that paper. Browse the [Transformer junction](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en&question=long-clue&change=2020-04-10~longformer&by=method) or the [ResNet junction](https://infaaa.github.io/AhaMetro/maps/resnet.html?lang=en&question=generalize&change=2016-03-30~stoch&by=method).

同一个方法，可以回答两道不同的问题。点 [Longformer 换乘站](https://infaaa.github.io/AhaMetro/maps/transformer.html?question=long-clue&change=2020-04-10~longformer&by=method)，选择“长输入怎样放进显存”。再试 [ResNet 的随机深度站](https://infaaa.github.io/AhaMetro/maps/resnet.html?question=generalize&change=2016-03-30~stoch&by=method)。在来路图里打开[发表前的 AI 圈](https://infaaa.github.io/AhaMetro/maps/transformer.html#climate)，可切换前半年、前一年和全年。

| Map | A question to start with | 试着点这一站 |
| --- | --- | --- |
| Transformer | [Where did the idea come from?](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en#story=2) | [注意力从对齐词走到哪一步？](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh#story=2) |
| ResNet | [Why did more layers fit the training data worse?](https://infaaa.github.io/AhaMetro/maps/resnet.html?lang=en#story=2) | [为什么堆到 56 层，训练误差反而更高？](https://infaaa.github.io/AhaMetro/maps/resnet.html?lang=zh#story=2) |

The map opens from left to right on a computer and from top to bottom on a phone. Use the direction buttons to change the view. Share the address to send someone to the same stop.

Open a dated Transformer route. [June 2017](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en#future=publication) · [April 2020](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en#future=2020-04-10) · [February 2024](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en#future=2024-02-15) · [December 2026](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en#future=today)

桌面默认横读，手机默认竖读。图头可切换方向。点到某一问、某个站或某条线后，复制地址即可分享。

## Use it on a paper · 给它一篇论文

Download the skill and unzip it. Copy the entire `aha-metro` folder to your agent’s skills directory. Send a PDF or a paper link with this prompt.

> Use $aha-metro on this paper. Give me an interactive map in English.

解压下载包，把整个 `aha-metro` 文件夹放进你的 Agent 技能目录。发一篇论文的 PDF 或链接，再加一句话。

> 用 $aha-metro 读这篇论文，给我一张中文地铁图。

One agent can trace a paper on its own. If you have access to several agents, add “discussion mode” to ask them to examine a disputed connection independently.

经典论文可以沿后来作品回看。新论文会从它所在领域的条件推到一个可检验的用途。[Transformer 与 PrevisWorld 的两种读法](https://infaaa.github.io/AhaMetro/next-stops.html)

An older paper can have evidence from later work. For a new paper, trace what its result puts within reach and how to test it. [Read the worked examples](https://infaaa.github.io/AhaMetro/next-stops-en.html)

一个 Agent 就能画图。想让几个已接入的模型分别查同一条线，在提示里加上“讨论模式”。[English guide](aha-metro/SKILL.md) · [中文指南](aha-metro/references/workflow.zh.md)

## Edit an example · 修改示例

From the repository root, run this command with Python 3. Open the resulting HTML file in a browser. The map works offline. Links to papers open online.

```sh
python3 aha-metro/scripts/render_map.py examples/resnet.json resnet-local.html
```

示例的中英文数据在 `examples/`。正文、站点、连线和出处都可以改。[Map format / 数据格式](aha-metro/references/map-format.md)

The code and skill use the Apache License 2.0. 代码和技能采用 Apache-2.0。[License](LICENSE) · [Credits](CREDITS.md)
