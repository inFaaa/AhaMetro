# Next stop, 1997

Next stop, 1997. If you are heading for the Transformer, hop off at LSTM with me for a minute.

I made that announcement up. The Taiwanese band Sun Of Morning put a train announcement in *60km/h*. It came to mind while I was building a little metro for AI papers. I called it **AhaMetro**. [Listen to the track](https://www.youtube.com/watch?v=WEjYAbfAkko)

I like digging through old papers. I open something from 2017, follow one citation to 2014, and somehow end up in 1997. I want to know what researchers had on hand back then. Why did two ideas that had traveled separately for years suddenly fit together?

Take the VGG line into ResNet. It brings you the idea of stacking small convolution filters. It still leaves a rather good puzzle. In Figure 1 of the ResNet paper, a plain network with 56 layers fits even its training data worse than one with 20. He and his colleagues ask what happens if the extra layers only have to learn a correction to the input. When the best correction is zero, does that make the job easier? That little distance between noticing something odd and finding a good question is my favorite part of tracing a paper. [ResNet, Figure 1](https://arxiv.org/pdf/1512.03385v1#page=1)

Give AhaMetro a paper and it draws a map you can explore. Click a line to see what an earlier paper contributed. Open the station to see what the authors chose to do with it. You can also turn the clock back and ask what was worth trying when the paper appeared. Then come back to today and see what someone actually tried. Transformer and ResNet each have a map and a short recording. [Try the two maps](https://infaaa.github.io/AhaMetro/)

One agent can make the map. If you have a few models handy, add “discussion mode.” Let them read the papers independently and argue over whether a particular line belongs.

This is a for-fun project. I just like seeing researchers who worked decades apart meet on the same map. I am off to dig up the next paper. Enjoy the ride. [GitHub](https://github.com/inFaaa/AhaMetro) · [Download AhaMetro](https://infaaa.github.io/AhaMetro/aha-metro.zip)
