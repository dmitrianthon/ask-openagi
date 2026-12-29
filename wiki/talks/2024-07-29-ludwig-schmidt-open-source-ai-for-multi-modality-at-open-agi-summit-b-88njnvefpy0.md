# Ludwig Schmidt: Open Source AI for Multi-Modality at Open AGI Summit Brussels

[Watch on YouTube](https://www.youtube.com/watch?v=88nJnvEfpy0) · Open AGI Summit, Brussels 2024 · published 2024-07-29 · 11:43

- [Ludwig Schmidt](../speakers/ludwig-schmidt.md), University of Washington

Explore the advancements in open-source AI for multi-modality with Professor Ludwig Schmidt from the University of Washington, Stanford, and Anthropic, as he presents at the Open AGI Summit in Brussels on July 7th, 2024.

## Highlights

Lightly cleaned up from the captions.

> “By now our best checkpoints are substantially better than the checkpoints that OpenAI released back then.”
>
> Ludwig Schmidt. [Ludwig Schmidt: Open Source AI for Multi-Modality at Open AGI Summit Brussels](../../wiki/talks/2024-07-29-ludwig-schmidt-open-source-ai-for-multi-modality-at-open-agi-summit-b-88njnvefpy0.md), [6:05](https://www.youtube.com/watch?v=88nJnvEfpy0&t=365s) *Contains a claim to check.*

> “Compared to Llama 3 8B, we're getting almost the same performance using six times less compute.”
>
> Ludwig Schmidt. [Ludwig Schmidt: Open Source AI for Multi-Modality at Open AGI Summit Brussels](../../wiki/talks/2024-07-29-ludwig-schmidt-open-source-ai-for-multi-modality-at-open-agi-summit-b-88njnvefpy0.md), [9:08](https://www.youtube.com/watch?v=88nJnvEfpy0&t=548s) *Contains a claim to check.*

> “There's so much data on the internet, we're far from exhausting all of it.”
>
> Ludwig Schmidt. [Ludwig Schmidt: Open Source AI for Multi-Modality at Open AGI Summit Brussels](../../wiki/talks/2024-07-29-ludwig-schmidt-open-source-ai-for-multi-modality-at-open-agi-summit-b-88njnvefpy0.md), [9:08](https://www.youtube.com/watch?v=88nJnvEfpy0&t=548s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:01](https://www.youtube.com/watch?v=88nJnvEfpy0&t=1s) okay hey everyone um I'm Ludwick I'm excited to be here today at least virtually and tell you about work my research group as part of the larger open source AI Community has done in the past few years in multimodal learning and just to make sure we are all on the same page here let's first off clarify what we mean by multimodal learning so broadly speaking multimodel learning is about training machine learning models that can use multiple

[~0:27](https://www.youtube.com/watch?v=88nJnvEfpy0&t=27s) input modalities for instance text images and audio and two very common examples of multimodal learning that are currently widely studied are understanding and generating images to be a bit more precise here what do I mean by understanding and generating images understanding images typically means you feed in the image into the model and then the model produces some description of the image for instance a simple classical task is image classification image goes in and then you produce

[~0:54](https://www.youtube.com/watch?v=88nJnvEfpy0&t=54s) the correct class label like golden bre R here and then the other way going from text to image this is image generation I'm sure many of you have seen example of this in the last few years for instance here a description of this picture a painting of a fox sitting in a field at sunrise in the style of claw Mon and then with a good model what you get as output is a very nice picture depicting

[~1:21](https://www.youtube.com/watch?v=88nJnvEfpy0&t=81s) exactly that cool okay so this is multimodal learning and if you look at sort of like research progress in multimodel learning over the past few years one key date is January 5

[1:32](https://www.youtube.com/watch?v=88nJnvEfpy0&t=92s) 2021 and this is when open AI released two very important papers the clip paper and the darly papers and these two papers really pushed the state-ofthe-art a lot in multimodal learning so specifically um clip um made image understanding a lot better A lot more Universal led to large gains on various robustness benchmarks and on the other side on image generation darly demonstrated for the first time that you can do flexible text guided image generation so these

[~1:58](https://www.youtube.com/watch?v=88nJnvEfpy0&t=118s) were really impressive um pieces of research but the catch was this was not sort of like broadly accessible both in terms of the data scale the compute scale for Dar the models were not released and for clip the models were released but not the training code and so in order to make sure that we in the open source research Community could sort of like do similarly cool research and multimodal learning um my group and others build

[~2:24](https://www.youtube.com/watch?v=88nJnvEfpy0&t=144s) a lot of tooling training code data set um in order to catch up to the state-ofthe-art there and this is what I want to talk to you about talk to you about in the next of like I guess now8 minutes is a journey through two years of Open Source AI for multimodel Learning and we'll start with the beginnings of open clip because this is what I know best this is what my research group started and the

[~2:50](https://www.youtube.com/watch?v=88nJnvEfpy0&t=170s) goal here was to enable my group and the broad research Community to train clip style models and we started out with this we see just after the clip paper came out in early 2021 a few of my friends

[3:03](https://www.youtube.com/watch?v=88nJnvEfpy0&t=183s) collaborators and I were very impressed with this so we reached out to Alec and Chong W the first authors on the clip paper because they built on our work they used our evaluation framework and achieved very nice results in this evolation framework we were like hey can you guys help us get started training um open source clip and they were actually quite helpful and told us a little bit about um how they went about training their

[~3:26](https://www.youtube.com/watch?v=88nJnvEfpy0&t=206s) own CP models so this was the starting point and then um a and collaborator Nicholas khini and I we built the first training code and the first training set so Google sorry Nicholas still is at Google I at the time was doing a gap here at the Toyota Research Institute and so like this was a good start but things really started to um accelerate when two really amazing grad students joined Gabriel and Mitchell but now they

[~3:50](https://www.youtube.com/watch?v=88nJnvEfpy0&t=230s) have graduated well B were the first collaborators that had at udub and this was was a very very nice collaboration and they to took over um developing open Club from Nicholas and me and then over the next couple months Mitchell and Gabriel done amazing work figuring out all the intricacies of clip style training and we could match like for the first time the open AI results in a training setup on hpus this was really good to

[~4:14](https://www.youtube.com/watch?v=88nJnvEfpy0&t=254s) demonstrate it's our open clip codebase could train clip models at least at this scale and then we made this public released it put it on good up and we hope that other people would s of like start helping us and we could build out from there and the nice thing is that the this exactly happen so one important team member who joined soon

[4:34](https://www.youtube.com/watch?v=88nJnvEfpy0&t=274s) thereafter is Kate Kate at the time just started his undergrad actually at UC Berkeley he's also fantastic and he helped us scale open clip from single note training to multi- server training and then Ross Whitman also joined who's also a big contributor in open source computer vision and we did the first exploratory Compu experiments now at a larger scale on the true supercomputer then we scaled this up to about 256 gpus to demonstrate that we can

[~5:01](https://www.youtube.com/watch?v=88nJnvEfpy0&t=301s) actually efficiently use uh compute at that scale and then we got together with people from Lion our first um gr to use the super computer at a larger scale about 340,000 GPU hours and we trained the first models on about 400 million images and I already mentioned Lion of like um I forgot this in the first point here um in late 2021 the lion team formed independently and then we connected because they had overall the same

[~5:29](https://www.youtube.com/watch?v=88nJnvEfpy0&t=329s) goals they started with the training set we started with the training Cod so this was the beginning of a very nice collaboration and then in a year later in June um 2022 um open clip um had more than a thousand stars on guub and became mostly Community run and one piece of of course if you want to train large scale models that I already mentioned is the lion 5B data set was another big open source collaboration as the name suggests the goal here was to build a billion scale specifically five billion image taxpayers a billion scale data set and

[6:05](https://www.youtube.com/watch?v=88nJnvEfpy0&t=365s) this was about 50 times larger than the prior state-of-the-art in open source data sets and one way to validate that lion was actually a good training set was exactly to train clip style models so here you can see a comparison if you train a b32 scale clip model on open AI this is what they did internally and on our training at lion then you get almost the same accuracy so this was a very nice proof of

[~6:30](https://www.youtube.com/watch?v=88nJnvEfpy0&t=390s) concept here that lion is indeed a training set that supports um training large scale AI models as a result the lion paper won a best paper board at nurbs 2022 and the data sets and benchmarks track and lion 5B has become the training set for a lot of important work in multim learning for instance stable diffusion okay and just quickly summarizing what happen since then an open clip when I checked yesterday by now the repository has

[~6:56](https://www.youtube.com/watch?v=88nJnvEfpy0&t=416s) 9,000 stars on guub and has become the most widely used um implementation of clip models open source clip models and by now our best checkpoints are substantially better than the checkpoints that open I released back then and yeah there are many more statistics here become widely used at companies many downloads per day and so on and for instance as I mentioned not just lion was used in stable diffusion also Clip open clip offers the language guidance

[~7:21](https://www.youtube.com/watch?v=88nJnvEfpy0&t=441s) component for stable diffusion another application of lion 5B obviously was training a stable diffusion model models um they've become very widely used as well um but in interest of time we need to move on here quickly and I want to tell you what

[7:36](https://www.youtube.com/watch?v=88nJnvEfpy0&t=456s) we did after lion 5B and because there's a catch here I told you at the b32 scale we could train very nice clip models that are as good as the on on open AI but as we scaled up our training runs we noticed that as we scale train larger clip models specifically l14 CL models um The Gap to open AI started to increase constantly on the image data set at the l14 scale we have a three

[~8:01](https://www.youtube.com/watch?v=88nJnvEfpy0&t=481s) percentage Point Gap to um the open AI models an object net and another wi use test set we have a 9 percentage Point Gap to the open a model so this was a bit of a bummer so ion was a good data set but not quite there yet compared to the open AI training set so the big question was how can we improve lion and in order to answer this question we set up basically a competition

[~8:27](https://www.youtube.com/watch?v=88nJnvEfpy0&t=507s) a benchmark focused on training data curation was again a big collaboration with many amazing contributors from open source AI various universities and so on and again in interest of time to cut a long story short here one key point that we could make in the STA comp paper is that this Benchmark we set up does indeed support developing high quality training sets so the Baseline that we produced as part of our Benchmark the data com training

[~8:53](https://www.youtube.com/watch?v=88nJnvEfpy0&t=533s) set for the first time enabled training an l14 scale clip model to to an accuracy that was higher than the one released by open AI so basically it's not just beating lion 5B it's also for the first time what was the first

[9:08](https://www.youtube.com/watch?v=88nJnvEfpy0&t=548s) training set to beat the open AI performance numbers and again this has become widely used by many large companies such as Apple you can also look at these performance gains um in terms of compute improvements so um performance gains you see at the l14 scale correspond to roughly 9x Improvement and training Compu okay we're almost out of time one last thing that I want to tell you about very quickly before we wrap up is data comp

[~9:34](https://www.youtube.com/watch?v=88nJnvEfpy0&t=574s) for language models so everything in this talk was about multimod learning after we the data comp for multimode Learning and realized there's so much still to be gained from building better training sets we were curious if the same is also true for language model training and the answer is indeed yes and we just put this up on archive a couple weeks ago data come for language models and again these are I'm very excited about because um

[~10:00](https://www.youtube.com/watch?v=88nJnvEfpy0&t=600s) as part of this competition this data Centric competition we could train the best open data language models currently available and they're the first open data models that are matching or roughly in the same ballpark as M 7B and llama 3 the 8B version and compared to llama 38 we getting almost the same performance using six times less compute okay cool but now we are almost out of time so we need to conclude as I mentioned there

[~10:27](https://www.youtube.com/watch?v=88nJnvEfpy0&t=627s) been lots of nice program ress and open source AI for multimodal learning over the past few years and one sort of like key factor in the success here I think has been to have a lot of collaborators

[10:40](https://www.youtube.com/watch?v=88nJnvEfpy0&t=640s) distributed across many different institutions work together on these larger projects like Lion 5B open club and Datacom okay and on the research side one research Direction I'm very excited about is data sets obviously large training sets play a key role in advancing Ai and they're often built in a de centralized manner in the end all the a lot of the training data we use for these state-ofthe-art AI models come from the internet and the internet is

[~11:05](https://www.youtube.com/watch?v=88nJnvEfpy0&t=665s) built in a very very decentralized way as a result I think there are many interesting research questions here since there's so much data on the internet we far from exhausting all of it how do we create good training sets from the internet and then at some point we'll probably run out of data if you use all of the internet data or you want additional complimentary data and how do we do this in a distributed and how

[~11:31](https://www.youtube.com/watch?v=88nJnvEfpy0&t=691s) can we gather additional training data for training open source AI models cool so thanks for listening and I'm happy to answer questions unfortunately don't live but feel free to send me an email bye
