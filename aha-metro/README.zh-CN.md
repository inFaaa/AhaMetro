# AhaMetro · 灵感地铁

[English](README.md)

[打开 AhaMetro](https://infaaa.github.io/AhaMetro/?lang=zh)。解压后，用浏览器打开 [Transformer](assets/lineage-map.html?lang=zh) 或 [ResNet](examples/resnet.html?lang=zh) 地图。地图可以离线看，点论文原文时需要联网。

## 给自己的论文画图

1. 把整个 `aha-metro` 文件夹放进 Agent 的技能目录。Codex 项目使用 `.agents/skills/`。
2. 发给 Agent 一篇论文的 PDF 或链接，请它用 AhaMetro 读。
3. 打开它交给你的 HTML 地图。

> 用 $aha-metro 读这篇论文，给我一张中文交互地铁图。

若想自己改地图数据，从[两站一线的完整 JSON](examples/first-map.json)开始。[数据格式](references/map-format.zh.md)给出从文件到可点地图的命令。

使用支持文件和 HTML 成品的聊天工具时，把[中文指南](references/workflow.zh.md)、[数据格式](references/map-format.zh.md)和[模板](assets/lineage-map.html?lang=zh)作为附件，再把论文发到同一会话。

一个 Agent 就能做完。想听不同模型的判断，可以加一句「讨论模式」，让已接入的模型各自查原文。[讨论模式指南](references/discussion.zh.md)

## 试走一站

在 [Transformer 方法图](assets/lineage-map.html?lang=zh&view=history#edge=resnet-transformer)上查一条捷径的来源，到 [Longformer](assets/lineage-map.html?lang=zh&question=long-clue&change=2020-04-10~longformer&by=method) 换一道老问题，或拨回 [2017 年 6 月](assets/lineage-map.html?lang=zh#future=publication) 看当时能试什么。

打开 HTML 先看全线总览。分岔颜色对应不同的技术选择，虚线表示待验证的连接。沿一条问题线看几篇论文怎样回答同一个问题，或切到「方法谱系」，看后作从前作借了什么。点「逐站读」，还能走到发表年和调研年，看看同期进展与二三十年前的老办法怎样接上。[未来的路](references/outlook.zh.md) · [Apache 2.0 许可证](LICENSE)
