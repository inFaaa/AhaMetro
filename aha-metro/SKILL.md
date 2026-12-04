---
name: aha-metro
description: Trace a paper, method, or research field through primary sources. Build an interactive subway map that shows what later work used and how an idea became possible. 用于文献调研、方法谱系、研究想法溯源与未来推演。
---

# AhaMetro

[中文完整指南](references/workflow.zh.md) · [Open the example and reusable map](assets/lineage-map.html)

A paper link, identifier, or PDF is enough. Open the paper, trace its sources, and return a finished interactive map. Build the map yourself. Use the reader’s language. When they request both languages, keep the research, controls, and sources equivalent.

## Five stops for one paper

Give each paper its own map. Make these five answers direct entry points in the guided tour. Keep one answer visible at a time. Each answer needs a short claim, its speaker or status, a station or connection, and a source the reader can open. If the evidence runs out, identify the missing passage or observation at that stop. A narrower request can focus on the stops the reader chooses.

| Stop | Question to answer |
| --- | --- |
| Origins | Which operation changed hands? Walk from an earlier paper to the seed through the later paper’s own account. |
| The idea | What failure or observation led to the design choice? Attribute the authors’ account and label any reconstruction of your own. |
| Why then? | Which capability had matured? Name what it let the authors do, one older prerequisite, and the decision they still faced. |
| Next, as of publication | Stand at the seed’s first public date. Give a next experiment or application that made sense then and an observation that would favor an alternative. Use evidence available by that date. Label the authors’ outlook or your own period-based inference. |
| A lesson for today | Return to the date of the survey. Use a later result or current practice to test the old expectation. Name one decision the reader can make differently, the conditions where it applies, and a source. For a recent seed, label any untested implication. |

Use one agent by default. That agent searches, checks the primary sources, challenges a consequential connection, then makes the map. If the user requests discussion, independent agents can investigate the same disputed transfer or explanation. Use the providers actually available, including a mix if requested. Follow the [discussion guide](references/discussion.md) and return one map with the same five stops.

## Start with a puzzle

With a seed paper, open the introduction, the design passage, and the comparison that tests the claim. Pick a choice that the reader can point to. For example, where did the plus sign inside the Transformer come from?

With a research topic, name the problem, who needs the result, and what they count as success. Find papers that solve the same problem in different ways. Use a representative paper as the entry station and give each approach a route. Say how you chose the entry.

## Work back through the literature

1. Describe the operation in ordinary words. Search for the action, old terms, and terms from neighboring fields. Search title variants and check the versions.
2. Follow the seed’s references, then the references of each important predecessor. Read the passage where the later paper describes the earlier work. Follow citations forward to find revisions and alternatives. Look for a relevant precedent beyond the seed’s bibliography when possible.
3. Add a station when a paper changes an operation. Record its input, output, change, year convention, and primary source with a page, section, figure, or equation. Give shared methods a route name. Attribute each station to an identifiable work.
4. Label each connection with the action the evidence supports. Distinguish reuse, explicit inspiration, experimental comparison, cited context, and a comparison that you introduce. Put a source from the later work on each adoption edge. Mark missing or secondhand evidence as pending.
5. Stop tracing a branch when its origin is clear for this question, the term changes meaning, or the available sources run out. Record the specific reason. Keep useful search terms, excluded alternatives, and the next open question under research scope. Respect any limits on sources.

Write a short operation on each documented transfer. Use a sign with a verb or object when it helps: “+ word alignment,” “remove recurrence,” or “keep the encoder.” At a junction, label each incoming connection separately. In the station card, name the paper’s own design choice in one sentence. A known component can support the choice without explaining the whole paper. Use “comparison” or “context” on edges with that evidence.

## Reconstruct the idea

Start with one failure or decision from the seed. Trace the capabilities that met there. For each branch, say what its earlier method could do, what later became possible, and where the seed used it. Give the reader one concrete example across the transfer.

Say who supplied the explanation. Attribute a stated motive to the authors. Label your reconstruction as an interpretation. A contemporary use, shared author, or later success does not establish what sparked the idea. If the paper credits a person or prior work, link the passage.

Identify the design choice the authors still had to make. Remove a proposed enabling condition in thought. Specify what operation, observation, or comparison disappears. If an easier alternative survives, narrow the claim. A prior result can motivate a new hypothesis without establishing it.

## Give the reader a route

Write the research into a local JSON file using the [map format](references/map-format.md). With Python 3 available, run `python3 <skill-folder>/scripts/render_map.py map.json my-paper.html`. The [renderer](scripts/render_map.py) inserts the data into the bundled [offline map](assets/lineage-map.html). It needs no extra packages. In an HTML artifact tool, copy the map and replace its data block directly. Give the reader the finished HTML. Preserve existing IDs when extending a map.

Open on one question, a visible route into the seed, and the map. A station reveals one change. A connection reveals one transfer and a passage the reader can open. Put author details, extra sources, search scope, and longer explanations behind a deliberate action. Show the idea one step at a time. Keep the selected station or connection visible when the reader changes language, opens evidence, or goes back.

Use names for the technical choices on each route. Show time from left to right on computers and from top to bottom on phones. Let readers switch direction without losing their place. Keep the direction in shared links. Let readers operate the map with touch or a keyboard. Keep a path from a station card to its connections for readers who cannot tap a thin line. If the user requests another format, keep the same evidence and adapt the presentation.

## Keep the two time horizons distinct

Define the field’s lasting purpose without the seed’s model or metric. Find a dated change in tools, costs, or practice. Trace how it affects the seed’s approach and its strongest alternative. Name the ability the field needs and the implementations that can provide it. Describe a comparison that can change your judgment. Place published precedents on the historical map. Use the publication cutoff for stop four. Use later evidence and a survey date for stop five. Put longer analysis in the optional outlook panel.

Before delivery, follow a branch from an early station into the seed. Open a source for the most consequential connection. Test a connection that only supplies context. Confirm that a fresh reader can find the seed, explain its choice, and get back to the map.
