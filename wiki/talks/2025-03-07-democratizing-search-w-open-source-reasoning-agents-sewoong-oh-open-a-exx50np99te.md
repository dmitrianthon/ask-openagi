# Democratizing Search W/ Open-Source Reasoning & Agents \| Sewoong Oh \| Open AGI Summit EthDenver 2025

[Watch on YouTube](https://www.youtube.com/watch?v=eXx50NP99tE) · Open AGI Summit, ETHDenver 2025 · published 2025-03-07 · 12:19

- [Sewoong Oh](../speakers/sewoong-oh.md), Sentient

Sewoong Oh from Sentient takes the Open AGI Summit deeper into democratizing search with open-source reasoning and agents.

## Highlights

Lightly cleaned up from the captions.

> “The reason we're going open source with all this is that all of you can improve upon what we provide.”
>
> Sewoong Oh. [Democratizing Search W/ Open-Source Reasoning & Agents \| Sewoong Oh \| Open AGI Summit EthDenver 2025](../../wiki/talks/2025-03-07-democratizing-search-w-open-source-reasoning-agents-sewoong-oh-open-a-exx50np99te.md), [10:39](https://www.youtube.com/watch?v=eXx50NP99tE&t=639s)

> “3 minutes left? It's much shorter than I would have possibly imagined. I'm about 20% into my slides.”
>
> Sewoong Oh. [Democratizing Search W/ Open-Source Reasoning & Agents \| Sewoong Oh \| Open AGI Summit EthDenver 2025](../../wiki/talks/2025-03-07-democratizing-search-w-open-source-reasoning-agents-sewoong-oh-open-a-exx50np99te.md), [9:07](https://www.youtube.com/watch?v=eXx50NP99tE&t=547s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=eXx50NP99tE) you guys can hear me okay right there right yeah cool thank you yeah I'm here to uh present the release of open deep search by sensient and this is um work by our amazing team research team at sensient and our goal is to combine the latest and the greatest um reasoning ah thank you reasoning models that have been events is happening recently that includes like starting from llama in the open source World q and deep syn

[~0:36](https://www.youtube.com/watch?v=eXx50NP99tE&t=36s) models and combine them with the reasoning agentic framework that we sension provide to provide you the best performing opsource search AI that matches the performance of all the Clos Source models so let's get started um so as anything in AI there is two schools of thoughts in AI search engines or search AI one is closed world and the other is open world so in the closed World advances have been happening very recently so that we bring

[~1:12](https://www.youtube.com/watch?v=eXx50NP99tE&t=72s) the best reasoning models reasoning um Solutions those include like test time or inference time compute the best out there to provide you the state-of-the-art performance S search AI this includes perplexity ChatGPT you know XA growth model Google and being

[1:31](https://www.youtube.com/watch?v=eXx50NP99tE&t=91s) Microsoft and other things and one of the popular and most you know High performing one is by perplexity AI so that's the one I'm going to mostly be comparing against throughout this presentation on the other hand uh on the open world there are solutions but they've been lagging behind they've been um mostly focusing on retrieval and prompt documentation rag type of solutions having little to know uh reasoning capabilities so we want to change that um because

[~2:06](https://www.youtube.com/watch?v=eXx50NP99tE&t=126s) there's so much to benefit from open source open world starting from lowering the barrier fostering Innovation you can innovate on each other's techniques and uh building community so to do that what we're going to plan to do is provide an open-source solution for search AI that can match or even beat the best closed World Solutions out there so that's open deep search by sensient and what we want to do is we build upon the best opsource

[~2:42](https://www.youtube.com/watch?v=eXx50NP99tE&t=162s) reasoning models that are out there and that will continue to improve and you can plug in those models into our and solution which has two components one is search by sensient and the other is Reon reing agent by sent so search by sent has

[3:03](https://www.youtube.com/watch?v=eXx50NP99tE&t=183s) multiple components including that's intricate including paraphrasing or rephrasing the queries that came from the user so they tailored for the search engine and we get the URLs and documents we need to summarize it retrieve it scrape it and rerank it we make Innovations all these components shout out to Salah who made a lot of uh this work for open source completely um but today I won't have time to go over the details of the search part

[~3:35](https://www.youtube.com/watch?v=eXx50NP99tE&t=215s) I'm focusing more on the reasoning agent part where the search output is fed in as a context to the reasoning agent by sensient which has which uh accesses or wraps around the open source llms that we're going to uh use this includes in our experiments Lama 3.1 with 70 billion and deep seek our models and what we do is we allow this you know High performing language models to use three tools one is search so it's

[~4:07](https://www.youtube.com/watch?v=eXx50NP99tE&t=247s) allowed when the initial search didn't retrieve the information that you need it's allowed to search again for the information you need another thing is calculator we're not going to do complex mathematical things in our search but just having this separation between llm taking care of the reasoning and the language linguistic parts and logical parts and having everything related to

[4:33](https://www.youtube.com/watch?v=eXx50NP99tE&t=273s) arithmetic kind of set aside for the calculator makes it much easier and coherent and precise for whole reasoning system as like a human would do if you had an extra hand and another thing is to think and reflect upon its own outputs and if anything's ambiguous you can go back and think again until it is clear what the answer is and giving these three tools and bringing techniques like self-consistency uh Chain of Thought fuchia prompting and

[~5:04](https://www.youtube.com/watch?v=eXx50NP99tE&t=304s) others we provide these two techniques as open source and let's see what we can do with it okay I'm not keeping track of time so anyone Anon is your someone should tell me if I'm three minutes left okay um if I have three minutes left please let me know okay so frames Benchmark is released by uh de mind open Google de mind last year in September and it's one of the kind of complicated uh Benchmark when

[~5:36](https://www.youtube.com/watch?v=eXx50NP99tE&t=336s) it comes to retrieval search and factuality they designed this so that you need to get multiple sources of facts and information combine them in a coherent way in a logical way to get the final solution and I'll show you examples in a bit on this benchmarked in the close Source World GPT 4 4 achieves a ex uh impressive performance of 50% um perplexity have two modes that we

[6:05](https://www.youtube.com/watch?v=eXx50NP99tE&t=365s) can access one is the default perplexity which gets about 42% and perplexity Pro which uh has reasoning capability and probably multiple searches on top of perplexity default that gets about 44% and it's much slower than the default mode but much more uh high quality in the open source world uh deeps R1 so president gets less than llama for these tasks about 30% llama gets about 34% and our goal is to build upon these language models that

[~6:35](https://www.youtube.com/watch?v=eXx50NP99tE&t=395s) are amazing but wrap it around our agentic reasoning agentic framework so that we match or improve upon this close world and we get about 56 or 57% and this is a fair comparison I'll explain what I mean by Fair later about five slides later but let's look at how we achieve this Improvement in comparison to perplexity so a example question from frames Benchmark look like this and you can notice it requires multiple factuality information to be

[~7:06](https://www.youtube.com/watch?v=eXx50NP99tE&t=426s) gathered correctly and combined correctly so maybe it's what year was the band leader of the group uh who originally performed the song sampled in Kanye West song power born so you need to multiple things you need to know which song was sampled you need to know which band Play the song You need to know who the leader is and you need to know the birth year of the leader and then you'll get the

[7:36](https://www.youtube.com/watch?v=eXx50NP99tE&t=456s) right answer and the true answer is 1946 if you plug into perplexity you can try it we just plugged it in and got this answer and I might have cut off some parts of it just for the presentation uh but what it does is that it gets the song that's uh sampled correctly 21st Century's schizoid man the band correctly is King Crimson but then whatever the results from perplexity search didn't have the information about who the

[~8:08](https://www.youtube.com/watch?v=eXx50NP99tE&t=488s) leader is just guessing that it's someone else and of course gets to birth year wrong because is someone else's birth year and what we do is we bring reasoning around llama which is not particularly tailored for reasoning llama is more generic model as opposed to more reasoning models like deeps but if you wrap it around with our reasoning agent by sent and fed in the high quality retrieved documents from search by sent then this happens we

[~8:40](https://www.youtube.com/watch?v=eXx50NP99tE&t=520s) always start with thinking about the context or the documents that you retrieved from sensient search and it first identifies what it needs to do four things that need you need to do that I just said last slide so I'm not going to repeat it again and then it goes on to understanding the context and see what it has it's got the uh

[9:07](https://www.youtube.com/watch?v=eXx50NP99tE&t=547s) B the music sample correctly the band correctly just like perplexity but because our search I think in this example is better than what perp search does we also get the leader of the band correct which is Robert FIP and then it realizes that it didn't have any for 3 minutes left okay it's much shorter than I would have possibly imagined okay I'm about 20% into my slides but I I'll give you the gist of it so

[~9:36](https://www.youtube.com/watch?v=eXx50NP99tE&t=576s) okay so then uh it realized that the search didn't give back the birth year of robot F so it calls an action which is one of the three tools that we provide and calls the search internet action with robot free birth ear as a query gets it right ear and gets it the right answer maybe I have time for one more example and to run to the conclusion why not so this is another example where you

[~10:06](https://www.youtube.com/watch?v=eXx50NP99tE&t=606s) have to get the you know how old a person would have been who's the winner of this poetry award on the year that you know the book milk and honey was released and then it'll be 90 years perplexity doesn't realize that it needs the winner of the prize not the year of the prize and because he don't knows doesn't know who the winner is of course it doesn't get it right our search engine will give you the right information who the winner is

[10:39](https://www.youtube.com/watch?v=eXx50NP99tE&t=639s) and who the birth year is and as I said it calls a calculator to calculate the difference to get the year or the how old that person would be which is 98 years because the separating out these two tasks makes it much more coherent for this uh you know reasoning models to get the right answer and one last thing um is that it's possible to do even better than what we provide where by allowing more searches

[~11:09](https://www.youtube.com/watch?v=eXx50NP99tE&t=669s) because we judiciously choose to search only when we need to we're only using extra search about 5% of the time but if you allow let's say 10 searches for every query then you can do even better and this is experimental we just Tred the first thing that comes up to mind which is just use 10 different searches with slightly different prompts so there's big room of improvement the reason we're going open source with all this is

[~11:39](https://www.youtube.com/watch?v=eXx50NP99tE&t=699s) that all of you can improve upon what we provide and make it the search even better and better and with that I believe I'm about out of time I got tons of examples which I want I'll defer to Twitter to show you and and with that we're bringing everything open source in a couple of weeks we're just cleaning this up um and you can start with the state of the are performing you know C model with our

[12:10](https://www.youtube.com/watch?v=eXx50NP99tE&t=730s) open source model and make it even better so thank you and that's all the time I got I think
