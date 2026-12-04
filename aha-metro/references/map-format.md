# Map data · 地图数据

[Working example / 打开实图](../assets/lineage-map.html)

Copy the HTML into the reader’s project. Replace the JSON inside `<script type="application/json" id="map-data">`. The same data drives both layouts, the source cards, and the guided tour. Use a JSON serializer. Escape literal `<` inside JSON strings as `\u003c` when embedding the data in HTML.

复制 HTML 到输出目录，只替换上述标签内的 JSON。桌面和手机共用这份数据。用 JSON 序列化并转义文字中的左尖括号。修改数据后在浏览器里打开副本。

## Fields · 字段

| Key | Contents | 内容 |
| --- | --- | --- |
| `title`, `question`, `seed` | Short title, one reader question, entry station ID | 标题、读者的一个问题、入口站 ID |
| `lanes[]` | A stable ID and a technical subfield, such as sparse document attention | 用对象和机制命名子领域，如长文档稀疏注意力 |
| `nodes[]` | `id, label, year, lane, title, authors, change, sources`; add `choice` for the paper’s own decision | 站名、整数年份、线路、题名、作者、改动、出处。用 `choice` 写作者还要自己决定的那一步 |
| `edges[]` | `id, from, to, kind, label, why, sources`; use `delta` for the short operation on the line | 每条线有起止站、类型、关系动词、解释和出处。把“＋归一化”等短操作放在 `delta` 中 |
| `sources[]` | `id, title, where, url` | 论文名、可定位的页节、公开的 HTTP(S) 原文链接 |
| `story[]` | `key, title, body, voice, asOf, target, sources` | 五问各一项。给一句解释、归属、观察时点、目标站或线、可打开的出处 |
| `survey` | Optional: `scope, queries[], gaps[]` | 可选。交代纳入范围、年份口径、实际检索与待核问题 |
| `outlook` | Optional: `field, era, alternative, bet, test, sources[]` | 可选。领域要解决什么、哪项条件变了、另一种做法、你的判断与改判条件 |
| `future.snapshots[]` | Observation date, evidence about that era, and proposed branches | 未来分支的数据，每个时点各有时代条件、已发表的星标论文、方向和检验 |
| `climate` | First public date and annual AI or deep learning themes | 首发日期及相关自然年的 AI／深度学习关键词 |
| `problems.items[]` | Lasting field questions and the methods that address them | 问题线路、贯穿多条线的研究及后续分歧 |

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

Use the five story keys in this order: `origins`, `idea`, `timing`, `horizon`, `today`. Set `horizon.asOf` to the first public date and `today.asOf` to the survey date. These dates can match. Store the dated change in `outlook.era`, the possible outcome and missing condition in `bet`, and a decisive comparison in `test`. Use `voice` to attribute an author's plan or the map maker's inference. A station’s `choice` is a design decision. An edge’s `delta` describes only what passed along that edge.

For a single language, use one map object and set `lang` to `zh` or `en`. For two languages, use `{"zh": {...}, "en": {...}}`. Match node, edge, route, source, and story target IDs. Translate the visible labels, source locations, and interpretations. Keep paper titles and names as published. Open with `?lang=en` for English. Use `#node=ID`, `#edge=ID`, or `#story=1` through `#story=5` for a direct link.

五问的 key 依次为 `origins`、`idea`、`timing`、`horizon`、`today`。后两项的 `asOf` 分别写首次公开日期和调研日期，同日也成立。用 `era` 写带日期的外部变化，`bet` 写谁能做出什么及所缺条件，`test` 写区分两条路径的对照。用 `voice` 给判断署明归属。单语设置 `lang`，双语按上面的形式嵌套，保持引用、操作和导览顺序一致。跨版本日期影响归属时，在来源卡说明。

## The forward map · 未来的路

For the forward map, use the following shape for each language. Each source cited here needs a public `url`, a passage in `where`, and a `date` on its entry in the main `sources` list. Store the date of the cited version. Use a full date near a cutoff. For an uncertain day or month, use `YYYY-MM` or `YYYY` only if the entire period falls on or before the cutoff.

第二张图在每种语言数据中使用下面的结构。这里引用的每个来源都在总表 `sources` 中填写所引版本的公开日期、网址和页节。只有整月或整年已经过去，才可使用只有月或年的日期。示例中的 ID 对应论文自己的来源表。

```json
{
  "future": {
    "snapshots": [{
      "id": "today",
      "asOf": "2026-12-04",
      "era": "One dated change that affects this branch.",
      "sources": ["era-report"],
      "branches": [{
        "id": "use-a-window",
        "paper": {"label": "Partner paper", "date": "2015-08-17", "sources": ["partner-paper"]},
        "bridge": "Borrow a window",
        "outcome": "A translator for long passages",
        "why": "Explain what each work supplies and which choice connects them.",
        "condition": "Name the capability that the result still needs.",
        "test": "Describe a comparison and an observation that changes the judgment.",
        "sources": ["seed-result", "partner-paper"]
      }]
    }]
  }
}
```

Use `publication`, `today`, or the exact observation date as the snapshot ID. The date ID must match `asOf`. Use distinct branch IDs within a snapshot. Both languages share IDs, dates, targets, and source URLs. Older inputs with no `future` still open the historical map. Direct links include `#future=today` and `#future=2024-02-15&branch=hidden-object`.

观察档位可用 `publication`、`today` 或与 `asOf` 相同的完整日期。每个分支的星标论文可以早于本文。实证论文日期最晚到观察日，推测终点不填写虚构发表年。新制图默认交双图，旧的单图数据仍可读。

## Example connection · 采用与灵感

### Questions and annual keywords · 问题与年度关键词

Use `climate: {published, years: [{year, trends}]}`. Use a distinct ID for each trend across years. Each trend needs `id, label, signals, relation, note, paperSources`. Both reference lists contain source IDs. Date every cited source with `sources[].date`. Include a signal from the listed year. A documented link also needs the seed paper’s own dated passage. Use `documented`, `plausible`, or `none`. The annual view opens at `#climate`.

A future branch can include `trend: {id, label, status, mechanism, sources, historyIds}`. Use `observed` for a documented later result. Use `proposal` for an open direction. Link relevant historical keywords through `historyIds`. A related, older paper can be the starred partner in either case.

Use `problems.items[]: {id, label, origin, sources, steps}`. Add `short` for a compact line name in the legend. For each step supply `id, date, keyword, status, operation, result, remaining, sources`. Use `tested`, `proposal`, or `unlinked`. Write one short statement per field. For a proposed result, name the test. Sources for each step must already be public on its observation date. Give each question independent evidence.

Across questions, use the same step ID and date for the same method at the same event. The map draws a transfer at that point. Give different operations distinct IDs. Select a question with `?question=ID`. Select a method with `?question=ID&change=YYYY-MM-DD~STEP&by=method`. Open `?view=history` for the historical map. The map supports single-language and bilingual data.

Use `problems.transfers[]` to link a question station with an annual term or a future branch. Supply `{step: "YYYY-MM-DD~STEP", historyIds: ["TREND"], routes: [{snapshot: "DATE", branch: "BRANCH"}]}`. Use IDs from the same paper. The annual term then links back to the question map. Labels and dates stay visible at each transfer.

按年度条目逐个填“有据、可能、未见直接联系”。发表后才公开的材料归全年背景或后续站。前瞻分支的 `historyIds` 指向有关的历史词，空列表也成立。问题图中，同一种操作在相同观察日回应两道题时，两道题的 `step.id` 和 `step.date` 相同。不同解释放在各自问题的 `result` 和 `remaining` 里。数据齐全时默认打开问题图。

The Transformer places a residual connection around each sublayer and cites He and colleagues. Label this connection “adds the input back around each sublayer.” A separate author note credits Jakob Uszkoreit with proposing self-attention in place of recurrence. Use these two passages for the two different claims. [Transformer §3.1](https://arxiv.org/pdf/1706.03762#page=3) · [Author contributions, page 1](https://arxiv.org/pdf/1706.03762#page=1)

Transformer 在子层输出上加回输入，并在这里引用了 ResNet。这条线能证明采用了残差连接。关于“谁提出用自注意力替换循环”，作者在首页另有贡献说明。查想法的来历时，这两个问题各有自己的出处。[子层公式，第 3 页](https://arxiv.org/pdf/1706.03762#page=3) · [作者贡献，第 1 页](https://arxiv.org/pdf/1706.03762#page=1)

## Smallest useful test · 交付前试走

Open the file offline. Start at the seed, select one incoming connection, and open its source locator. Switch languages on that connection. On a phone, return to the map and try a different branch. Compare the selected relationship and the source with the original paper.

断网打开页面，找到本文、点入一条前作连线、展开原文位置，然后在这条线上换语言。用手机返回，走另一条线。联网后核对页节与关系是否相符。
