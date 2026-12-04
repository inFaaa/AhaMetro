# AhaMetro · 灵感地铁

[English](README.md)

[到我的博客读图解](https://infaaa.github.io/blog/aha-metro/zh/)。解压后，用浏览器打开 [Transformer](assets/lineage-map.html?lang=zh) 或 [ResNet](examples/resnet.html?lang=zh) 地图。地图可以离线看，点论文原文时需要联网。

## 给自己的论文画图

1. 把整个 `aha-metro` 文件夹放进 Agent 的技能目录。Codex 项目使用 `.agents/skills/`。
2. 给它一篇论文的 PDF 或链接。
3. 告诉它你想用什么语言读图。

> 用 $aha-metro 读这篇论文，给我一张中文交互地铁图。

使用支持文件和 HTML 成品的聊天工具时，把[中文指南](references/workflow.zh.md)、[数据格式](references/map-format.zh.md)和[模板](assets/lineage-map.html?lang=zh)作为附件，再把论文发到同一会话。

一个 Agent 就能做完。想听不同模型的判断，可以加一句「讨论模式」，让已接入的模型各自查原文。[讨论模式指南](references/discussion.zh.md)

## 试走一站

在 [Transformer 方法图](assets/lineage-map.html?lang=zh&view=history#edge=resnet-transformer)上查一条捷径的来源，到 [Longformer](assets/lineage-map.html?lang=zh&question=long-clue&change=2020-04-10~longformer&by=method) 换一道老问题，或拨回 [2017 年 6 月](assets/lineage-map.html?lang=zh#future=publication) 看当时能试什么。

电脑默认横读，手机默认竖读，图头可以切换方向。[未来的路](references/outlook.zh.md) · [Apache 2.0 许可证](LICENSE)
