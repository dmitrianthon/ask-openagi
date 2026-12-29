# Open, Distributed and Decentralized AI \| Colin Ruffel and Atlas Wang

[Watch on YouTube](https://www.youtube.com/watch?v=G7zO-YeYlTk) · Open AGI Summit, Brussels 2024 · published 2024-10-01 · 25:32

- [Colin Ruffel](../speakers/colin-ruffel.md)
- [Atlas Wang](../speakers/atlas-wang.md), UT Austin

Watch this insightful panel discussion titled 'Open, Distributed, and Decentralized AI' from the Open AGI Summit in Brussels 2024, featuring Colin Ruffel and Atlas Wang.

## Highlights

Lightly cleaned up from the captions.

> “Specialist models are often cheaper, they're more computationally efficient, and they're sometimes better. Many people know it, but people don't talk about it very much because it's very unsexy.”
>
> Conversation: Colin Ruffel, Atlas Wang. Speaker not identified. [Open, Distributed and Decentralized AI \| Colin Ruffel and Atlas Wang](../../wiki/talks/2024-10-01-open-distributed-and-decentralized-ai-colin-ruffel-and-atlas-wang-g7zo-yeyltk.md), [1:53](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=113s)

> “You pay the money for GPU memory and communication, not necessarily for compute power.”
>
> Conversation: Colin Ruffel, Atlas Wang. Speaker not identified. [Open, Distributed and Decentralized AI \| Colin Ruffel and Atlas Wang](../../wiki/talks/2024-10-01-open-distributed-and-decentralized-ai-colin-ruffel-and-atlas-wang-g7zo-yeyltk.md), [14:17](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=857s) *Contains a claim to check.*

> “We can store an update that specializes a model with tens of billions of parameters to some particular task with only tens of kilobytes of storage.”
>
> Conversation: Colin Ruffel, Atlas Wang. Speaker not identified. [Open, Distributed and Decentralized AI \| Colin Ruffel and Atlas Wang](../../wiki/talks/2024-10-01-open-distributed-and-decentralized-ai-colin-ruffel-and-atlas-wang-g7zo-yeyltk.md), [4:55](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=295s)

> “Talk to any LLM researcher, they'll tell you scaling is all you need.”
>
> Conversation: Colin Ruffel, Atlas Wang. Speaker not identified. [Open, Distributed and Decentralized AI \| Colin Ruffel and Atlas Wang](../../wiki/talks/2024-10-01-open-distributed-and-decentralized-ai-colin-ruffel-and-atlas-wang-g7zo-yeyltk.md), [15:47](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=947s)

> “One day, everybody should be able to train their own language models with their own GPUs.”
>
> Conversation: Colin Ruffel, Atlas Wang. Speaker not identified. [Open, Distributed and Decentralized AI \| Colin Ruffel and Atlas Wang](../../wiki/talks/2024-10-01-open-distributed-and-decentralized-ai-colin-ruffel-and-atlas-wang-g7zo-yeyltk.md), [24:56](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1496s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:10](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=10s) hello all welcome uh thanks for being part of our uh open AGI session uh the part of AGI is Agi itself and what we wanted to do as as part of a broader Workshop here is to invite top AI researchers thinkers scientists and to talk about their vision for a both the decentralization part and the AGI part that's what this event is and in the first panel uh here it's not so much a panel as inviting

[~0:44](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=44s) a few uh speakers from the from Pure AI world to to talk about their vision for what decentralization and AI look like and uh in the very first one we have uh two um scientists AI scientists talking about their Vision one is uh Colin Rafel Colin Rafel is a professor of computer science at University of Toronto and the second talk will be by Atlas Wong he's a professor of computer science at and electrical and computer engineering

[~1:19](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=79s) at University of Texas at Austin uh they both also have their uh industry and startup hats uh one at FX markets Atlas and um uh hugging face with Colin and um given we're very happy to have their vision and we'll the way we did is that we requested them to give Rec specifically for the for our event and audience what their vision is for decentralization and Ai and they're quite experts at it

[1:53](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=113s) themselves hi my name is Colin raffle thanks for having me I'm going to be talking a bit about some of the work that we do on my group and this is work that aims to make it possible for a distributed community of individuals to work together to build powerful AI systems so let's get started so as many of you know a dominant Paradigm of for building AI systems today are is to use large language models and

[~2:17](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=137s) the what we expect L language models to do is to be able to perform basically any text based task so we call them we want them to be general purpose in other words if I ask a large language model to do something like summarize the following article then we hope and try to get large language models to be able to Output the summary of the article and importantly what we expect is that we only need one

[~2:42](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=162s) model to do pretty much everything we don't need a specialized model for summarization and another for paraphrase detection we really want one single model one single set of parameters that can do basically everything and what I'm going to talk a bit about in this talk today is an approach for building similarly general purpose AI systems but that takes a different path that I think has various benefits that I'll that I'll discuss and specifically the the approach

[~3:06](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=186s) that I'm going to describe I'm calling an ecosystem an ecosystem of specialist models so what do I mean by that I mean that rather than having a single model that we expect to be able to do everything we have a huge collection of models Each of which is specialized in some way maybe it's

[3:24](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=204s) particularly good at processing text in some particular domain or it's a specialized some tasks so it's very good at summarization and not very good at other things and the hope is that if we have a big enough collection of these models we get a pretty decent coverage of the kinds of things that people want to do with the AI system but importantly I also think there will be ways to make it so that such a system

[~3:47](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=227s) can actually generalize to new tasks and that's something that I'll be talking about today so even if we don't have a specialized model for some particular task or domain or setting we can figure out a way to combine the models in our ecosystem in order to have our composite system be able to generalize to new task to be general purpose in the way that we expect large language models to be so let me talk a bit

[~4:11](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=251s) about this approach uh and I'm going to talk about the approach by answering the following question how and why should we build ecosystems of specialist models instead of Monolithic models and I'll answer this question in various ways and the first thing that I'll point out which I think many people know but people don't talk about very much because it's very unsexy is that that specialist models are often cheaper they're more computationally efficient and they're sometimes better

[~4:35](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=275s) and there are I think lots of examples of this holding true scattered about but one piece of evidence for this that is honestly pretty out of date now but I still like to highlight it because it's work for my group that I'm proud of uh was a paper that we wrote showing that if you took a very small data set and

[4:55](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=295s) you fine-tuned a language model to on that data set if you actually performed TR with that data then the specialist model that was trained on that data set would outperform doing F shot in context learning with a large language model and if you're not familiar fot and context learning is where you take the small data set and you basically just concatenate all the examples and the data set in feed it as input to the language model

[~5:16](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=316s) and this is or it it was and still to some extent continues to be a common way to get language models to uh to get large language models to perform a task maybe with a bit higher accuracy um but in our case we showed that not only does it work better to do fine-tuning but also you can fine tune a much smaller model and when you use the model you don't need to feed in the examples

[~5:37](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=337s) in context so the whole thing ends up being quite a lot more efficient about a thousand times more efficient in this case so another thing I'll point out when you're thinking about what an ecosystem might look like is is that there are lots of ways that we could build such an ecosystem one is yeah to just collect a huge diversity of models different model architecture sizes Etc but one promising way to build a an ecosystem would

[~5:58](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=358s) be if each specialist model was actually a cheaply communicable update to some shared based model and uh there are reasons that this would be advantageous it's not a requirement it just maybe would make things work especially well um and and so let me describe what I mean by a cheaply communicable update and and for those of you who are familiar I'm going to be talking a little bit about parameter efficient fine-tuning and what this is is

[~6:19](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=379s) it's a way of updating a base model without updating all of the models parameters because one of the reasons people are afraid of of doing training

[6:27](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=387s) now is that they don't want to have to store an enely new copy of the model's parameters every time they they perform any kind of training but in fact the results that I just presented a moment ago comparing fuse shot fine tuning to F shot and Contex starting those were results using a parameter efficient fine tuning method that we developed called I3 and I3 is notable because it only updates about 0.01% of the model's parameters but

[~6:50](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=410s) in in the experiments that that we ran we actually showed that it outperformed updating all of the models parameters so you can update a very very small number of parameters and still get very good performance and in subsequent work we showed that you could actually further compress these updates and uh specifically the way we compress them is by looking for the largest changes and uh zeroing out the rest and then quantizing those changes and only storing

[~7:14](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=434s) their sign so basically we have a consistent mag magnitude across all the changes and store the sign and this saves uh space because now we kind of have a sparse update and we only only have to store the magnitude and the sign which is a the sign of each update which is a binary value and so we can get further Savings in size and ultimately for a a model with tens of billions of parameters we can

[~7:38](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=458s) store an update a parameter fishing update that specializes the model to some particular task with only on the order of tens of kilobytes of storage so if you want to have an ecosystem of models and have you know 10,000 of them well that's totally tractable if each of those specialist models is only tens of kilobytes and you could imagine having all of those models

[7:58](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=478s) all at once on a single GPU for example or at the very least on a single server so just just one way to do this not the only way but it solves maybe some of the system style of challenges and objections you might have okay so now to describe a component of an ecosystem that I think would be especially important is the ability to choose the appropriate specialized model for a given query automatically so why is

[~8:20](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=500s) this important it's because when I use a large language model I don't select which task I want it to perform I just describe the task in natural language and why is that important well if I had to select the task that would presuppose that I could only select one of a small set of tasks if I want to be able to generalize to new tasks to to to perform to basically to be general purpose I need

[~8:42](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=522s) to be able to describe basically anything that I want the model to do so at the very least we need to be able to choose the appropriate specialist model uh for a query automatically and one of the ways that uh that we've attacked this problem is to show that if you are training these parameter efficient updates to a base model if you modify the training procedure just a little bit we showed that you can there's a

[~9:05](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=545s) there's a way to get what we call routing vectors and build effectively a mixture of expert style model for free so this is a model where you have a pool of these adapters you have a router that takes activations at some particular layer and chooses which of the adapters to use and the nice thing about this again is that you don't end up having to specify explicitly which adapter you want to use you can just describe the task that you

[9:29](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=569s) want the model to perform and then based on the activations you know the the inner processing of the model it chooses the appropriate specialized model for you and importantly it enables a generalization to new tasks so even things that you don't have a specialist model in your pool for we we show that it can generalize quite well uh to new unseen tasks and capabilities okay so now I'm going to kind of tackle what I think is

[~9:52](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=592s) the biggest leap in this direction which is again this question of generalization if we have a pool of specialist models but we want uh the the aggregate system to perform something that we don't have a perform a task that we don't have a specialist model for how can we do that how can we generalize to new settings and uh and to me one of the most promising ways to do that is via model merging and some

[~10:15](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=615s) of you may have uh come across model merging model merging it just provides a way of combining models uh in hopes of combining their skills combining their capabilities um and and so to give you kind of a view of what that might look like you know usually when we update models or when we want to get a model to attain new capabilities we perform additional training right so we we find a data set that corresponds to

[~10:39](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=639s) the task that we want the model to perform and then we train on that data set and that's kind of what's being shown on the top now what merging allows you to do is to take models that were that have complimentary capabilities and rapidly and very cheaply without training combine them to get an aggregate model that inherits the capabilities of the constituent models okay so so what does merging look like

[11:01](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=661s) well in in the paper listed at the bottom here we showed that you can view merging as the optimization shown the optimization problem shown at the top of the screen here and if you make a common approximation uh in in this optimization problem there's a closed form solution and I I'll describe a very simple case of this close form solution it's just averaging the parameters of the models together so if we have two models that share

[~11:24](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=684s) an architecture and we just average their parameters together then we can perform something that looks like merging that basically does what we want it to and uh if you make some more sophisticated approximations things can work a bit better but the basic idea is there um we've also done a bit of work on more sophisticated merging schemes where we try to determine when the two models or or however many models being merged H kind of have

[~11:48](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=708s) parameters that conflict in some way so if we average them they would just get zeroed out and so we prune some of those parameter values and have the non- pruned values kind of vote on what the sign of the merged value should be um and this produces a method called ties merging which we showed works even better than doing Simple parameter averaging so the last point that I'll make is that if we want to build ecosystems

[~12:12](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=732s) in this way and we want to make it easy for lots of people to contribute then uh we need to build systems and so I'll talk about two systems that we've built that make collaborative development of ecosystems like this easier the first is called git Theta and git Theta is a git extension is is one of you know the most popular version control pieces of Version

[12:33](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=753s) Control software especially for uh keeping track of changes to code bases and what git Theta does is it extends git so that it can keep track of updates to a model checkpoint so as I perform parameter efficient fine tuning or as I perform merges git Theta keeps track of all of that in a standard Git Version tree and get Theta makes use of a g lfs backend so it's supported on any system including for example GitHub

[~12:58](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=778s) or the hugg and face model Hub that has a git lfs back end we also built a system called pedals and uh the goal of pedals is to enable inference and to some extent parameter efficient fine-tuning of large models on volunteer Computing so in other words if you have a a volunteer who says I'm willing to run inference on these layers of this model and and then you get enough volunteers to cover every layer of some

[~13:24](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=804s) particular model pedals figures out how to route requests through them over the com the consumer internet and and do inference uh efficiently and notably it does inference without requiring anything of the end user of the person who actually wants to perform the inference because it handles the the routing of requests and also uh the compute itself is is given by volunteers and because of the way it's architected it also can enable parameter efficient fine-tuning reasonably efficiently

[~13:49](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=829s) so that's all I'll say about this work that we've been doing um if you find it interesting feel free to contact me and also if you have any feedback on my talk you're welcome to give me feedback on the link in the

[14:04](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=844s) screen thanks a lot

[14:17](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=857s) bye hi everyone thanks for having me and I'm delighted by this opportunity to share our recent research about democratizing L training by low exploiting low rank grad I hope that could be of interest to this audience who are interested in decentralizing AI let's started by something everybody knows now large language model are so powerful they help us do conversations generate plb content do a form AI agent do complicated reasoning and even sophisticated planning tasks but same

[~14:50](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=890s) well-known are their capability everybody also knows training or even fine-tuning the best large langage model mod is extraordinary expensive and Beyond most if not almost everybody's resource availability that comes with multiple B needs training the best large language models need the highest end gpus that cost money and even the best gpus will take days or months to train and not to mention about the data and the human resource you need to pay for that efforts so

[~15:23](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=923s) people sometimes say in very soon training language model will not only be beyond the individual reach but even beyond the reach of even small countries budget our vision is to democratize the training of LMS we ask the question for beside Beyond using the highest end gpus is it possible to democratize L training with those

[15:47](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=947s) cheaper ones those consumer grade gpus not those expensive ones in the data center but those available in your computer or even someday in your mobile phone so we took a look about took a look at comparing between those good GP those top end gpus such as h100 a100 those most popular in data centers and consumer gr gpus for example 40 4090 is a good GPU for gaming purpose and you can often find it in good desktops

[~16:18](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=978s) so comparing their specifics we find that they are actually not too far away in terms of a computer ability for example you can look at the fp16 computer performance between a100 and and 4090 they're not too far away from each other but the biggest difference lies in their memory and communication which is necessary because nowadays a training involves massive data set and huge storage for model parameters gradients and other training artifacts so when you see such

[~16:49](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1009s) a big price difference between the highend gpus of h/ a100 versus a consumer grade gpus those 10 20 or even 100 times of differences there those are where you pay your money you pay the money for GPU memory and a communication not necessarily for computer power so looking at this limit we realize that that that contradict so this this seem to contradict with the current Trend if you you talk to any

[17:19](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1039s) Elma researcher man will well tell you scaling is all you need that is keep increasing motor size we solve most of our research problems naturally this is a topic on the debate but there is no Denay that it has become the common pra become the common practice of most industry companies leading LM research nowadays so is there any chance that can save us from keep scaling the model while keeping the GPU memory war is there any

[~17:49](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1069s) chance we could use those consumer grade gpus while scaling keeps to dominate and our answer is there is a chance to mitigate between the two you could keep enjoy your big model as long as you keep your gradient small because it's the model and the gradient constitute the major training memory cost so if you can reduce gradient you can save more size for model scaling is that possible technically it turns out yes by discovering one fact

[~18:19](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1099s) that is the inherent low rank phenomenon in LM gradients when we talk about low rank let's start from some arguably most familiar method regarding low ranking L called a low rank adaptation or Laura it is a parameter efficient fine tuning method given a pre Trend large language model such as llama 7B it will fine tune the language model to fit a downstream domain by assuming the fine tune weight equal the summation of the original pre-rain weight and the weight Delta and

[18:51](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1131s) this weight Delta could be represented by a low rank factorized format and this low rank factorization will save much space compared to the original dimension of the weight and that's where Laura could saell you lots of memory Laura could have or become the defao method in fine tuning but with a certain Cavit number one Laura could only fine-tune the model it cannot pretrain a model from scratch and number two Laura is a kind of adhoc solution

[~19:24](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1164s) uh by assuming the weight Delta to be low R it also changes the original optimization objective so that motivate us to go for Beyond Laura and develop the new method called grad in low rank projection or Gallo Gallo is capable to save memory for both pre-training from scratch and fine-tuning for the first time it is able to reduce the pre-training memory cost of a llama 7B model under six under 24 gabit that is below the memory

[~19:57](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1197s) of RTX 4090 a good custom consumer grade GPU which is encouraging for the first time and by third party evaluation in fine-tuning cases we also aut perer other existing existing solvers such as 8bit quanti admw by using not less than half of its memory and a higher tokens throughput and comparable or battery do so let's look at what Galla

[20:23](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1223s) does it's a very simple algorithm in fact we have three stats first compute the gradient in the original space and then project that into a low rank space using the SVD of the past gradient or in fact other project low rank projectors are possible so we already choose the rank to be very slow so the projected gradient is much smaller in size compared to the original we do the we do the update in this projected space

[~20:55](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1255s) and after that the update is projected back into the the weight space and update the weight so in this way we are saving the G so we are saving the optimization State and the projection weight the optimization state from original full Rank 2 MN into 2nr remember here R is our rank so compared to the original M it could be thousands of times smaller that's where the that where the memory saving cost with this simple three

[~21:27](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1287s) step Res recipe project gradient updating projector space and projected back Gallo is compatible with all the mainstream deep learning optimizers such as Adam adamw because they could just be pluged in to be used in this projected space Also Beyond a adhoc method Gallow is a approval method and in our paper we show that the gradient will be probably low rank for large Transformers the

[21:54](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1314s) weight trajectory is guaranteed to move in a few uh a few low rank set spaces along the training so it become principled in pre-training Gall can pre-rain a Lama 7B model with a token batch size of 256 on a single device without active checkpointing and memory overloading so that enables training Lama 7B on RTX 4090 for the first time also we s of here are also we weite another third party report on fine tuning result so

[~22:27](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1347s) people fine tuned the Lama 7B model on the same consumer GPU 4090 with with a 70 GB weam and they found the loss curve Dynamics to be almost identical with the 4 train showing case that Gallo is able to recover the four training Dynamics and that's also manifested in the Clos performance between Gallow F fine tuning result versus the for tuning result and remember the full tuning result is Thousands times more expensive in memory compared to

[~23:00](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1380s) gallo and then compared to another method the common method Laura Gallo prefer your consistently perform on or better and because it's attractive for trade- off between memory and performance Gallo has been Gallo has been popular has been popular in the open source community and implemented by Leading open source libraries including huging phase pouch and llama

[23:25](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1405s) Factory even further our recent method has integrated Gallo with quantization that is motivated by the observation that popular laptop gpus such as RTX 4060 are equipped with up to 16 GB of memory so we set the 16 gigb memory as our next goal after 24 gbit and we reach our goal by carefully study how to quantize each part of gall algorithm we found that some part of G algorithm such as a projection step can be deeply

[~23:55](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1435s) quantized without affecting the performance elements and uh by that by that by reducing the memory cost further from 24 to 16 GB we can fit our the the the pre-training of llama 7B into 60 40 60 TI and that will reduce the price further by more than three times based on the price of as of August 2023 in GPU hardware and the Galla has a q uh this new algorithm we call Q Gallo has further pushed

[~24:26](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1466s) the bound boundary of memory performance tradeoff at the pre-training stage our new algorithm facilitated training uh 7B model from scratch on a single 60 uh 4060 TI with only 16 GB memory at fine tuni it reduce memory consumption also by 50% compared to Laura and Gallow while consistently Auto performing Q Laura another quanti the fine tuning Solution by a large margin at the same memory cost with that I hope to show you with

[24:56](https://www.youtube.com/watch?v=G7zO-YeYlTk&t=1496s) our vision that in one day every everybody should be able to tr their own langu Lang language models with their own gpus however mly and wherever they are and I would like to attribute the the S to my collaborators and thank you for your attention bye
