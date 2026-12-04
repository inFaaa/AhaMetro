# 地图数据

[English](map-format.md)

[打开实图](../assets/lineage-map.html?lang=zh)

把调研写入 JSON，运行 `python3 <技能目录>/scripts/render_map.py map.json my-paper.html`，把生成的 HTML 交给读者。直接打开就是全图。只能编辑 HTML 的工具可复制模板，替换 `<script type="application/json" id="map-data">` 里的 JSON，将文字中的左尖括号转义为 `\u003c`。地图、出处和导览共用这份数据。

## 从一条真实连线开始

在解压出的 `aha-metro` 目录里运行 `python3 scripts/render_map.py examples/first-map.json ../first-map.html`。打开生成的文件，点 ResNet 到 Transformer 的线，可以看到子层加法的原文。复制[这份完整 JSON](../examples/first-map.json) 制作自己的第一条线。换成目标论文的数据，并把 `lang` 设为 `zh`。

这份小样用两站、一线检查输入和输出。[Transformer 的完整数据](../examples/transformer.json)展示了同一条研究问题怎样同时接上历史关键词和未来分支。在解压目录运行 `python3 scripts/render_map.py examples/transformer.json ../transformer.html` 即可打开实图。制作自己的地图时，根据原文证据填写 `story`、`problems`、`reading` 和 `future`。缺哪一项证据，就在 `survey.gaps` 写下缺口。

## 字段

| 字段 | 内容 |
| --- | --- |
| `title`, `question`, `seed` | 标题、论文作者实际研究的问题、入口站 ID |
| `lanes[]` | `id, label`。用 `label` 写「长文档稀疏注意力」这类子领域 |
| `nodes[]` | `id, label, year, lane, title, authors, change, sources`。`year` 用整数，`lane` 引用线路 ID。`choice` 写作者自己的设计选择 |
| `edges[]` | `id, from, to, kind, label, why, sources`。`from` 和 `to` 引用站点 ID。`delta` 写「＋输入」这类短操作 |
| `sources[]` | `id, title, where, url`。`where` 写页节，`url` 指向原文。用于时代或问题判断时再填公开日期 `date` |
| `story[]` | `key, title, body, voice, asOf, target, sources`。`target` 直接填站或线的 ID，如 `"carry-input"`。`sources` 始终是来源 ID 的数组 |
| `survey` | `scope, queries[], gaps[]`。分别写检索范围、实际用过的查询、尚待补齐的证据 |
| `outlook` | `field, era, alternative, bet, test, sources[]`。分别写领域问题、条件变化、另一种可行办法、你的判断、改判检验和出处 |
| `reading` | 可选。直接随阅读路线出现的首发时和调研时背景 |
| `future.snapshots[]` | 未来分支的数据，每个时点各有时代条件、已发表的星标论文、方向和检验 |
| `climate` | 首发日期及相关自然年的 AI／深度学习关键词 |
| `problems.items[]` | 问题线路、贯穿多条线的研究及后续分歧 |

站点与连线的 ID 稳定且互不重名。一个具体段落对应一个来源 ID，可被多处引用。采用关系的线应能点进后作原文。资料不可得时在范围中写明，待核线可使用空出处列表。

| `kind` | 判定依据 |
| --- | --- |
| `build` | 后作确实采用或修改了这个部件 |
| `inspire` | 作者明说这里受到了启发 |
| `compare` | 找得到对照实验 |
| `context` | 后作放在背景或相关工作中 |
| `parallel` | 制图者并置了两种做法，分别给出处 |
| `pending` | 只有转述或暂缺原文 |

五问的 key 依次为 `origins`、`idea`、`timing`、`horizon`、`today`。后两项的 `asOf` 分别写首次公开日期和调研日期，同日也成立。用 `era` 写带日期的外部变化，`bet` 写谁能做出什么及所缺条件，`test` 写区分两条路径的对照。用 `voice` 给判断署明归属。单语在地图对象里填 `"lang": "zh"` 或 `"lang": "en"`。双语外层为 `{"en": {...}, "zh": {...}}`，两个对象共用站点、连线、出处 ID 和导览顺序。跨版本日期影响归属时，在来源卡说明。

## 随路线出现的时代背景

在每个语言版本的 `reading: {published, asOf, eras}` 中用 `YYYY-MM-DD` 填论文首次公开日与调研日。种子站填写论文全名和首次公开的年份。若导览、年度背景或后续分支也记录了这些日期，对应日期须一致。调研日应在首发日和实际制图当天之间。

跨年时，`eras` 按首发日、调研日的顺序填两项。同年时只填调研日一项。比如 2026 年读 2017 年的论文，自动得到两段背景。读 2026 年新作只有一段。同年里首发之后出现的证据，仍须注明是后来才有的。

每一项填 `date`、一句 `context` 和非空的 `sources` 列表。讲整个领域的变化时，引一份独立的同期材料。跨年时，调研日的背景至少有一项依据同时满足两个条件，既晚于论文首发日，又在调研日前十二个月以内。

| 方向 | 填什么 |
| --- | --- |
| `trend` | 截至该时点的十二个月内公开的另一项工作，以及它让哪项操作变得可做 |
| `revival` | 公开年份比该时点早二十至三十年的一篇论文，以及可借用的操作，两端年份都计入 |

每个方向填 `title`、`body`、`work`、`status` 和非空的 `sources`。`work` 指向搭配论文的来源 ID。种子与两条方向各选不同的论文。原文明确说明或实测了这项联系时填 `documented`。制图者提出的组合填 `proposal`。用 `body` 写清所借操作或可做的检验。

给每项依据标出所引版本的公开日期。精度只到月或年时，整个日期范围必须落在对应时间窗口里。缺材料的方向可以省略。双语使用相同的日期、方向、状态、论文和依据 ID。

完整地图和逐站总览（`?overview=1`）共用同一份证据。沿有据可查的关系画出早期方法、论文自己的设计和后来的分支。两篇论文可能各自回答同一个问题，问题线可以连接这两个答案。只有后作原文说清采用了前作的哪一步，才画成技术承接。制图者提出的方向标在提出设想的时点。

## 未来的路

第二张图在每种语言数据中使用下面的结构。这里引用的每个来源都在总表 `sources` 中填写所引版本的公开日期、网址和页节。只有整月或整年已经过去，才可使用只有月或年的日期。示例中的 ID 对应论文自己的来源表。每个分支填搭配的论文、两者怎样接上、想做出的结果、缺的条件、怎样检验。

```json
{
  "future": {
    "snapshots": [{
      "id": "today",
      "asOf": "2026-12-04",
      "era": "影响这条路线的一项时代变化。",
      "sources": ["era-report"],
      "branches": [{
        "id": "use-a-window",
        "paper": {"label": "搭配阅读的论文", "date": "2015-08-17", "sources": ["partner-paper"]},
        "bridge": "借用局部窗口",
        "outcome": "能翻译长文的模型",
        "why": "说明各自提供了什么，以及怎样结合。",
        "condition": "写出还欠缺的能力。",
        "test": "写出对照实验及会让你改判的观察。",
        "sources": ["seed-result", "partner-paper"]
      }]
    }]
  }
}
```

观察档位可用 `publication`、`today` 或与 `asOf` 相同的完整日期。每个分支的星标论文可以早于本文。实证论文日期最晚到观察日，推测终点不填写虚构发表年。通常一份 HTML 同时提供来路与去路。只有来路能查实时，交付已核实的地图，并在 `survey.gaps` 写明去路还缺的证据。

## 问题与年度关键词

年度数据写入 `climate: {published, years: [{year, trends}]}`。一年只填一次，截止到论文首次公开的年份。例如，2016 年论文的 2026 年资料放进 `reading.eras` 或 `future.snapshots`。年度词填 `id, label, signals, relation, note, paperSources`。`signals` 是当年背景的来源 ID 列表，`paperSources` 是种子论文自身的出处 ID 列表。`relation` 用 `documented`（作者明确说明）、`plausible`（读者推断）或 `none`（未见直接联系）。用 `#climate` 打开年度视图。

未来分支可另填 `trend: {id, label, status, mechanism, sources, historyIds}`。`sources` 指向带日期的依据，`historyIds` 指向历史关键词。要填 `observed`，至少一项结果须在种子论文首发后、观察日当天或之前公开。首发当天的快照只能把这种展望写成 `proposal`。新论文尚无后续实测时，写出一个能检验的方向即可。

每条问题包含 `id, label, origin, sources, steps`。可选的 `short` 用于图例上的短线名。每一步包含 `id, date, keyword, status, operation, result, remaining, sources`。实测用 `tested`，待试用 `proposal`，无已知联系用 `unlinked`。每个来源在这一步的日期前或当天已公开。

在 `problems.transfers[]` 中填写 `{step: "YYYY-MM-DD~STEP", historyIds: ["TREND"], routes: [{snapshot: "today", branch: "BRANCH"}]}`。使用同一份地图中的 ID。两条问题线在同一工作换乘时，两个步骤的 `id`、`date` 和站名 `keyword` 三项都须相同。各条线可以在 `result` 和 `remaining` 中分别写自己的发现。用 `?view=atlas&question=ID` 打开一条问题线路，`?view=history` 打开方法谱系。

## 采用与灵感

Transformer 在子层输出上加回输入，并在这里引用了 ResNet。这条线能证明采用了残差连接。关于“谁提出用自注意力替换循环”，作者在首页另有贡献说明。查想法的来历时，这两个问题各有自己的出处。[子层公式，第 3 页](https://arxiv.org/pdf/1706.03762#page=3) · [作者贡献，第 1 页](https://arxiv.org/pdf/1706.03762#page=1)

## 交付前试走

断网打开页面，找到本文、点入一条前作连线、展开原文位置，然后在这条线上换语言。用手机返回，走另一条线。联网后核对页节与关系是否相符。
