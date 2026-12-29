# Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto

[Watch on YouTube](https://www.youtube.com/watch?v=3ih86ZfsTr0) · Open AGI channel · published 2025-12-11 · 44:24

Crypto data moves quickly, but general-purpose AI models can return stale, incomplete, or unsupported answers. Can an open-source AI agent make crypto research easier to verify?

## Highlights

Lightly cleaned up from the captions.

> “Imagine it's like an intern. If you give too much information to this person and then expect him or her to give a great answer, that's not possible.”
>
> Speaker not identified. [Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto](../../wiki/talks/2025-12-11-can-an-ai-agent-research-crypto-without-hallucinating-sera-crypto-3ih86zfstr0.md), [24:22](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1462s)

> “If you want to create an AI agent for algorithmic trading, you would be much better off building a traditional machine learning model.”
>
> Speaker not identified. [Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto](../../wiki/talks/2025-12-11-can-an-ai-agent-research-crypto-without-hallucinating-sera-crypto-3ih86zfstr0.md), [13:38](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=818s)

> “Some people, depending on how degenerate they are, might actually take only one or two signals, and that should be enough for them.”
>
> Speaker not identified. [Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto](../../wiki/talks/2025-12-11-can-an-ai-agent-research-crypto-without-hallucinating-sera-crypto-3ih86zfstr0.md), [13:38](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=818s)

> “Building general agents is hard. Building general agents on open source models is even harder.”
>
> Speaker not identified. [Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto](../../wiki/talks/2025-12-11-can-an-ai-agent-research-crypto-without-hallucinating-sera-crypto-3ih86zfstr0.md), [39:55](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2395s)

> “If you are calling 200 different APIs all at once without really thinking about what APIs to call, you're doing something wrong and you're wasting money.”
>
> Speaker not identified. [Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto](../../wiki/talks/2025-12-11-can-an-ai-agent-research-crypto-without-hallucinating-sera-crypto-3ih86zfstr0.md), [10:07](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=607s)

> “If you rely too much on the AI for all the steps of figuring out a great answer, it will start resulting in inconsistencies and eventually hallucination.”
>
> Speaker not identified. [Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto](../../wiki/talks/2025-12-11-can-an-ai-agent-research-crypto-without-hallucinating-sera-crypto-3ih86zfstr0.md), [27:12](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1632s)

> “It will be a process. It will not be a one-shot for you to get there.”
>
> Speaker not identified. [Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto](../../wiki/talks/2025-12-11-can-an-ai-agent-research-crypto-without-hallucinating-sera-crypto-3ih86zfstr0.md), [42:02](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2522s)

> “A search tool returns information from multiple projects and tries to combine them into one hot mess.”
>
> Speaker not identified. [Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto](../../wiki/talks/2025-12-11-can-an-ai-agent-research-crypto-without-hallucinating-sera-crypto-3ih86zfstr0.md), [40:53](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2453s)

> “Showing intermediate reasoning steps was not the standard in the industry just last year. With DeepSeek showcasing this thinking in the middle, a lot of people have adopted it.”
>
> Speaker not identified. [Can an AI Agent Research Crypto Without Hallucinating? \| SERA-Crypto](../../wiki/talks/2025-12-11-can-an-ai-agent-research-crypto-without-hallucinating-sera-crypto-3ih86zfstr0.md), [7:30](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=450s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=3ih86ZfsTr0) Hi everybody. I hope everybody is doing well. Good morning, good afternoon, good evening, good night wherever you may be and whenever you may be watching. This is the clean and camera ready version of the same talk that Sedant and I have done for the Devcon 2025 conference. In this talk, we will go through how we have been building agents here at Sentient Labs in production, specifically in the sentient chat environment.

[~0:25](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=25s) We will take a look at one specific agent uh the crypto agent and we will go through all the different development iterations and generally the learnings from building it uh in this talk titled building conversational agents for crypto in DeFi. So let's look at the agenda. We will start the talk with a brief overview of why we built a crypto agent in the first place.

[~0:49](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=49s) But then they were an AI research lab that specializes in in reasoning and and AI reliability and security. So why did we go into crypto? Then we will go through and actually describe the development process of this complex crypto agent. We will first define the scope, then define the success and then actually talk about how we built it in iterations.

[1:11](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=71s) Finally, we will conclude with evaluations where we stand right now and conclusions, things that you should take away and uh the learnings from it all that hopefully will be useful uh to you uh whether you are a developer, whether you're a business leader or an AI researcher. So, let's begin with the simple question, why crypto?

[~1:31](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=91s) So, as I said before, Cention Labs specializes in uh designing and implementing AI systems that are open- source um and those that reason deeply and act reliably. And to satisfy these requirements uh we're building sentient chat which will be the uh almost like a playground or a demo space for all of the different things built by uh our community in open source AI and uh a demo for anything that gets published on grid which is our ecosystem of open source projects that are partnering together to bring open source AI to the frontier and make it competitive with closed source alternatives.

[2:10](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=130s) So we wanted to um a uh first put down a simple thesis which is there's a lot of great research out there and uh you know believe it or not advancements are being made without being those same investments being put into production immediately. But we believe that a lot of inspiration can also come from building in production.

[~2:28](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=148s) So we said the best way to design systems that are actually useful and reliable and those that can uh you know showcase a lot of challenges to building uh actually good reliable agents and can stress test different architectures is in a production environment like Centine Shad. And we needed to pick the kind of agent to build that would have a decently high complexity ceiling where we would say yes this would not take us just a few

[~2:53](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=173s) weeks but rather it would take us months and maybe even years to perfect and bring it to a level where it is extremely competitive and much better than any other alternatives. And given that while we're a research lab, we have a big crypto following and user base, we said uh the crypto agent will be a great solution for this and therefore became the foundation for discovering all of these interesting and innovative AI engineering research approaches uh that you will hear more about in the rest of the uh presentation today.

[3:23](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=203s) Before we begin uh talking about the success criteria and uh the general scope, uh let's look at the numbers. So, the crypto agent has been live for a while. It has been live since the spring of uh 2025 this year. And we have seen more than 290,000 users uh join sentient chat with more than a million on the wait list. It's still in closed beta.

[~3:46](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=226s) uh with the crypto agent answering more than 22 million queries and averaging about 50,000 monthly active users and we have a very active discord community x community that is constantly talking to us giving us feedback and it is actually thanks to that community that we have been able to iterate through the different uh versions of the crypto agent and uh have made a lot of amazing learnings uh on our end to inspire some interesting research.

[4:14](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=254s) So let's start from defining scope. Uh this addresses uh the developers and the business leaders out there. Uh you want to make sure what you're building. Uh there are three categories of scope that I will cover in this in this presentation. Uh which is the general UX requirements for a conversational agent. What do people actually expect out of an agent that is similar to perplexity or chbt or claude?

[~4:37](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=277s) What are the extra requirements that you know sentient imposes on itself due to due to its condition? And given that we're building a cryptospecific agent, what is the actual uh scope of the crypto uh data that we need to gather? What is the scope of the kind of crypto answers that the crypto agent should answer? Those are the three things we'll go through. So, let's begin with the general UX requirements.

[~5:01](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=301s) Let's look at what people are now used to uh when they're interacting with a conversational chatbot. First, it's multi-turn coherency. I think it is uh you know needless to say uh that if somebody goes to a chatbot and asks a question of type what's the age of uh Sepwall and uh the answer is Sep is 38 years old as of the latest blah blah blah uh and then if the user follows up with and Himacha Thiagi

[~5:27](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=327s) the AI probably should not say uh something stupid like I'm sorry but could you clarify what exactly you would like to know about him there should be There should be a design element in the AI system implementation that allows the system to see past interactions and maybe even have memory about the user in

[5:46](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=346s) order to make informed decisions on how to interpret the intent of the latest question being asked. So uh you will see in our architecture diagrams uh for the crypto agent this service called the rephraser which will take the history of the conversation of the user and use it as context to interpret the intent of the latest query. The second general requirement for any conversational AI agent is acceptable latency.

[~6:09](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=369s) Now I don't want to say that latency should be extremely fast. In fact, unless you have, you know, tens of millions of dollars running around and a lot of engineer hours, I don't think you'll really be able to build something that answers any complex question in just two or three or four or 5 seconds. It will time take time for the AI system to think about what is being asked.

[6:34](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=394s) The most important part is just setting the expectation for the user uh for how long the system will think before answering. So if I ask a question to Roma uh our recursive framework or a GPT uh 5 pro I know that my answer will probably come in 5 minutes 10 minutes maybe in 20 minutes but if I ask to a default agent it will probably take no longer than 1 minute for sure if it's a reasoning

[~6:59](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=419s) thinking agent and that should be my expectation. So whenever you're building a conversational agent on the UI and the way you're presenting it, make sure that there is very clear expectation for what the agent is going to do when you ask it a question depending on the mode of the user selection. Third, as the agent is thinking, make sure the user is engaged. Unless the answer comes in five or 6 seconds, the user should probably know what's going on behind the scenes. One, to yes, keep them engaged and two, also build trust.

[7:30](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=450s) So when you go to a sentient chat or a chbt or perplexity or claw or any other uh modern chatbot with its own unique skills, you will see the intermediate reasoning steps. This actually was not the standard in the industry just last year. But with the coming of Deep Seek and showcasing this thinking in the middle, a lot of people have adopted the strategy of showcasing the intermediate steps and it is much better from a user's

[~7:55](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=475s) perspective uh because of all the complaints about you know I cannot verify data and so on and so forth. Um speaking of data that's what points for five and five are about first the AI agent you're building should have sufficient world knowledge to actually answer the questions. So this is where you actually think about uh scoping the kind of tools that you need to use in order to make the agent usable for the use case that

[~8:20](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=500s) you're set out to build for. Uh so if you ask a question like who is the current president of the United States and that's within the scope of your agent to answer it probably shouldn't tell you that the current president of the United States is Joe Biden because that's that's uh the president at the point of data trading cutoff.

[~8:39](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=519s) uh it should probably go and and and be able to uh make a a search tool call and and provide you with the latest answer. So make sure that all of the tools and information required for your agent to function properly are scoped so that you can then adopt prompts and architecture and everything to that end. And finally uh more technically uh grounding and

[9:01](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=541s) factuality as I mentioned people should be able to verify what they're reading. So if you look on perplexity uh latest on sentient chat ChatGPT anything any other chatbot provider you will see citations you will see direct links such that any user is able to go and verify uh where the data came from.

[~9:19](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=559s) Now if you're building something that deals with crypto data financial data or generally anything that uh is critical to find in real time and will not depend purely on search. You will also have to figure out how to do citations for APIs. So I would want to see sites from search, yes, but I as a user would also want to see Coin Gecko when I see a number.

[~9:44](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=584s) When I see a number, I want to see Arkham so that I know where this number came from and it's not hallucinated by the AI. Later on, we will briefly cover the fact that you also need to make sure that uh the end result is double checked. So the first implementation of these citations, I'm sure is not going to be perfect for you.

[10:07](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=607s) So it will take a few iterations. Make sure you have some kind of factuality evaluation in place at the end of this feedback loop uh of you building the agent such that you can improve and and make sure that the citations and factuality is consistent. Okay, so that's all for general um general conversational agent requirements. Let's talk about the extra requirements from our side.

[~10:30](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=630s) Sentient Labs believes in making open source AI win and so everything we do should be built with open source models and sentient chat and the scripted agent is no exception. Everything that goes on there should be built with open source. There were as some challenges uh for sure with building with open source models especially uh at the beginning of this year when models like Llama 3.370B were definitely uh behind the state-of-the-art uh models like GPT40 but

[~10:57](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=657s) nowadays uh with players like Kimmy and uh GPTOSS you know open a releasing their own open source models uh models by Deepseek and Quen we've seen amazing performance from these models even the smaller ones and that's actually what's powering sentient chat and the crypto agent right now. I know we've been able to uh get good success with that and finally while uh you know we technically don't need to worry about it but we still do and

[~11:25](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=685s) you should too you should worry about cost if you are calling 200 uh different APIs all at once and then processing the results you know without really thinking about what APIs to call

[11:37](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=697s) uh I think that's uh you know you're doing something wrong and and you're wasting money. So just as a side note, definitely be costconcious about uh how you're building and what you're building. Now I isolated the crypto requirements here at the very bottom because there's a lot of things to talk about um and a lot of things to show.

[~11:55](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=715s) I will talk about it briefly because I'm assuming that most of the people watching this video are somewhat cryptonative or at least crypto curious. So they will be familiar with the things that I'm talking about. or if you're not cryptonative at least you would have familiarity with something similar from the traditional finance sector. So from the cryptoscope um let me now actually define what the agent is supposed to do.

[~12:17](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=737s) So we talked about all the things that the agent should do as just a simple conversational agent. This is the general UX requirements and extra requirements things we should keep in mind as we're building. But now let's actually talk about what the agent should do and uh you know what it should it should be useful for. So let me make this statement first and then we'll talk about it.

[~12:39](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=759s) The crypto agent should be useful for anyone trying to hold a position for at least 1 hour with the AI agent giving the user full picture of the project in real time to give the user enough confidence to make an informed investment decision.

[12:53](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=773s) So we don't want to target people who are doing day trading like staring at candlesticks. We don't want to target people who are doing memecoin trading. We don't want to target people who are doing algorithmic trading. And the reason for that is AI, specifically LLMs, are extremely good at processing unstructured data. Things like tweets, articles, blogs, papers, and then combining that knowledge with structured data. That is something that is extremely useful for developing investment thesis, long horizon reports and generally deep research and root cause analysis.

[13:38](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=818s) If you want to create an AI agent for something like automated trading, algorithmic trading or you know watching some signals that are very well defined for all of those things, you would be much better off building a traditional machine learning model uh or or multiple models and a workflow that is able to detect your signals and then take action based on those.

[~14:00](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=840s) So for our purposes developing with LLMs, we want to develop a crypto agent that uh is simply taking the name of the project or taking a token or taking the market and describing at a high level what is happening, why it's happening, and then provide short, medium, and long-term investment thesis as long as uh they're not too short-term.

[~14:21](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=861s) So people like long-term investors would be interested in such a tool um where it would be able to provide analyses similar to misari or deli uh reports. Uh swing and casual traders would be able to use this tool because they will be able to know what's actually happening uh in terms of events around the project. What is the different liquidity uh you know liquidity behavior from day to day? Um is this a good day today in terms of uh you know general uh sentiment? Is this a bad thing in terms of general sentiment?

[14:55](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=895s) And people like TGE traders also who are investing early into a project or investing only around TGE time will be able to use this tool because they'll be able to gauge the fundamentals, the team information, the product information, the tokconomics and make a prediction whether the uh project is going to succeed at TG and how far it might go. So this is the scope for a crypto agent.

[~15:18](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=918s) Now even with this scope the uh the amount of data that we need to process is ginormous. For people who have tried building a crypto agent they know that it's really difficult to put all of this data together. For people who have never built a crypto agent might be scared looking at the screen but it's true. You have to take a look at dozens of signals.

[~15:40](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=940s) I have only put down 15 non-exhaustive categories here on the slide, but you have to look at dozens of signals in order to make an informed decision on your investment. And some people depending on how degenerate they are, they might actually take only one or two signals and that should be enough for them.

[~15:59](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=959s) But uh given the vast uh you know the the the vastness of the crypto space and the diversity of the users all of these things should be easily accessible to the crypto agent and also should be used uh to interpret um a good answer and uh the the answers that the agent should return uh should be reliable and consistent from run to run.

[16:21](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=981s) So if I ask uh you know what do you think about plasma? What are the latest news? What are some partnership announcements? You know do you think the sentiment is good? I want to make sure that if I ask that question uh in about a minute it should probably give me something similar and also should probably use the same tools and get the same data that it did the first time.

[~16:43](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1003s) So this kind of consistency and rel reliability will be a big target for how we build the crypto agent over time. Okay. So now we're moving to step two which is defining success and for that I'll pass it off to Sedant who will talk about that and also the actual process of building the agent. Thank you Ale. I'll be taking on from here. Hi everyone, I'm Sal again. We'll start with uh defining the success for this crypto agent.

[17:09](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1029s) Okay. When we started building this crypto agent, we realized that there is no one specific set of queries that a lot of users ask. Even pro traders, Dens, they want to know everything about a token. But still, there are a lot of other scenarios. Example, market research, example D5, uh data points, onchain data.

[~17:26](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1046s) So there is a lot of information, a lot of insights most of the users are asking for and we realize there's no one single spoon with which we can serve all of them. And then over a period of time we devised various strategies to figure out at least we are able to do justice to most of them if not all of them.

[~17:47](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1067s) What you see on the left side are various categories of queries which we have defined internally and uh gradually we started thinking that yes we should push the benchmarks in each one of them. And when it comes to the evaluation criteria for a while we started hunting for a third party external eval so that we should not feel that yes we are biased towards our answers.

[~18:09](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1089s) Uh lately just in the I would say in the last two weeks DM mind came up with an amazing benchmark specific for crypto. Uh it is roughly around 200 queries and internally we have been benchmarking ourselves and I would say probably the rest we have been uh constantly improving month on month.

[18:27](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1107s) So there are four broad parameters. We realize that uh a conversationbased chatbot should strive to improvise on all four of them. Most important is relevance that what query a user has asked. Is that answer even relevant uh to the intent behind the query? The second is a temporal path because yes most of the users have at least some notion or some intent that they want to trade if not immediately maybe in the short run or the

[~18:55](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1135s) long run. So yes having temporal relevance for the answer if there's a recent happening what would the impact of it and how let's say the price of today versus figuring out the price 3 days back. So I think that's super important especially in the context of financial chatbots or crypto chatbots data consistency because it should not happen that yes if you're saying something the cohesiveness of the answer is lost in the second part of the answer and yes it should be factually correct whatever we are presenting.

[19:27](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1167s) Finally is the answer depth that if a user has asked a simple prompt or simple query that are we able to just give a one line answer depending upon the query or if the user actually wanted a full-blown answer are we to understand it and maybe give four five different I would say layers of answers around it and it should not just be pure information but an insight which can eventually help him or her to actually

[~19:53](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1193s) place that trade or do more research or a specific project with that we'll move to actually building the agent and like colleague mentioned we had gone about it in various iterations and we realized that the most important thing is to first build the agent and now in order to build an AI system specifically in the context of conversational AI using LLM which are amazing uh there are various levers we have yes uh right now for this

[~20:19](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1219s) talk we'll restrict ourselves to just four of them and yes there could be a reason that why we are not finetuning and we can get better results but over a period we realize that there's so much which we can squeeze just by having amazing prom techniques right agentic architecture uh I mean uh state-of-the-art LLM and right uh API tools uh so yes these are the four different levers which we have and you would see in the

[~20:46](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1246s) next few slides that how we have taken various criteria and deciding okay which LM should we use which tools should we use which agentic architecture would suit a purpose the With that, let's start with the first

[20:59](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1259s) one. We started building uh the React framework uh for a crypto agent uh almost I would say few months back and the intent was that we wanted to focus that anyone who comes up with a complex query we should be able to resolve it. Our idea was that if we are able to resolve complex query we should be able to do justice to the simple and I would say pure datadriven queries as well.

[~21:23](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1283s) Uh so u if you see in the uh diagram it's a simple one which is there's a user who comes up with a prompt a query and then he or she might have some chat history of the last uh sess of the session which they would have been asking about and the user the llm understands that yes this is the actual intent of the query and as mentioned there's a rephraser and uh the rephraser's job is

[~21:49](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1309s) to understand the past history of the query and accordingly it figures out okay what is the actual query the user is asking about. Uh so now we divide the entire uh query into two different component. One is the search component. The search component is predominantly about the query which we just come up. We fire it up on Google search by different APIs.

[22:10](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1330s) Uh get the results and then it go finally in the broader context. The second part is we also have amazing uh token asset reports which are live on sentient chat. Please check them out. Uh so we have an internal data layer and out there we collect data from multiple sources including sentiments, Reddit sources, X handle and bunch of other data points and also we have uh structured data APIs example D5 lama coin gecko.

[~22:35](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1355s) So we collect the data from these two different sources and then we have a tool calling uh react loop agent which looks at the data points and looks at the answer and looks at the information provided and thinks whether this tool or this information coming from is good enough for the query which has been asked.

[~22:54](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1374s) If not then again it goes back in loop and then again it tries to fire up the right kind of endpoints and then again it comes back maximum we do it around four times and then finally once all the data has been collected it comes up with the final I would say the reasoning agent uh which looks at all the data points and then finally gives the final answer and yes in order to make uh the

[~23:21](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1401s) entire agent more I would say wholesome and more capable we also built the capability of coding in it. So yes, if u query involves more statistics, more uh mathematical computation, then yes, even that was possible with the current react uh framework which we are using.

[23:37](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1417s) Uh definitely it had some pros and cons. The pros were we were able to beat uh I would say close source and uh if someone comes up with the complex queries which even had less two three different uh levels to it we were able to uh decompose them and then finally give a good answer and uh also because we had coding so the breadth of the queries also expanded.

[~24:00](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1440s) The biggest con which we realized especially in a consumer domain product was that latency was too high. it would often exceed 2 minutes and if I expect a user to be engaged on my platform, a user to spend more time, ask more queries, uh have more follow-up queries and kept the momentum going and for that 2 minutes is too long a time.

[24:22](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1462s) So we realized okay that is a major pain point which we had to solve. That was our biggest learning. Uh second is uh so far we did not have something which we call it as a coin resolution service means if there are two tokens with the similar ticker I mean different data points would come and it would result in hallucination. Okay.

[~24:41](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1481s) Uh last is it was not scalable and uh because we are adding too much prompt and the overall prompt size started ballooning up too much which means that yes imagine it's like an intern. Okay. So imagine it's like an intern and if you give too much of an information to this person and then expect him or her to give a great answer that's not possible.

[~25:02](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1502s) So that's what we call it as a context route which is uh in the initial when the prompt is I would say small the person knows okay I have to do this great but if you get too many information too many guardrails around it then one it takes a lot of time to process it and then sometimes it might give good answer sometimes it might even give a great answer or sometimes a bad answer so there's

[~25:27](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1527s) no consistency around it so that that's what we call as context that yes you can't really expect a consistent answer when the prompt size started becoming too much and that just happens across all LMS which we have seen.

[25:40](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1540s) The second need which we mentioned about was the coin resolution service. So example the scent uh token it would have it has a ticker of scent and the sentiment token it also has a ticker sent. Uh so if the same uh if any of these queries come up to the LLM it would get a bit confused and it might pull data from both of them.

[~26:00](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1560s) Let's say search might go to uh sentiment, the other might go to sentient and it would become a bit confusing which one to pick it up and which eventually would result that either the entire data is wrong or maybe half a part of the data is wrong. Okay, next is guided strategy. So this is agent V2 where we realized the biggest thing which we have to fix is number one is the latency.

[~26:22](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1582s) Second two is con resolution because that can allow even scammers to uh play around with the token name, ticket token name and then scheme a few and plot a scheme and then maybe scam a few people. Uh so guided strategy was our attempt to come up with consistent answers which means that one a user has fired up a query there's a rephraser which looks at the past historical chats and the coin reser service which has resolved

[~26:46](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1606s) the coin and now finally we look at for the given query which a user has asked do we have some sort of a strategy which means some sort of a guidance available to the LLM if it is yes great the answer comes up if not then it just falls back to such Now the biggest challenge as you can now foresee is that there's only a limit to how many strategies we can write because if you look at the kind of queries which

[27:12](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1632s) are coming up in crypto domain I mean it could be anything and everything under the sun. So more often than not uh query would go back to search which means that yes there is very little control we have in terms of in terms of ensuring that yes we have a deeper answer uh good insights in the answer and it should be relevant to the answer whereas if the strategy does exist yes there is low latency uh

[~27:38](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1658s) but there's not enough depth in the answer it's very I would say rigid and hence it's obviously it's not scalable So those are the pros and cons of this G strategy. is much more uh lower consist uh latency and we have a I would say a tighter control in terms of what kind of an output we want to produce and it's great for I would say rule based agents and maybe in some scenarios even for crypto

[~28:05](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1685s) agents we can still have some role of guided agent but more often than not because the breath is so much it kind of falters and like I mentioned it's not uh scalable and because of these things we realized yes uh we have to find a fine balance between a react approach which means it takes too much of time.

[~28:26](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1706s) It's a bit complex but it does a great job at producing deep relevant answers and a guided strategy approach which is a bit rigid not scalable but has low latency. So now if I realize that what are the other nuances which we learned over the course of time is one

[28:44](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1724s) that if you rely too much on the AI for let's say for all the steps of figuring out a great answer it will start resulting in inconsistencies in the answers and eventually hallucination and yes we can't rely too much on prompting because if we give prompt for every scenario then it's not scalable and obviously the prompt side would start increasing too much Uh so yeah so with this uh limitations we now move to the third iteration

[~29:13](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1753s) of our entire crypto agent which we call it as SA which is semantic embedding and reasoning agent. So let's start with the diagram first. Same thing a user fires up a query looks at the chat history rephraser comes up with a finally rephrased query and then we have a coin resolution service.

[~29:33](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1773s) Now again the search gets fired up but this time we have a search which is doing one round of uh expanding the query and then it does one round of query uh decomposition and uh we comes up with four to six different answers and on the second side instead of having a specific guided agent or I would say four loops in a react now there is an embedding uh uh we have created a vector DB to

[~30:03](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1803s) match the embeddings of the query with the specific tool calls which we have internally and then bases it it decides okay for this specific query which all tools which all endpoints are most

[30:16](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1816s) relevant. So that information and that entire data set is being passed on to the next step. So data comes from search which is happening in parallel and also the data comes from all the different API endpoints which have been matched by the embeddings and it goes to the context collection and finally there's a reasoning uh it looks at all the data points and it figures out okay now with this thing what is the best answer which

[~30:41](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1841s) we can give the other innovation that we did on top of it was we introduced something known as dynamic prompt as you said that yes uh guided agent was the main challenge was was that it was too rigid too specific but it was able to produce specific answer and if I expected something okay I want let's say these three different layers or these five different dimensions through which I look at a specific examp query example let's

[~31:06](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1866s) say um project fundamentals or a token research report then it would give me that so that's how we tried marrying it in dynamic terms for each of the different categories of questions which we earlier pointed out there are uh specific chain of thought based uh reasoning which is there in terms of layers of how the thinking would happen from an LLM perspective and also we wanted to customize the answer so that there is some depth in it and it is relevant. So in order to bring that relevance especially for that specific category we have added dynamic prompts.

[31:39](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1899s) Okay and that's the same TLD which is we can see on the left hand side. Uh finally let's come to the amazing uh pros and cons because obviously even with all this innovation we still see yes there are a few cons in our current scheme of things. Number one is that latency is manageable because that's super important considering it's an eventually uh consumer grade product.

[~31:59](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1919s) Uh but we have um uh and we have precise control over the tools execution. Right now we have more than 50 endpoints which we're calling and earlier we used to face a challenge that uh sometimel might pick irrelevant tool endpoints or hence there might be some noise that would start coming in the answer but now because of embeddings we have a much more tighter control and I would say it's to a large extent is almost 100%

[~32:22](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1942s) accurate in terms of what we want to pick yes we foresee that as and when we increase the number of uh endpoints of API providers there could be a chance that yes even this embedding might start we start getting some noise in terms of a wrong uh embedding might get picked up but then again it might be slight slightly delayed uh and now because the tool that we are calling are more controlled in terms of the

[~32:46](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1966s) data which is coming from them so the hallucination part is also relatively better in terms of uh compared to what we had seen in the earlier react agent the cons is uh because we wanted to make it nimble and focus I would say on the maybe 95% or 97% of the crypto queries yes we did not integrate the coding abilities design it yet. Next is if there are complex queries which require two or three

[33:09](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=1989s) different steps in the queries which have to be uh I mean which have to be taken. Uh those complex queries we can't solve them I would say uh satisfactoryily at this stage. Roma which is again an amazing agent uh by sentient labs is and it will it is upcoming and it would do great justice to the complex queries. Okay.

[~33:32](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2012s) Last is uh again just summarizing the embedding based templating is cheap and it's fast uh because it's a simple coignity between two different embeddings. So it's fast and uh another thing which we realized is dynamic prompts uh it helps in building great depth across crypto categories while it is able to maintain consistency. So I think that was super important considering that's an and uh consumer product.

[33:58](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2038s) Uh so right now I would say at the current stage we are currently digging deep into this approach which is of how do we ensure we are able to use embedding at different uh um uh levels of agentic architecture so that we are able to maximize the uh I mean the possibilities which the embedding approach gives us and the second is how do we leverage dynamic prompting a bit more and so that we are able to

[~34:25](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2065s) give more customized answers and by understanding the intent of the user Finally, let's come to evaluations. Okay. So, current model which is available on sentient chat uh chat.xyz. Please try it out. The currentl model is gios 128b instruct and coin 8b embedding. Uh we had tried a lot of open source models including llama 3.1 for JM deepc 235.

[~34:46](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2086s) So like pretty much every uh state-of-the-art open source model we have tried and we are aware of it's not like all of them are bad but like we had to find that fine balance between latency and the quality in terms of uh able to do parallel tool calling in terms of um able to synthesize the answer which is relevant as per the intent of uh the user's query.

[~35:10](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2110s) Finally when it comes to tools uh so we have web data which we uh gather from other API providers and we have X data Reddit data and also we get YouTube comments data we have tokens website data so that we get a lot of legit information about a

[35:28](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2128s) tokens research tokconomics the team behind it similarly in terms of structured data APIs we have uh all the who's who of the API providers coin gecko deflama arcom crypto rank coin glassass binance kaido and many four. So now by combining both of them and running the internal benchmark, so we have around uh 200 queries for our internal benchmark.

[~35:48](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2148s) Um we started with I would say pretty vast uh breadth of queries almost 2,000 and then in order to be more scalable, we thought okay let's compress them and then run them over a period of time. Uh so example sample queries like compare height with other DEX projects or the MCD divergence on BM daily charts. Does it uh change because of increased volatility?

[~36:10](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2170s) And the we wanted the evaluation on four different parameters and like I mentioned earlier temporal relevance and the relevance of the answer to the query, the depth in the answers, the consistency in the uh data which is being provided that these are the four broad parameters and obviously there are a lot of nuances under each one of them but these are the four broad mutually exclusive parameters with which we are measuring what the good answer is.

[~36:37](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2197s) The LLM that we use is deepse 671 billion parameters. So it's state-of-the-art and it's a recent model. So it is able to do justice to understand the depth which is expected out of this uh chatbot.

[36:50](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2210s) So let's come to the most amazing part of the entire exercise. So we have been toiling really hard over a period of time and in order to beat closed source models that's not an easy task. So hats off to the team of sentient chart to deliver this amazing uh chatbot specifically tailored for the crypto queries.

[~37:08](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2228s) So if we look at the four different parameters, yes, some of the models are scoring well in let's say in the one specific domain of the one specific parameter, but broadly we are able to beat nearly all of them and this has happened obviously for a variety of reasons including we have access to paid APIs which they might not have and our prompts are a bit more customized in terms of what we trying to specific use

[~37:34](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2254s) case or the niche use case that we are focusing upon and the just FI so we wanted to use the uh UI answers because we're not able to get the uh API answers from the finance module for everything else we have directed from the API with web search.

[37:50](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2270s) Uh next evolution we wanted to do was with a third party an external benchmark because so far we were kind of struggling how to find a good uh unbiased third party benchmark with which we can measure our uh success versus uh how other uh chatbots are performing. So lately in the last 2 three weeks uh DM mind came up with an amazing uh benchmark and it has roughly around 3,500 uh objective queries and subjective queries combined

[~38:17](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2297s) together and they divided into various subcategories so that we can measure performance across each of these categories and then they evaluated almost 35 LLM models. So it's a good I would say a good holistic and a good comprehensive evaluation which uh is being pushed and it's a unbiased third party and we wanted to vet our uh performance against uh these 35 LLMs.

[~38:39](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2319s) So just an example of let's say objective query would be example select all the strategies in a multiple question like uh which would help us to optimize yield and similarly a subjective query is a bit more complex if you have to uh let's say task is to evaluate the current treasure composition and create a diversification strategy as per different uh the current uh portfolio is uh so uh so now from 35 LMS which have been evaluated

[~39:06](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2346s) uh the best state-of-the-art is uh Jupiter medium which is scoring 7.6 and we with all the innovations and all the improvisation that we have done over a period of time we are score is almost close to 76.

[39:20](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2360s) Uh so if you look at it uh this is an amazing achievement an amazing feat considering that uh it's uh it's a I mean it's an open source model which is not fine-tuned which is not uh uh and this also has I would say in terms of limitations of the latency part of it because in some of the example GP5 high uh the latency is slightly on the higher side and we wanted to find that fine

[~39:46](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2386s) balance overall. Okay. Finally, we are coming to the conclusions and with this I'll hand it over to Om who will take it from forward from here.

[39:55](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2395s) » Thank you Sedant for that walkthrough of the development of the crypto agent and the evaluations. I hope that everybody here learned a lot. Give me just a few minutes to draw several final conclusions. First things first, building general agents is hard. Building general agents on open source models is even harder. and making them on top of it consistent, reliable, all the while maintaining decent latency and user experience is extremely difficult.

[~40:23](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2423s) So, let's focus on the key learnings that we presented in this in the slides and uh hone in on each one of them one more time. First, if you're building anything in crypto and finance, you need to have a very robust self-consistency layer. Different projects will have similar names or even same names and in the case of crypto you may have tickers that um belong to multiple projects at the same time across different chains.

[40:53](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2453s) Therefore, when you're retrieving any information from your tools, you need to make sure that the information you're consuming is actually from the project that you have identified users intent to be referring to. It may be the case that a search tool returns information from multiple projects and is trying to combine them into one hot mess.

[~41:15](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2475s) It is up to you to build that middle layer that makes sure that project names and information about them is delivered consistently and reliably about the same project according to users intent. The second thing is that we learned is the danger of context rot and overloading. We do recommend that you start with one prompt regardless of what architecture you pick.

[~41:39](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2499s) It is during that iteration of you filling out that prompt, adding new clauses, fixing it, changing it, restructuring it that you're going to patch in the gaps, but also encounter that context rot ceiling or that effective context window ceiling. And it is at that point that you will need to find a way to scale your prompts.

[42:02](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2522s) For us, we've tried two approaches. The first approach, as we mentioned before, was the guided strategy agent approach where we prescribed very well-defined strategies that the agent should follow in case a certain question comes. Now, while it is really good for something like a customer service agent where the protocol is very strict for what the agent should do, it is not scalable for something like an actual general AI agent.

[~42:28](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2548s) For that reason, we tried something completely different that we have barely seen anywhere and that is this semantic embedding matching on prompts. And hopefully we'll release a paper soon and you will read more about it in the blog post because it is truly something new and something very effective both on the performance side and the cost side.

[42:50](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2570s) To conclude, the current architecture of the crypto agent took quite a while and if you're a developer who wants to build similarly complex systems, it will be a process. It will not be a oneshot for you to get there. In the case of our crypto agent, with just a few improvements, we hope that it will become a reliable workhorse for any trader who is doing crypto research.

[~43:15](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2595s) But we do want collaborators and we do want people to be engaging with us and for the same reason we have been presenting the slides. Setient is always open to collabs. Whether you're creating amazing prototypes, trying completely new and innovative architectures, or you're in the field of continual learning, or if you're researching AI agent autonomy, those are the things that Sentient Labs as an AI research and products organization specializes in.

[~43:42](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2622s) And we would love to build innovations in open source AI that way in those areas together. At the end of the day, the goal of Sentinium is to empower the world to build open source AGI. And we're doing that by building this ecosystem of open source developers, investors, and supporters through grid. Currently, we have 110 partners across compute, storage, research, and more. And we would love to invite every one of you to join Grid and actually help advance the frontier of open source AI and keep it competitive and sustainable against closer alternatives.

[44:18](https://www.youtube.com/watch?v=3ih86ZfsTr0&t=2658s) I hope that you learned a lot from this presentation and I hope that you have a wonderful day.
