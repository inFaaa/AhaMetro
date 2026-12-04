# 把一篇论文画成地铁图

> “Imagine the darkness before the spark.”
>
> Michael J. Black，[《Novelty in Science》](https://perceiving-systems.blog/en/post/novelty-in-science)（2022）

[English](LAUNCH.en.md) · [打开 AhaMetro](https://infaaa.github.io/AhaMetro/?lang=zh)

下一站，1997。出发的时候，我手里明明只有一篇 2017 年的 Transformer。

众所周知，我读 paper 喜欢考古。读 Transformer，我想知道的是，为什么偏偏到 2017 年，翻译模型就敢拿掉循环了？那时模型已经会用注意力对齐原文和译文，GPU 也能同时给很多词对打分。作者把注意力用到同一句话里的词上，让编码器在训练时能一次处理所有位置。我接着好奇，以前要一个词一个词地读，读到句尾还怎么记得开头？Cho 等人给模型加了门，决定前一个词留下的信息要保留多少。他们在第 2.3 节写明，这个设计受到了 LSTM 的启发。就这样，我翻到了 1997 年。[Transformer 第 3.2 节](https://arxiv.org/pdf/1706.03762v7#page=5) · [Cho 等人，第 2.3 节](https://arxiv.org/pdf/1406.1078v3#page=3)

我觉得研究的发展有点像地铁。几条线会在一篇论文里交会，但作者在换乘站迈出的那一步，也值得单独看。读 ResNet 时，我顺着粉线看到了 VGG 留下的小卷积核。真正让我停下来的是 ResNet 的图 1。在 CIFAR-10 上，56 层的普通网络连训练集都学得不如 20 层的。多出来的层，怎么连原样传过去都这么难？作者给每个卷积块接了一条捷径，让输入直接通过，卷积只学该改多少。什么都不用改时，学一个零就行。[ResNet 图 1](https://arxiv.org/pdf/1512.03385v1#page=1) · [ResNet 第 3.3 节](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf#page=3)

于是有了 AhaMetro。给 Agent 一篇论文，它会画出一张能点的地铁图。先看几条技术支线在哪里交会，再点一条线，翻到作者说自己借了什么的那一页。还可以站在论文发表那天，看看手头有哪些条件，再换到今天，看后来谁实际走过哪条路。虚线留给还值得一试的连接。带星号的论文可以拿来并排读，有时是当年的新作，有时是二三十年前的老办法。

受费曼学习法启发，我喜欢带着几道老问题读新论文。比如，模型读一篇长文章，怎么把开头的线索传到结尾？那么多词对又怎么装进显存？从 Transformer 出发，绿线到 Longformer，它只计算选中的词对。紫线到 FlashAttention，它保留精确计算，把数据分块，少读写几趟显存。下次遇到一篇讲长文本的新作，我就知道自己想先问什么了。[试走 Transformer 地图](https://infaaa.github.io/AhaMetro/maps/transformer.html?lang=zh&overview=1)

一个 Agent 就能画图。手边正好连着几个模型，就加一句「用讨论模式」，让它们各自翻原文，再一起核对哪条线该连。Transformer、ResNet 和 BVSR 各有一张地图和一段操作实录，选一篇就能跟着走。[看三段实录](https://infaaa.github.io/AhaMetro/?lang=zh#watch)

这是个 for fun 的小项目。我就是挺喜欢这种感觉，本来只想搞懂一篇新论文，结果桌上摊开了三十年前的旧作。哼，我去挖下一篇了。代码和 Skill 都开源了，大家 enjoy。[GitHub](https://github.com/inFaaa/AhaMetro) · [下载 Skill](https://infaaa.github.io/AhaMetro/aha-metro.zip)
