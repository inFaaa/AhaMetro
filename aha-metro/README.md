# AhaMetro · 灵感地铁

[中文指南](references/workflow.zh.md) · [English guide](SKILL.md)

先从[技术子领域](assets/lineage-map.html?view=history)读 Transformer，点 ResNet 看残差连接进入了哪个部件。

在 [Transformer 的问题线路](assets/lineage-map.html?question=long-clue&change=2020-04-10~longformer&by=method)里点 Longformer，换到显存问题。或在 [ResNet 的问题线路](examples/resnet.html?question=generalize&change=2016-03-30~stoch&by=method)里选“随机深度”，看它同时改了训练时间和测试误差。

Start with the [technical subfields](assets/lineage-map.html?lang=en&view=history). Select ResNet to see where Transformer uses its shortcut.

Follow [Longformer across two questions](assets/lineage-map.html?lang=en&question=long-clue&change=2020-04-10~longformer&by=method). Try the same interaction with [stochastic depth in ResNet](examples/resnet.html?lang=en&question=generalize&change=2016-03-30~stoch&by=method).

解压后打开 [Transformer](assets/lineage-map.html) 或 [ResNet](examples/resnet.html)。“来时的路”可以点线查原文。“未来的路”可以换观察年份，点 ★ 看两篇论文各出哪一步、能一起做出什么。把整个 `aha-metro` 文件夹放进你的 Agent 技能目录，然后发它一篇论文和这句话。

> 用 $aha-metro 读这篇：[论文链接]

这种读法受费曼学习法启发：心里留着几个老问题，带一个新方法回来试。两张图在同一个站都要回答[为什么偏偏是当时](assets/lineage-map.html?lang=zh#story=3)。再往前看当时值得试什么、今天有了什么证据。电脑从左往右，手机从上往下，图头可随时切换。一个 Agent 就能完成。要让已接入的多个 Agent 讨论，在提示中加“讨论模式”。

用支持附件和 HTML 成品的聊天工具，也可在会话中附上[中文指南](references/workflow.zh.md)、[数据格式](references/map-format.md)和[地图模板](assets/lineage-map.html)。随后把自己的论文发到同一会话。

Unzip the folder. Open [Transformer](assets/lineage-map.html?lang=en) or [ResNet](examples/resnet.html?lang=en) in a browser. Follow a connection on the history map to its source. On the future map, pick a date and a starred paper to see a possible use. Copy the whole `aha-metro` folder into your agent’s skills directory. Send the paper and this prompt.

> Use $aha-metro on this paper: [paper link]

The Feynman-inspired question is simple. Which old problem can this new method help solve? From either route, open [Why then?](assets/lineage-map.html?lang=en#story=3) to see which tools were ready and which choice the authors made. The map runs left to right on a computer and top to bottom on a phone. Use the direction buttons to change the view. One agent can do the work. Add “discussion mode” to involve other available agents.

In a chat tool that accepts files and returns HTML, attach the [guide](SKILL.md), [data format](references/map-format.md), and [template](assets/lineage-map.html). Then send your paper in the same chat.

Both maps work offline. Links to the original papers open online. To create another map, copy the [template](assets/lineage-map.html) and replace its [map data](references/map-format.md).

Code and skill / 代码和技能采用 [Apache-2.0](LICENSE).

[经典论文与新论文怎样向前看 · Two worked forecasts](references/outlook.md)
