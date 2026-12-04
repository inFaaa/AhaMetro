---
name: aha-metro
description: Trace a paper through specific methods, shared research questions, and dated AI trends on an interactive subway map.
---

# AhaMetro

[中文完整指南](references/workflow.zh.md) · [Open the example and reusable map](assets/lineage-map.html)

A paper link, identifier, or PDF is enough. Return one interactive HTML file per paper. Open the file on the route overview. Show the seed paper, its incoming methods, the branches after it, and a question that connects them when the evidence allows. A reader can open all questions at `?view=atlas`, or methods at `?view=history`. A bilingual map opens in English and links to Chinese. Both languages use the same evidence.

For the first data file, copy the [two-station example](examples/first-map.json). It shows every key for one documented connection. The [map format](references/map-format.md) explains how to add the question and the dated branches.

## Read one junction in two ways

On the subfield map, trace an operation between papers. On the question map, follow the answers people tried for one lasting problem. The two routes meet at the paper’s own design choice. Link to its “Why then?” stop (`#story=3` in a complete tour).

Use `question` for the problem the authors actually tested. Name the task, the obstacle and the outcome a reader can observe. Ground it in the introduction and an experiment or argument. For each question line, put the question in `label` and one concrete starting condition in `origin`. At a station, say what changed and what its evidence answers. Separate training from inference and training error from test error when they matter. Mark a later analogy as an extension. Keep the paper’s own question visible on the first page.

Design the overview for someone who has not read the paper. Show the shape of the whole route in a single view, including on a phone. Use a short verb on each exit. Give distinct technical branches their own colors when sources show a fork. Keep one color through the same branch. A single line needs no extra color. Reserve a separate color for a question that crosses branches. Draw a connection only when its evidence supports the relation. Draw tested connections as solid lines. Use a dashed line for a proposed connection, even when both papers already exist. Use dots for background references. Let the reader choose any visible stop or follow the route in order. Open one note at a time, with its source one tap away. Provide a way back to the overview from every stop.

For a research map, fill `reading` with dated evidence from the paper and the survey. Record missing evidence in `survey.gaps`. Place each era on the ride at its date. If they fall in the same calendar year, show the survey date once. At each date, explain which change in the field made an experiment possible. Pair it with one current line of work and one idea from 20 to 30 calendar years earlier when the sources support them. Name the operation someone can borrow and a concrete test. Use `proposal` for a comparison that you suggest. Use `documented` when the paper supports the link, and point to its passage.

This design draws on a Feynman-inspired reading habit. Keep a small set of questions in mind. When a method appears, explain in everyday words how it can help with one of them. If the explanation depends on a missing step, show that gap.

At each important junction, identify the old bottleneck, a capability available by that date, and the choice the authors made. Show the change with a dated example. Keep earlier prerequisites separate from recent advances. A theme can have no documented role in that paper. In that case, leave it in the annual context. Put the short explanation on the card and the primary evidence one click away.

## Choose the scale of a line

Label each track color above the map. Use method names on the history map and question names on the question map. Keep each method branch the same color across views. Let readers select a name to highlight its track and stations. Show a sample of each symbol that appears. Pair a proposed connection with a dashed line and a short label.

On the history map, name each line after a technical subfield that the paper actually draws on. Identify the object and the operation that changes it. An umbrella such as computer vision belongs in the search scope. A term that still fits both sides of a fork needs a closer look. In translation, soft word alignment and residual shortcuts enter Transformer at different components. Later, Longformer changes which token pairs connect. FlashAttention keeps all pairs and changes how the GPU reads memory. Give each branch its own name. Follow the original sources when the evidence supports only one branch.

Place a short operation on each connection. At the junction, name the choice that belongs to the new paper. Put persistent questions in the question view. Put broad trends in the annual view.

## Build the question lines

Find five to ten lasting problems that researchers can recognize across papers in this field. If the reader supplies favorite questions, start with their wording. With only a paper, derive the questions from primary sources. Choose questions with different success conditions. Ground each in a primary source. Ask what failed, what a new method changed, what the authors tested, and what remained open. Use fewer questions if the evidence runs out.

For AI papers, also survey the wider AI and deep learning community. Aim for five to ten themes per relevant year when the evidence allows. Look back six and twelve months from the first public version. Put each source on the date its evidence became public. Record documented links, plausible links, and themes without a documented role. Use the annual survey to select the context for the route. Keep the full year index in the atlas.

Use the [research and interaction guide](references/questions-and-trends.md). Give a shared method the same step ID and date wherever it addresses another question. Those lines meet on the map. Let later answers branch again. A reader can pick a problem or a new method. Deliver this interaction in HTML. Keep long explanations behind the source links.

## Five stops for one paper

Give each paper its own map. Make these five answers direct entry points in the guided tour. Keep one answer visible at a time. Each answer needs a short claim, its speaker or status, a station or connection, and a source the reader can open. If the evidence runs out, identify the missing passage or observation at that stop. A narrower request can focus on the stops the reader chooses.

| Stop | Question to answer |
| --- | --- |
| Origins | Which operation changed hands? Walk from an earlier paper to the seed through the later paper’s own account. |
| The idea | What failure or observation led to the design choice? Attribute the authors’ account and label any reconstruction of your own. |
| Why then? | Which capability had matured? Name what it let the authors do, one older prerequisite, and the decision they still faced. |
| Next, as of publication | What did this result put within reach? Name something a researcher or practitioner can now build, measure, or decide. Use evidence available at the first public date. Attribute the outlook to the authors or the map maker. |
| A lesson for today | Which later result tested that idea? If the question is still open, name the comparison that can resolve it and the decision that depends on it. |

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

Hand over the HTML itself. A fresh reader sees the full map on the first open, including offline. The first page is the same route overview as `?overview=1`. An incoming station link marks the selected stop there. One click opens its note. Locate each era on the route and reveal its context at its stop. Keep the selected station when the reader changes language or uses the browser’s Back button.

Use names for the technical choices on each route. Show time from left to right on computers and from top to bottom on phones. Let readers switch direction without losing their place. Keep the direction in shared links. Let readers operate the map with touch or a keyboard. Keep a path from a station card to its connections for readers who cannot tap a thin line. If the user requests another format, keep the same evidence and adapt the presentation.

## Forecast from the paper’s setting

Use the evidence available for each question. An old question can still be open. A recent paper can already have a tested follow-up.

1. Name the task people want to do. Find a dated source for a change in tools, cost, data, or practice that affected it.
2. Trace the change to one operation the paper demonstrated. For an evaluation paper, identify the failure its test can now reveal.
3. Follow that operation one step forward. Name the person, the concrete result they can produce, and the missing condition.
4. Look for a working precedent or a competing method. Move an existing demonstration onto the historical map. Name one observable result that can change your forecast.

For a classic, reconstruct a feasible next step with sources available at publication. At the next stop, open a later work and show what people actually built. For an open frontier, date the forecast. Link the paper’s evidence and a source for the outside condition. Use stop four for the possible result and stop five for a decision someone can test today. The two dates can coincide. Attribute a team’s stated plans to that team. Label your own forecast as an inference.

Keep one sentence on the card. Put the premises, alternative, and test in the expandable outlook. See [two worked readings](references/outlook.md).

From either reading, let readers continue into the dated forward map. Start at the seed. Mark each published partner with a ★ and its actual publication date. Follow it with a proposed outcome. Label the connection with the operation to borrow. Open the branch card to explain what each paper supplies, the new design choice, the missing condition, and a comparison that can change the prediction.

Look for both recent work and older techniques outside the immediate lineage. Select a partner when the combination changes what someone can do. Date the event that matters for that branch and cite a primary source for it. A public demonstration and public access can have different dates. A partner can predate the seed. Its position in the forward map shows how someone can use it.

An intermediate event can have its own stop in the full atlas. Use only material available by the observation date, including the cited revision. If someone already demonstrated a proposed result, credit that work and narrow the open question. If a pairing lacks a source, omit it from the reading view and record the gap under survey scope.

Before delivery, follow a branch from an early station into the seed. Open a source for the most consequential connection. Test a connection that only supplies context. Confirm that a fresh reader can find the seed, explain its choice, and get back to the map.
