# Turn a research paper into a metro map

> “Imagine the darkness before the spark.”
>
> Michael J. Black, [*Novelty in Science*](https://perceiving-systems.blog/en/post/novelty-in-science) (2022)

[简体中文](LAUNCH.zh-CN.md) · [Open AhaMetro](https://infaaa.github.io/AhaMetro/)

Next stop, 1997. I got there with a 2017 paper in my hand.

I like doing paper archaeology. When I read Transformer, I wanted to know why its authors could drop recurrence in 2017. Translation models already used attention to align words across languages. GPUs could score many word pairs at once. The authors used attention between words in the same sentence, so the encoder could train on all positions in parallel. That made me curious about the models that read one word at a time. How did they remember the beginning of a sentence? Cho and colleagues used gates to decide how much information to keep at each word. In section 2.3 they credit LSTM with inspiring that design. That citation took me back to 1997. [Transformer, section 3.2](https://arxiv.org/pdf/1706.03762v7#page=5) · [Cho et al., section 2.3](https://arxiv.org/pdf/1406.1078v3#page=3)

Research often looks like a metro map to me. Several lines meet at one paper. I like finding the step its authors took once they got there. On the ResNet map, the rose line took me back to the small convolutional filters in VGG. Then I saw Figure 1 of ResNet. On CIFAR-10, a plain network with 56 layers fit the training data worse than one with 20. Why was it so hard for the extra layers just to pass the input through? A shortcut let the input go straight through a block. The block could learn how much to add. If nothing needed to change, it could learn zero. [ResNet, Figure 1](https://arxiv.org/pdf/1512.03385v1#page=1) · [ResNet, section 3.3](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf#page=3)

That reading habit became AhaMetro. Give your agent a paper and it draws an interactive map. Start with the whole route. Click a line to find the passage where the authors explain what they borrowed. At the publication date, you can see what researchers could already do. At today’s date, you can see which branches other researchers tested. Dashed lines mark ideas still worth trying. A star marks a paper to read alongside yours. Sometimes it appeared that year. Sometimes it is 30 years old.

One habit I borrowed from Feynman is to carry a few questions from paper to paper. How does a model keep an early clue in a long document? How do all those word pairs fit in GPU memory? Follow the green line from Transformer to Longformer and you find a model that attends to fewer pairs. Follow the violet line to FlashAttention and you find a way to compute exact attention with fewer trips to GPU memory. Those two questions give me somewhere to start the next time I pick up a paper on long documents. [Explore the Transformer map](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=en&overview=1)

One agent can build a map. If you connect several models, ask for discussion mode. Each agent reads the original papers, then they compare evidence before they draw a line. Transformer, ResNet, and BVSR each have a map and a short screen recording on the site. [Watch the recordings](https://infaaa.github.io/AhaMetro/#watch)

I built this for fun. I like opening a new paper and ending up with a thirty-year-old one on my desk. The code and the skill are open source. Enjoy the ride. [GitHub](https://github.com/inFaaa/AhaMetro) · [Download the skill](https://infaaa.github.io/AhaMetro/aha-metro.zip)
