# What comes next? · 下一站能做出什么

[2017 · 发表时 / At publication](../assets/lineage-map.html#future=publication) · [2024 · Sora](../assets/lineage-map.html#future=2024-02-15) · [2026 · CUDA Agent](../assets/lineage-map.html#future=today&branch=kernel)

## Transformer · 经典论文

2017 年，Transformer 把一个序列中任意两个位置直接连上，每层需要比较的位置对随序列长度平方增长。作者在首版结尾提出，对长输入可以试局部注意力。站回当年，一个具体问题是，把一篇长文交给模型，只看附近的词，开头的线索还能不能影响结尾的判断？[首版表 1，第 6 页](https://arxiv.org/pdf/1706.03762v1#page=6) · [首版 §7，第 10 页](https://arxiv.org/pdf/1706.03762v1#page=10)

到 2020 年，Longformer 已把局部窗口和少数全局位置结合，用来处理长文档。到 2022 年，FlashAttention 走出了另一条路，保留完整注意力，通过减少显存读写来加速。今天如果要做长文问答，可以把关键线索移到窗口外，在同一显存预算下比较这两种做法。[Longformer](https://arxiv.org/abs/2004.05150) · [FlashAttention](https://arxiv.org/abs/2205.14135)

In 2017, the number of pairs in full attention grew with the square of sequence length. The authors proposed local attention for long inputs. A question they could ask then was whether an early clue still affected the answer at the end. [First version, Table 1](https://arxiv.org/pdf/1706.03762v1#page=6) · [Section 7](https://arxiv.org/pdf/1706.03762v1#page=10)

Longformer combined local windows with selected global positions for long documents in 2020. FlashAttention kept full attention and reduced memory traffic in 2022. Today, a reader can move the decisive clue outside the local window and compare the two approaches under the same memory budget. [Longformer](https://arxiv.org/abs/2004.05150) · [FlashAttention](https://arxiv.org/abs/2205.14135)

## PrevisWorld · 刚发表的评测

以 2026 年 12 月 1 日为观察点。创作者已能把三维草稿送进视频生成器，预演工具的使用者仍提到按导演意图修改动作很费工。PrevisWorld 把三档草稿配上同一创作任务。表 5 的四个后端从粗档到细档都更贴合指令，动作自然度却都下降。比较中草稿和提示都会变。[VideoCoCo §3.2](https://arxiv.org/html/2607.27380v2#S3.SS2) · [PrevizWhiz 访谈 §5.3.3](https://arxiv.org/html/2602.03838v1#S5.SS3.SSS3) · [PrevisWorld 表 5](https://arxiv.org/html/2612.02018v1#S5.T5)

制图者推测，一个值得做的原型是让导演把递杯子推迟一拍，下一镜仍由接杯者拿杯子，演员可以自然地伸手。前提是系统能单独记录交接时刻和持杯人。今天就能试一个对照。给事件编辑器和直接改视频的编辑器相同素材、修改指令和时间预算，盲看交接是否准时、下一镜谁拿杯子、手势是否自然。如果直接改视频也能同样稳定地改对，单独维护事件记录的理由就弱了。这是建议检验的原型。

Take December 1, 2026 as the starting point. VideoCoCo already turned a rough 3D draft into video. Filmmakers in the PrevizWhiz study described how hard it was to match a specific intent. In PrevisWorld, all four generators followed instructions better with the detailed draft than with the rough draft. All four scored lower on natural motion. Both the drafts and prompts varied. [VideoCoCo, section 3.2](https://arxiv.org/html/2607.27380v2#S3.SS2) · [PrevizWhiz interviews](https://arxiv.org/html/2602.03838v1#S5.SS3.SSS3) · [PrevisWorld, Table 5](https://arxiv.org/html/2612.02018v1#S5.T5)

The map maker proposes an editor that lets a director delay a cup handoff by one beat. The recipient still holds the cup after the cut. The actor has room to reach for it naturally. This requires a way to store handoff time and cup ownership separately. Give this editor and a direct video editor the same footage, request, and time budget. Ask blind viewers to judge timing, ownership, and motion. Equal results weaken the case for storing the event separately.
