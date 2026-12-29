# Chi Jin: Unleashing the Power of Multi-Agent Learning at Open AGI Summit Brussels

[Watch on YouTube](https://www.youtube.com/watch?v=w73LMT8svzc) · Open AGI Summit, Brussels 2024 · published 2024-07-29 · 7:02

- [Chi Jin](../speakers/chi-jin.md), Princeton University

Join us for an insightful presentation by Professor Chi Jin from Princeton University, recorded at the Open AGI Summit in Brussels on July 7th, 2024. In this talk, Chi Jin delves into the transformative potential of multi-agent learning and its implications for the future of AI development.

## Highlights

Lightly cleaned up from the captions.

> “It might be very difficult to write a good article, but it may not be very difficult to tell whether this article is good or bad.”
>
> Chi Jin. [Chi Jin: Unleashing the Power of Multi-Agent Learning at Open AGI Summit Brussels](../../wiki/talks/2024-07-29-chi-jin-unleashing-the-power-of-multi-agent-learning-at-open-agi-summ-w73lmt8svzc.md), [1:33](https://www.youtube.com/watch?v=w73LMT8svzc&t=93s)

> “If we always learn from human-labeled data, most likely we will just be learning from humans.”
>
> Chi Jin. [Chi Jin: Unleashing the Power of Multi-Agent Learning at Open AGI Summit Brussels](../../wiki/talks/2024-07-29-chi-jin-unleashing-the-power-of-multi-agent-learning-at-open-agi-summ-w73lmt8svzc.md), [1:33](https://www.youtube.com/watch?v=w73LMT8svzc&t=93s)

> “We'll run into the data scarcity problem, where we no longer have enough human-generated data.”
>
> Chi Jin. [Chi Jin: Unleashing the Power of Multi-Agent Learning at Open AGI Summit Brussels](../../wiki/talks/2024-07-29-chi-jin-unleashing-the-power-of-multi-agent-learning-at-open-agi-summ-w73lmt8svzc.md), [0:03](https://www.youtube.com/watch?v=w73LMT8svzc&t=3s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:03](https://www.youtube.com/watch?v=w73LMT8svzc&t=3s) hello everyone and my name is chin from Princeton University today I like to share my vision on how to unleash the power of multi- Asian learning so I want to say current generation of AI heavily relies on human generated data and for example the large language model actually have reliz on the human written text on internet as well as a lot of human labels on whether this article is good or not so as uh show in

[~0:35](https://www.youtube.com/watch?v=w73LMT8svzc&t=35s) this picture over the last few years and the the size of models increase significantly and also the N number of data those model leverage trainer also increase significantly as predicted by this appoc AI company um at this rate and the the number of data utilized by the language model or current existing model is going to EV eventually meets catch up with the estimated stock of human generated um data in a few years at that rates will

[~1:08](https://www.youtube.com/watch?v=w73LMT8svzc&t=68s) will at that time will will run into the data scarcity problem where we no longer have the enough human generated data so how we going to leverage this problem in towards generating the next uh generation of AI my personal answer is to do multi- agent learning and to let AI to self improve himself um through this multi-agent

[1:33](https://www.youtube.com/watch?v=w73LMT8svzc&t=93s) interactions and also using the machine generated data so at the first CL you may think the machine generated data seems to have a lot lower quality than human generated data so I will say there are actually some mechanism which make this possible and a lot of them is already under development in the current stage so I think the first mechanism to make this self improvement possible is uh I would say you can use machine to to

[~2:02](https://www.youtube.com/watch?v=w73LMT8svzc&t=122s) self- evaluation the underlying principle between this is uh a lot of times it might be very difficult to write a good article but it may not be very difficult to tell whether this article is good or bad so in that case we can have a two agents one you can think is more like a teacher which would give you reward or give you some criticism tell you what's going wrong and how to improve and the other

[~2:31](https://www.youtube.com/watch?v=w73LMT8svzc&t=151s) agents is a student agent which can learn from this reward I learn from this criticism such kind of mechanism has already been deployed in the past system called generative adversary networks in the image generation field which achieved huge success over the past years um currently people also actively um developing what kind of system would make it useful for large language model or beyond that I will say the second mechanism is you create this competition so that you have two agents they compete against each other so you you you

[3:05](https://www.youtube.com/watch?v=w73LMT8svzc&t=185s) probably already heard this kind of story which uh and build a superum AI for for go for Starcraft for a lot of games and also you can use this kind of competitive nature to build some adversarial training Network where sometimes you want to have a robust model so you can create another agents trying to exploit weakness of the robots model so that the model kind of learns to all the corner case and learn to be robust

[~3:34](https://www.youtube.com/watch?v=w73LMT8svzc&t=214s) from those adversary okay So eventually I think only through the multiun learning we can achieve so-called superhuman performance that is if we always learn from Human label data uh most likely we will just uh basically learning from humans and only if we kind of learn by ourself improve by by the agent itself eventually they can beat human significantly I think this has already been shown in like chass in go in like strategic games like Starcraft also

[~4:03](https://www.youtube.com/watch?v=w73LMT8svzc&t=243s) in poker but there are also a lot of things which are still below the bar of human and there are a lot of room to improve that include a lot of like mathematical reasoning and also the coding tasks okay so we talk about all those tasks um how we going to um achieve those task or what are the intermediate step to do I would say first we can start from the foundations of this multi-ion learning like we can first talk about what kind of Concepts

[4:36](https://www.youtube.com/watch?v=w73LMT8svzc&t=276s) solution Concepts we would like to find like a lot of past fundamentals based on the game theory so they always talk about equilibrium including Nash equilibrium correlated equilibrium also like you have sequential games like you have stackelberg equilibrium but I would also like to say there are a lot of uh thing happens in practice which probably require things young equilibrium like you want to ra be rationalizable in a sense you don't want don't ever want to

[~5:02](https://www.youtube.com/watch?v=w73LMT8svzc&t=302s) play any like dominant inter actions or a lot of time the games are equal or symmetric so they are fair so you would like to achieve some equal share which all those kind of goal is a little bit independent of each other and how we're going to achieve out of them or how we're going to achieve some of them and is kind of like a very important question or how we Define what is a solution concept

[~5:29](https://www.youtube.com/watch?v=w73LMT8svzc&t=329s) we want to find and the second thing I would like to say is also the game design or the mechnic design like how agents interact with each other play with each other this also play a critical role in like developing those multi system for example in the game U which like like we we mentioned earlier we do self critiques or selfplay those are different mechanism you can either have a lot of Agents cooperating with each other

[~5:56](https://www.youtube.com/watch?v=w73LMT8svzc&t=356s) you can also have agents comp competing with each other and you're going to learn different perspective from them and you can also have tons of Agents together and so they so they kind

[6:08](https://www.youtube.com/watch?v=w73LMT8svzc&t=368s) like trying to help each other and you can Define new ways new interactions so that we can try um a lot of different things so what kind of game mechanism would help agents improve the most and finally I would also to say to in order to move that would of course need a lot of benchmarks which we create a lot of data sets and so that we can evaluate those multi-agent system on and we also need

[~6:40](https://www.youtube.com/watch?v=w73LMT8svzc&t=400s) that to develop a lot of multivan algorithms which we can combine with reinforcement learning or we can combine with large language model and with the game algorithm like fictitious play cell play a lot of different things and which to Define um to develop efficient multi-ion algorithm and this concludes my to thanks
