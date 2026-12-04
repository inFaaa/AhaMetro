# <img src="docs/media/aha-metro.svg" width="30" height="30" alt=""> AhaMetro · 灵感地铁

[English](README.md)

给 Agent 一篇论文，就能拿到一张能点的地铁图。沿着一条线看作者从哪里借来一个方法，换一条线，看过去几十年的人怎么回答同一个问题。

[打开 AhaMetro、试走一站](https://infaaa.github.io/AhaMetro/?lang=zh) · [下载技能](https://github.com/inFaaa/AhaMetro/releases/latest/download/aha-metro.zip)

<a href="https://infaaa.github.io/AhaMetro/?lang=zh"><img src="https://infaaa.github.io/AhaMetro/media/interchange-1200.webp" width="720" alt="两份旧论文各伸出一条轨道，在同一站台会合。点图进入 AhaMetro。"></a>

## 先看全线

| 论文 | 从这里上车 |
| --- | --- |
| Transformer | [从注意力和残差捷径两条支线出发](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh) |
| ResNet | [走一遍残差块是怎么设计出来的](https://infaaa.github.io/AhaMetro/maps/resnet.html?lang=zh) |

在每一站，都能翻到相关的那段原文。我受费曼学习法启发，喜欢带着几道老问题看新方法。比如 Longformer，一次设计同时回应了「长文开头的线索能传多远」和「显存能不能装下整篇文章」。[在这一站换乘](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh&question=long-clue&change=2020-04-10~longformer&by=method)

打开先看整张线路图。看清几条支线怎样汇合、在哪里分开，再选一站，看这一步改了什么。再往前走，就到论文发表那年和这次调研的时点。同年的论文只显示一次。每个时点可以展开一项同期进展，也可以翻回二三十年前，找一个值得重试的老办法。点进[显存问题](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh&question=memory&change=2026-12-04~cuda&by=method)，就能看 1999 年的矩阵算法能给今天写内核的 Agent 出一道什么题。

## 给自己的论文画图

1. 下载并解压技能。
2. 把整个 `aha-metro` 文件夹放进 Agent 的技能目录。Codex 项目使用 `.agents/skills/`。
3. 把论文链接或 PDF 发给 Agent，再加下面这句话。

> 用 $aha-metro 读这篇论文，给我一张中文交互地铁图。

一个 Agent 就能做完。有几个模型可以一起用时，可以加一句「讨论模式」，让它们各自翻原文。电脑默认横读，手机默认竖读。[中文使用指南](aha-metro/references/workflow.zh.md) · [在博客里试坐和看实录](https://infaaa.github.io/AhaMetro/?lang=zh#try)

## 修改示例

在仓库根目录用 Python 3 运行下面的命令，再用浏览器打开生成的 HTML。

```sh
python3 aha-metro/scripts/render_map.py examples/resnet.json resnet-local.html
```

地图离线可用，论文原文需联网查看。[数据格式](aha-metro/references/map-format.zh.md) · [Apache 2.0 许可证](LICENSE) · [致谢](CREDITS.zh-CN.md)
