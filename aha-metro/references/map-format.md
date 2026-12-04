# Map data · 地图数据

[Working example / 打开实图](../assets/lineage-map.html)

Copy the HTML into the reader’s project. Replace the JSON inside `<script type="application/json" id="map-data">`. The same data drives both layouts, the source cards, and the guided tour. Use a JSON serializer. Escape literal `<` inside JSON strings as `\u003c` when embedding the data in HTML.

复制 HTML 到输出目录，只替换上述标签内的 JSON。桌面和手机共用这份数据。用 JSON 序列化并转义文字中的左尖括号。修改数据后在浏览器里打开副本。

## Fields · 字段

| Key | Contents | 内容 |
| --- | --- | --- |
| `title`, `question`, `seed` | Short title, one reader question, entry station ID | 标题、读者的一个问题、入口站 ID |
| `lanes[]` | `id, label` for a route | 用具体操作给路线命名 |
| `nodes[]` | `id, label, year, lane, title, authors, change, sources`; add `choice` for the paper’s own decision | 站名、整数年份、线路、题名、作者、改动、出处。用 `choice` 写作者还要自己决定的那一步 |
| `edges[]` | `id, from, to, kind, label, why, sources`; use `delta` for the short operation on the line | 每条线有起止站、类型、关系动词、解释和出处。把“＋归一化”等短操作放在 `delta` 中 |
| `sources[]` | `id, title, where, url` | 论文名、可定位的页节、公开的 HTTP(S) 原文链接 |
| `story[]` | `key, title, body, voice, asOf, target, sources` | 五问各一项。给一句解释、归属、观察时点、目标站或线、可打开的出处 |
| `survey` | Optional: `scope, queries[], gaps[]` | 可选。交代纳入范围、年份口径、实际检索与待核问题 |
| `outlook` | Optional: `field, era, alternative, bet, test, sources[]` | 可选。领域要解决什么、哪项条件变了、另一种做法、你的判断与改判条件 |

Use stable, distinct IDs for nodes and edges. Keep one source ID per passage. A source can support several claims. Put a later paper’s page directly on the edge that it supports. Describe an unavailable source under scope. Use an empty list if a pending connection has no verified passage.

站点与连线的 ID 稳定且互不重名。一个具体段落对应一个来源 ID，可被多处引用。采用关系的线应能点进后作原文。资料不可得时在范围中写明，待核线可使用空出处列表。

| `kind` | Meaning | 判定依据 |
| --- | --- | --- |
| `build` | Reuses or changes a component | 后作确实采用或修改了这个部件 |
| `inspire` | Credits an idea as inspiration | 作者明说这里受到了启发 |
| `compare` | Tests against the earlier method | 找得到对照实验 |
| `context` | Cites it as background | 后作放在背景或相关工作中 |
| `parallel` | A comparison by the map author | 制图者并置了两种做法，分别给出处 |
| `pending` | Needs verification | 只有转述或暂缺原文 |

Use the five story keys in order: `origins`, `idea`, `timing`, `horizon`, `today`. The last two carry different dates in `asOf`. A station’s `choice` is a design decision. An edge’s `delta` describes only what passed along that edge.

For a single language, use one map object and set `lang` to `zh` or `en`. For two languages, use `{"zh": {...}, "en": {...}}`. Match node, edge, route, source, and story target IDs. Translate the visible labels, source locations, and interpretations. Keep paper titles and names as published. Open with `?lang=en` for English. Use `#node=ID`, `#edge=ID`, or `#story=1` through `#story=5` for a direct link.

五问的 key 依次为 `origins`、`idea`、`timing`、`horizon`、`today`。后两项的 `asOf` 分别写首次公开日期和调研日期。单语设置 `lang`，双语按上面的形式嵌套，保持引用、操作和导览顺序一致。跨版本日期影响归属时，在来源卡说明。

## One transfer and one motive · 一次采用与一个动机

The Transformer places a residual connection around each sublayer and cites He and colleagues. Label this connection “adds the input back around each sublayer.” A separate author note credits Jakob Uszkoreit with proposing self-attention in place of recurrence. Use these two passages for the two different claims. [Transformer §3.1](https://arxiv.org/pdf/1706.03762#page=3) · [Author contributions, page 1](https://arxiv.org/pdf/1706.03762#page=1)

Transformer 在子层输出上加回输入，并在这里引用了 ResNet。这条线能证明采用了残差连接。关于“谁提出用自注意力替换循环”，作者在首页另有贡献说明。查想法的来历时，这两个问题各有自己的出处。[子层公式，第 3 页](https://arxiv.org/pdf/1706.03762#page=3) · [作者贡献，第 1 页](https://arxiv.org/pdf/1706.03762#page=1)

## Smallest useful test · 交付前试走

Open the file offline. Start at the seed, select one incoming connection, and open its source locator. Switch languages on that connection. On a phone, return to the map and try a different branch. Compare the selected relationship and the source with the original paper.

断网打开页面，找到本文、点入一条前作连线、展开原文位置，然后在这条线上换语言。用手机返回，走另一条线。联网后核对页节与关系是否相符。
