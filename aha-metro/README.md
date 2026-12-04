# AhaMetro

[简体中文](README.zh-CN.md)

[Open AhaMetro](https://infaaa.github.io/AhaMetro/). Open the [Transformer map](assets/lineage-map.html) or the [ResNet map](examples/resnet.html) in a browser. Both maps work offline. Paper links open online.

## Make a map

1. Copy the whole `aha-metro` folder into your agent’s skills directory. For a Codex project, use `.agents/skills/`.
2. Send your agent a paper link or PDF and ask it to use AhaMetro.
3. Open the HTML file that it returns.

> Use $aha-metro on this paper. Give me an interactive map in English.

If your chat tool accepts files and returns HTML, attach the [guide](SKILL.md), the [data format](references/map-format.md), and the [template](assets/lineage-map.html). Send the paper in the same chat.

If you build map data by hand, start with the [two-station JSON](examples/first-map.json). The [format guide](references/map-format.md) shows how to render it.

One agent can make the map. Add “discussion mode” to compare independent readings from connected agents. [Discussion guide](references/discussion.md)

## Follow a line

Find the source of a shortcut on the [map of Transformer methods](assets/lineage-map.html?view=history#edge=resnet-transformer). Change lines at [Longformer](assets/lineage-map.html?question=long-clue&change=2020-04-10~longformer&by=method). Go back to [June 2017](assets/lineage-map.html#future=publication) to see what the authors could try at the time.

Open the HTML to see the route overview. Branch colors show the methods that diverge. Dashed connections mark ideas to test. Follow a question across the papers, or choose the method map to trace what one paper took from another. Pick “Read stop by stop” to visit the year of the paper and the year of the survey. Each date can connect a recent advance and an idea from 20 to 30 years earlier. [Future routes](references/outlook.md) · [Apache License 2.0](LICENSE)
