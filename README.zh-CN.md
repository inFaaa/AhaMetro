# AhaMetro · 灵感地铁

[English](README.md)

给 Agent 一篇论文，就能拿到一张能点的地铁图。沿着一条线看作者从哪里借来一个方法，换一条线，看过去几十年的人怎么回答同一个问题。

[到我的博客读图解、试走一站](https://infaaa.github.io/blog/aha-metro/zh/) · [下载技能](https://github.com/inFaaa/AhaMetro/releases/latest/download/aha-metro.zip)

<a href="https://infaaa.github.io/blog/aha-metro/zh/"><img src="https://infaaa.github.io/blog/aha-metro/figs/interchange-1200.webp" width="720" alt="两份旧论文各伸出一条轨道，在同一站台会合。点图打开博客。"></a>

## 从一站开始

| 论文 | 从这里上车 |
| --- | --- |
| Transformer | [为什么自注意力在 2017 年做得成？](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh#story=3) |
| ResNet | [为什么堆到 56 层，连训练误差都比 20 层更高？](https://infaaa.github.io/AhaMetro/maps/resnet.html?lang=zh#story=2) |

点一条连线，就能翻到后作借用了什么、原文怎么说。我受费曼学习法启发，喜欢带着几道老问题看新方法。比如 Longformer，一次设计同时回应了「长文开头的线索能传多远」和「显存能不能装下整篇文章」。[在这一站换乘](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh&question=long-clue&change=2020-04-10~longformer&by=method)

在「未来的路」里，带星号的论文能和眼前这篇搭起来读。把时钟拨回 [2017 年 6 月](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh#future=publication)，看看作者当时能试什么，再到 [2020 年 4 月](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh#future=2020-04-10) 看哪条路有人走过。

## 给自己的论文画图

1. 下载并解压技能。
2. 把整个 `aha-metro` 文件夹放进 Agent 的技能目录。Codex 项目使用 `.agents/skills/`。
3. 把论文链接或 PDF 发给 Agent，再加下面这句话。

> 用 $aha-metro 读这篇论文，给我一张中文交互地铁图。

一个 Agent 就能做完。有几个模型可以一起用时，可以加一句「讨论模式」，让它们各自翻原文。电脑默认横读，手机默认竖读。[中文使用指南](aha-metro/references/workflow.zh.md) · [地图和操作实录](https://infaaa.github.io/AhaMetro/?lang=zh)

## 修改示例

在仓库根目录用 Python 3 运行下面的命令，再用浏览器打开生成的 HTML。

```sh
python3 aha-metro/scripts/render_map.py examples/resnet.json resnet-local.html
```

地图离线可用，论文原文需联网查看。[数据格式](aha-metro/references/map-format.zh.md) · [Apache 2.0 许可证](LICENSE) · [致谢](CREDITS.zh-CN.md)
