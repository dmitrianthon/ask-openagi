# Karthik Narasimhan on Language Agents and Multi-Agent Interaction at Open AGI Summit Brussels.

[Watch on YouTube](https://www.youtube.com/watch?v=i3GOZ22z2C0) · Open AGI Summit, Brussels 2024 · published 2024-07-29 · 13:00

- [Karthik Narasimhan](../speakers/karthik-narasimhan.md), Princeton University

In this insightful talk from the Open AGI Summit in Brussels, Professor Narasimhan of Princeton University and Sierra AI delves into the future of language agents and multi-agent interactions. Explore his key points on the definition of language agents, their capabilities, and the groundbreaking work being done in his lab to advance this field.

## Highlights

Lightly cleaned up from the captions.

> “The current agents are not reliable. Even the best models degrade from like 60% of performance, which is low on its own, to something like 25 when we just run the same scenario eight times.”
>
> Karthik Narasimhan. [Karthik Narasimhan on Language Agents and Multi-Agent Interaction at Open AGI Summit Brussels.](../../wiki/talks/2024-07-29-karthik-narasimhan-on-language-agents-and-multi-agent-interaction-at-i3goz22z2c0.md), [7:36](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=456s) *Contains a claim to check.*

> “Any human is by definition a language agent.”
>
> Karthik Narasimhan. [Karthik Narasimhan on Language Agents and Multi-Agent Interaction at Open AGI Summit Brussels.](../../wiki/talks/2024-07-29-karthik-narasimhan-on-language-agents-and-multi-agent-interaction-at-i3goz22z2c0.md), [0:03](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=3s)

> “Writing the code itself is only 20% of the work.”
>
> Karthik Narasimhan. [Karthik Narasimhan on Language Agents and Multi-Agent Interaction at Open AGI Summit Brussels.](../../wiki/talks/2024-07-29-karthik-narasimhan-on-language-agents-and-multi-agent-interaction-at-i3goz22z2c0.md), [1:33](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=93s)

> “The entire world is a multi-agent playground.”
>
> Karthik Narasimhan. [Karthik Narasimhan on Language Agents and Multi-Agent Interaction at Open AGI Summit Brussels.](../../wiki/talks/2024-07-29-karthik-narasimhan-on-language-agents-and-multi-agent-interaction-at-i3goz22z2c0.md), [1:33](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=93s)

> “In the near-term future we're going to have agents talking to each other, not just to humans.”
>
> Karthik Narasimhan. [Karthik Narasimhan on Language Agents and Multi-Agent Interaction at Open AGI Summit Brussels.](../../wiki/talks/2024-07-29-karthik-narasimhan-on-language-agents-and-multi-agent-interaction-at-i3goz22z2c0.md), [6:05](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=365s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:03](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=3s) hello everyone I'm carik nurman I'm an associate professor of computer science at Princeton I also lead the research team at Sierra which is a new company that is focused on building conversational AI for the Enterprise so today I want to talk about language agents which is a topic that has been a major focus of much of my research over the past decade and what I hope to show you today is how I think this technology is

[~0:30](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=30s) is um going to be very crucial for automating uh Tomorrow's World so first what do I mean by a language agent if you look up the dictionary definition of an agent it's essentially anything that can take an active role which is essentially take actions and affect its environment now most of you may have heard of things U that are called language models right so models like GPT or llama which are probabilistic models that can input language

[~0:58](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=58s) and uh generate uh uh text in some sense now if you take these two concepts a language agent is essentially something that can both take actions uh while being able to understand and generate language now you actually don't need to go too far to to to think of examples of language agents um there are several agents language agents actually sitting in this room right so yes um any human is is by definition a language agent because we're able to take actions and we're able to communicate with each other in language now note that when I say

[1:33](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=93s) language I don't only mean um human languages like English or Hindi or German right um even even um programming languages count or even math counts as a language because it's essentially a way for us to share knowledge and communicate with each other so let me give you a more um concrete example of what I mean by an autonomous language agent right so um this is an example uh this is some recent work that um we did

[~1:59](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=119s) in our lab at Princeton um an an example of of an agent that can actually help automate uh software engineering or parts of software engineering so I'm sure that most of you have you know written code in some form and uh when you when you write this code you you normally see that you know uh writing the code itself is only 20% of the work and most most of the time and effort actually goes in maintaining

[~2:26](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=146s) the code right so fixing bugs um issues and uh you know refactoring the code and so on so what we did over here is we essentially built an agent um on top of these large language models like GPT and so on that can automatically take in some issue description right so you write you say that you know this code has some problem right in in pure English and it can take this issue description and automatically take

[~2:52](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=172s) actions um uh you know generate code patches try it out execute the code code and do all sorts of these different things in in a loop and it can take

[3:03](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=183s) these hundreds of actions uh before finally resolving the issue by by running these tests and and confirming that the issue has been solved so this is an example of a language agent that can uh you know really help automate something um that is as mundane as bug fixing right so this is something that if you think about our economy um uh you know a lot of um uh human time and effort actually go goes into um

[~3:29](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=209s) fixing bugs in in you know Enterprise code and so this is an example of language agent that can that can successfully take much of that workload and automate things now um why am I telling you all this right so um as you as you probably get um are wondering you know this is an age this is um a session that is focused on multi-agent um uh interaction right so when you think about this our entire world

[~3:56](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=236s) in some sense is a giant multi- agent playground right so humans um as humans we built societies we built um you know Nations and and and and the way that we work with each other collaborate with each other is by interacting with each other right so the the entire world is a multi-agent playground and um the uh the whole basis of trading um negotiating and and trading goods and services and so on rely on the fact

[~4:23](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=263s) that we can interact with each other um in in Rich and nuanced ways and so the reason I'm talking about language agents in this whole setup is

[4:33](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=273s) because I believe language plays a crucial role in any multi-agent interaction right and this is obvious when you think about it right um why do we need language um it is it is key for any sort of multi-agent communication and collaboration right so uh and the more abstract and and Nuance languages right so English versus you know just making sounds um we are able to talk at a more much more richer and Abstract level and this

[~4:58](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=298s) is key towards you know how we've built out the the entire society and are able to um you know specialize different roles and so on and and actually um make progress in a much much faster way so driving down a little bit deeper right if you think about why language is key for this multi-agent communication and collaboration um you can think of at least two reasons right so on the one hand uh language is how we

[~5:24](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=324s) communicate each with each other in real time right and so if you want AI agents to um to do the same right so they we need we need these agents to be able to communicate real time with other agents be uh be they you know human agents or other AI agents themselves right so um in some sense we want these agents to have this capability to to chat or you know communicate with um language in some

[~5:50](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=350s) sense because that is how as humans we specify what we want and we are also able to take in information and understand the world around us so if we want agents to live in the world we need them to communicate the same

[6:05](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=365s) way um and on top of that another reason we want these language agents to understand and really be good at language understanding is because um it can help them understand the world better by reading and listening so as human society we have actually um uh written down uh much of our knowledge much of our discoveries in the form of books manuals you know web pages on the internet and whatnot right and if you really think about

[~6:29](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=389s) it um the the the main reason that Society keeps progressing and and uh you know uh builds upon each generation's work is because we use this knowledge and build upon it we don't reinvent the wheel or reinvent things from scratch and so if you want AI agents to be doing the same right um in this giant multi-agent framework um we want them to be able to do the same right we want them to be able to

[~6:53](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=413s) read and understand things not just um do trial and error all the time and we want them to be able to listen and so on and and figure out you know how things work in the world so um that's that's sort of like how I I view uh you know the the uh the path forward for towards you know building more and more capable language agents you know at this current stage we have these agents that

[~7:18](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=438s) can operate on their own but I'm pretty sure that you know um in the near term future we're going to have agents talking to each other not just to humans and and so on um and so it's going to be very interesting to see how this whole thing plays out right so we're going to have a

[7:36](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=456s) network of both humans and agents um living together now that being said um there are a few immediate challenges for making this um a reality right this Vision that I just talked about um and I'll sort of bucket them into at least these three main categories um so so the first one is is essentially building good evaluations right so how do we actually determine these AI agents are ready for the real world in some sense right

[~8:01](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=481s) so uh throughout history of AI so far right we mostly focus on static benchmarks and data sets that's not going to cut it when we think about these agents that are actually interacting in the real world in a dynamic setting um once we build those evaluations um we'll we'll have a better sense of what we need to do to to make them successful um and then we should be able to develop and use more principal Frameworks

[~8:27](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=507s) for you just development right so not just doing prompting and things like that but actually think about cognitive architectures and the like to be able to um provide robust uh guarantees on the agents and then finally you know um as these agents actually get deployed in the real world we need to make sure they're trustworthy and safed right um and and this is extra critical because you know all the AI systems machine learning systems that we

[~8:52](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=532s) had so far are are nothing compared to these agents that are much more powerful Dynamic can take actions um Can can actually affect the world in ways that you know we may not be able to even Envision right so this is critical to

[9:07](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=547s) ensure um so I'll give you one example of the of the first challenge that I just talked about right so uh this is some recent work that we did at Sierra um it's called tow bench T you know to the Greek symbol but it's also short for Tool agent user um and so what we did here is essentially create a benchmark that where an a language agent has to take on the role of a customer service

[~9:29](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=569s) representative and uh is both interacting with a human right who's dynamically providing requests as well as an environment which is a set of API tools and the like so this is a challenging task because the agent has to you know deal with partial information provided by the user interact with the tools figure out what it needs and so on right um and it's also very very realistic because this is a very very real world um use

[~9:52](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=592s) case that we're seeing in the Enterprise case right so uh exactly what we'd want um when when we think about intera in with an autonomous agent right so if you just want to change your flight reservation um anytime 247 you want to be able to do that and to be able to do that in a form that's natural to you right which is just plain English or whatever language you prefer so we build this Benchmark and

[~10:15](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=615s) uh one of the key things that we found right um is that the current agents are not reliable right so this is going to be something that that's going to be critical uh for us to solve so in this graph over here ignore the doted lines just look at the solid lines over over here uh and what you're seeing essentially is performance that steeply degrades when we just run the same scenario uh two times or four times or

[10:39](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=639s) even eight times right so and the degradation is quite steep right so you can see even the best models um here degrade from like 60% of performance which is low on its own uh to something like 25 or something so the key takeaway here is you know um I I I do believe that you know we're we're building agents that are moving toward versus multi-agent future um but we need to solve critical issues like reliability and

[~11:04](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=664s) dependability before we can deploy them in the real world so overall um you know I'll sort of leave you um with a more optimistic um sort of uh summary right so I think it's a really exciting time now uh because you know the developments in large language models and and decision making and so on have uh led us to uh get a glimpse of what these langu capable agents can be and uh how how um they

[~11:30](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=690s) can they can dynamically interact with with humans in the loop and so on something that has been a dream of you know artificial intelligence for decades now and so uh I'm cautiously optimistic right so I think we have some concrete challenges to solve to make them more reliable um have the capability to control them um ensure they're trustworthy and so on but at the same time I think if we solve the the uh the Crux of

[~11:56](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=716s) the issue which is essentially you know having them understand different kinds of language be able to communicate with humans in real time and uh and be able to use language as a as a tool for reasoning or more complex um uh

[12:10](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=730s) computation uh things like that um I think I think the future is really bright you know uh and uh we can have a truly um uh collaborative multi-agent environment in the world you know where we where I can imagine that um a both AI agents and humans work in Tandem and and raise the bar in terms of you know both in terms of economic productivity and so on but also being able to accelerate new discoveries in

[~12:38](https://www.youtube.com/watch?v=i3GOZ22z2C0&t=758s) science in you know outer space and so on um and and then really uh Propel you know humankind forward so uh hopefully that gives you sense of what uh uh I think uh is going to happen in the near near future and and and I hope we we see these advances very soon I'll stop here thank you
