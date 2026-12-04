# What comes next?

[简体中文](outlook.zh.md)

[2017 · At publication](../assets/lineage-map.html?lang=en#future=publication) · [2024 · Sora](../assets/lineage-map.html?lang=en#future=2024-02-15) · [2026 · CUDA Agent](../assets/lineage-map.html?lang=en#future=today&branch=kernel)

## Transformer

In 2017, the number of pairs in full attention grew with the square of sequence length. The authors proposed local attention for long inputs. A question they could ask then was whether an early clue still affected the answer at the end. [First version, Table 1](https://arxiv.org/pdf/1706.03762v1#page=6) · [Section 7](https://arxiv.org/pdf/1706.03762v1#page=10)

Longformer combined local windows with selected global positions for long documents in 2020. FlashAttention kept full attention and reduced memory traffic in 2022. Today, a reader can move the decisive clue outside the local window and compare the two approaches under the same memory budget. [Longformer](https://arxiv.org/abs/2004.05150) · [FlashAttention](https://arxiv.org/abs/2205.14135)

## PrevisWorld

Take December 1, 2026 as the starting point. VideoCoCo already turned a rough 3D draft into video. Filmmakers in the PrevizWhiz study described how hard it was to match a specific intent. In PrevisWorld, all four generators followed instructions better with the detailed draft than with the rough draft. All four scored lower on natural motion. Both the drafts and prompts varied. [VideoCoCo, section 3.2](https://arxiv.org/html/2607.27380v2#S3.SS2) · [PrevizWhiz interviews](https://arxiv.org/html/2602.03838v1#S5.SS3.SSS3) · [PrevisWorld, Table 5](https://arxiv.org/html/2612.02018v1#S5.T5)

The map maker proposes an editor that lets a director delay a cup handoff by one beat. The recipient still holds the cup after the cut. The actor has room to reach for it naturally. This requires a way to store handoff time and cup ownership separately. Give this editor and a direct video editor the same footage, request, and time budget. Ask blind viewers to judge timing, ownership, and motion. Equal results weaken the case for storing the event separately.
