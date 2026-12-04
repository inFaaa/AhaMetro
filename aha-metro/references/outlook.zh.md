# 下一站能做出什么

[English](outlook.md)

[2017 · 发表当年](../assets/lineage-map.html?lang=zh#future=publication) · [2024 · Sora](../assets/lineage-map.html?lang=zh#future=2024-02-15) · [2026 · CUDA Agent](../assets/lineage-map.html?lang=zh#future=today&branch=kernel)

## Transformer · 经典论文

2017 年，Transformer 把一个序列中任意两个位置直接连上，每层需要比较的位置对随序列长度平方增长。作者在首版结尾提出，对长输入可以试局部注意力。站回当年，一个具体问题是，把一篇长文交给模型，只看附近的词，开头的线索还能不能影响结尾的判断？[首版表 1，第 6 页](https://arxiv.org/pdf/1706.03762v1#page=6) · [首版 §7，第 10 页](https://arxiv.org/pdf/1706.03762v1#page=10)

到 2020 年，Longformer 已把局部窗口和少数全局位置结合，用来处理长文档。到 2022 年，FlashAttention 走出了另一条路，保留完整注意力，通过减少显存读写来加速。今天如果要做长文问答，可以把关键线索移到窗口外，在同一显存预算下比较这两种做法。[Longformer](https://arxiv.org/abs/2004.05150) · [FlashAttention](https://arxiv.org/abs/2205.14135)

## PrevisWorld · 刚发表的评测

以 2026 年 12 月 1 日为观察点。创作者已能把三维草稿送进视频生成器，预演工具的使用者仍提到按导演意图修改动作很费工。PrevisWorld 把三档草稿配上同一创作任务。表 5 的四个后端从粗档到细档都更贴合指令，动作自然度却都下降。比较中草稿和提示都会变。[VideoCoCo §3.2](https://arxiv.org/html/2607.27380v2#S3.SS2) · [PrevizWhiz 访谈 §5.3.3](https://arxiv.org/html/2602.03838v1#S5.SS3.SSS3) · [PrevisWorld 表 5](https://arxiv.org/html/2612.02018v1#S5.T5)

制图者推测，一个值得做的原型是让导演把递杯子推迟一拍，下一镜仍由接杯者拿杯子，演员可以自然地伸手。前提是系统能单独记录交接时刻和持杯人。今天就能试一个对照。给事件编辑器和直接改视频的编辑器相同素材、修改指令和时间预算，盲看交接是否准时、下一镜谁拿杯子、手势是否自然。如果直接改视频也能同样稳定地改对，单独维护事件记录的理由就弱了。这是建议检验的原型。
