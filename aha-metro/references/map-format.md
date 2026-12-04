# Map data

[简体中文](map-format.zh.md)

[Open a working map](../assets/lineage-map.html?lang=en)

Save the research as JSON. Run `python3 <skill-folder>/scripts/render_map.py map.json my-paper.html` and give the reader the HTML. It opens the full atlas directly. For a tool that only edits HTML, copy the template, replace the JSON inside `<script type="application/json" id="map-data">`, and escape literal `<` as `\u003c`. The same data drives the maps, source cards, and guided tour.

## Start with one connection

From the extracted `aha-metro` folder, run `python3 scripts/render_map.py examples/first-map.json ../first-map.html`. Open the output and select the line from ResNet to Transformer. Open the source for the addition around each sublayer. Copy the [complete JSON example](../examples/first-map.json) and replace its data with your evidence.

The small example tests the format. A research map also explains the question, the era, and a possible next step. Add `story`, `problems`, `reading`, and `future` where sources support them. Record missing evidence in `survey.gaps`.

The [complete Transformer example](../examples/transformer.json) connects a research question to a historical trend and a later paper. From the skill directory, run `python3 scripts/render_map.py examples/transformer.json ../transformer.html`.

## Fields

| Key | Contents |
| --- | --- |
| `title`, `question`, `seed` | Short title, the question the paper investigated, entry station ID |
| `lanes[]` | `id, label`. Use a technical subfield such as sparse document attention for the label |
| `nodes[]` | `id, label, year, lane, title, authors, change, sources`; add `choice` for the paper’s own decision |
| `edges[]` | `id, from, to, kind, label, why, sources`; use `delta` for the short operation on the line |
| `sources[]` | `id, title, where, url`. Add the public `date` for a source used on a dated route |
| `story[]` | `key, title, body, voice, asOf, target, sources`. Use a station or edge ID such as `"carry-input"` for `target` |
| `survey` | Optional: `scope, queries[], gaps[]` |
| `outlook` | Optional: `field, era, alternative, bet, test, sources[]` |
| `reading` | Optional opening context at first publication and at the survey date |
| `future.snapshots[]` | Observation date, evidence about that era, and proposed branches |
| `climate` | First public date and annual AI or deep learning themes |
| `problems.items[]` | Lasting field questions and the methods that address them |

Use stable, distinct IDs for nodes and edges. Keep one source ID per passage. A source can support several claims. Put a later paper’s page directly on the edge that it supports. Describe an unavailable source under scope. Use an empty list if a pending connection has no verified passage.

| `kind` | Meaning |
| --- | --- |
| `build` | Reuses or changes a component |
| `inspire` | Credits an idea as inspiration |
| `compare` | Tests against the earlier method |
| `context` | Cites it as background |
| `parallel` | A comparison by the map author |
| `pending` | Needs verification |

Use the five story keys in this order: `origins`, `idea`, `timing`, `horizon`, `today`. Set `horizon.asOf` to the first public date and `today.asOf` to the survey date. These dates can match. Store the dated change in `outlook.era`, the possible outcome and missing condition in `bet`, and a decisive comparison in `test`. Use `voice` to attribute an author's plan or the map maker's inference. A station’s `choice` is a design decision. An edge’s `delta` describes only what passed along that edge.

For a single language, use one map object and set `lang` to `zh` or `en`. For two languages, use `{"zh": {...}, "en": {...}}`. Match node, edge, route, source, and story target IDs. Translate the visible labels, source locations, and interpretations. Keep paper titles and names as published. Bilingual maps open in English. Open `?lang=zh` for Chinese. Use `#node=ID`, `#edge=ID`, or `#story=1` through `#story=5` for a direct link.

## Automatic context

Add `reading: {published, asOf, eras}` to each language. Use exact dates for first publication and the survey in `YYYY-MM-DD` format. Give the seed station the paper’s full title and its first public year. Match any dates in the tour, climate, and forward snapshots. Keep the survey date between first publication and the day you make the map.

For different calendar years, place the `published` entry first and the `asOf` entry second in `eras`. For the same year, supply one entry dated `asOf`. A 2017 paper surveyed in 2026 gets two contexts. A 2026 paper in the same survey gets one. Describe a development after first publication as later evidence even if both dates fall in the same year.

Each entry has `date`, a short `context`, and a nonempty `sources` list. Cite an independent contemporary source for a claim about the wider field. For a later survey year, cite a signal from after first publication and within the twelve months ending on the survey date.

| Direction | What to record |
| --- | --- |
| `trend` | A distinct work published within the twelve months ending on the entry date, and the operation it puts within reach |
| `revival` | An operation from a paper published 20 to 30 calendar years before this entry, inclusive |

Each direction has `title`, `body`, `work`, `status`, and a nonempty `sources` list. Set `work` to the source ID for a partner paper. Use different papers for the seed and its partners. Set `status` to `documented` when a source states or demonstrates the connection. Use `proposal` for a pairing you suggest. Describe the operation or test in `body`.

Date each source by the cited version. A partial date counts only if its entire possible range falls within the relevant interval. Omit an unsupported direction. Both languages share dates, directions, status, partner IDs, and evidence IDs.

The full atlas and the optional stop-by-stop overview (`?overview=1`) use the same evidence. Include the early methods, the paper’s design choice, and later work when sources support those connections. A question can connect different answers without a claim that one author adopted the other method. Keep the question route distinct from a documented line of descent. Mark a proposed connection at the date of the suggestion.

## The forward map

For the forward map, use the following shape for each language. Each source cited here needs a public `url`, a passage in `where`, and a `date` on its entry in the main `sources` list. Store the date of the cited version. Use a full date near a cutoff. For an uncertain day or month, use `YYYY-MM` or `YYYY` only if the entire period falls on or before the cutoff.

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

## Questions and annual keywords

Include each year once in `climate.years`. End this list at the year of first publication. Put later evidence in `reading.eras` or `future.snapshots`.

Use `climate: {published, years: [{year, trends}]}`. Use a distinct ID for each trend across years. Each trend needs `id, label, signals, relation, note, paperSources`. Both reference lists contain source IDs. Date every cited source with `sources[].date`. Include a signal from the listed year. A documented link also needs the seed paper’s own dated passage. Use `documented`, `plausible`, or `none`. The annual view opens at `#climate`.

A future branch can include `trend: {id, label, status, mechanism, sources, historyIds}`. Use `observed` for a documented later result. Use `proposal` for an open direction. Link relevant historical keywords through `historyIds`. A related, older paper can be the starred partner in either case.

An observed result needs a source dated after first publication and on or before the snapshot date. Use `proposal` for a possible direction on the publication date.

Use `problems.items[]: {id, label, origin, sources, steps}`. Add `short` for a compact line name in the legend. For each step supply `id, date, keyword, status, operation, result, remaining, sources`. Use `tested`, `proposal`, or `unlinked`. Write one short statement per field. For a proposed result, name the test. Sources for each step must already be public on its observation date. Give each question independent evidence.

For a shared station, use the same `id`, `date`, and `keyword` on each question line. Describe each line’s own finding in `result` and `remaining`. Give different operations distinct IDs. Select a question with `?question=ID`. Select a method with `?question=ID&change=YYYY-MM-DD~STEP&by=method`. Open `?view=history` for the historical map. The map supports single-language and bilingual data.

Use `problems.transfers[]` to link a question station with an annual term or a future branch. Supply `{step: "YYYY-MM-DD~STEP", historyIds: ["TREND"], routes: [{snapshot: "DATE", branch: "BRANCH"}]}`. Use IDs from the same paper. The annual term then links back to the question map. Labels and dates stay visible at each transfer.

## Example connection

The Transformer places a residual connection around each sublayer and cites He and colleagues. Label this connection “adds the input back around each sublayer.” A separate author note credits Jakob Uszkoreit with proposing self-attention in place of recurrence. Use these two passages for the two different claims. [Transformer §3.1](https://arxiv.org/pdf/1706.03762#page=3) · [Author contributions, page 1](https://arxiv.org/pdf/1706.03762#page=1)

## Smallest useful test

Open the file offline. Start at the seed, select one incoming connection, and open its source locator. Switch languages on that connection. On a phone, return to the map and try a different branch. Compare the selected relationship and the source with the original paper.
