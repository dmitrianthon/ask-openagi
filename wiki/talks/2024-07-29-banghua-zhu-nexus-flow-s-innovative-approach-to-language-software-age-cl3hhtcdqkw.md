# Banghua Zhu: Nexus Flow's Innovative Approach to Language Software Agents - Open AGI Summit Brussels

[Watch on YouTube](https://www.youtube.com/watch?v=CL3HhTCDqkw) · Open AGI Summit, Brussels 2024 · published 2024-07-29 · 7:52

- [Banghua Zhu](../speakers/banghua-zhu.md), Nexusflow

Explore Professor Banghua Zhu's presentation at the Open AGI Summit in Brussels, where he introduces Nexus Flow's unique approach to creating language software agents using customized language models. Professor Zhu, co-founder of Nexus Flow and incoming Assistant Professor at the University of Washington, describes the advantages of separated models where separate models are used for extractive and abstractive reasoning to yield impressive results in capabilities.

## Highlights

Lightly cleaned up from the captions.

> “Write me a poem about the moon: that's where hallucination is not a bug but a feature.”
>
> Banghua Zhu. [Banghua Zhu: Nexus Flow's Innovative Approach to Language Software Agents - Open AGI Summit Brussels](../../wiki/talks/2024-07-29-banghua-zhu-nexus-flow-s-innovative-approach-to-language-software-age-cl3hhtcdqkw.md), [1:33](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=93s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:02](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=2s) hi everyone my name is Ban I'm co-founder of Nexus flow and incoming assistant professor at University of Washington so today I'd like to share with you at Nexus flow how we build Enterprise grade ji software agents using our own customized open language models so here's one example for ji agents imagine the case where you have multiple softwares to and tools to uh used together one example would be the human come and with the instruction like please

[~0:32](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=32s) go to the concert hall in San Francisco visit it last time and pick up my song along the way and in the meantime you do have tools for navigation to get location and get visited uh last visiting places so in this case we hope the agent to interact with the like human in a chat interface saying like sure I will navigate and pick up your and then also give you some suggestion on the driving speed Etc

[~1:03](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=63s) but down behind the chat interface we also hope the model or the AI agents to actually use existing softwares to call the functions to actually um execute the task accordingly so in this case we hope to first get contact with sound get location and then get last visited visited places in San Francisco and then call the navigate function to do the full navigation so this is definitely very complex instruction following and

[1:33](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=93s) two use capabilities and we hope to accomplish that in a safe and helpful way so one simple question is would simply prompting gp4 be enough for this G agents so we have some case study from our own Enterprise customers voice where people find that the demo with gb4 is really insufficient in accuracy where the success rate is lower than the production desor especially for the complex use cases and also gbd4 tends to hallucinate with some non-existent

[~2:07](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=127s) software tools and in production we really want minimal hallucination on the other hand we also hope to have very low latency while GPD Force latency is really in not quite acceptable especially for complex software manipulation tasks so what's our solution before uh diving deep into that we did observe some interesting trade-off between two gii agents reasoning capabilities one is extra reasoning which reely requires a reliable synthesis of intentions so one example is navigate to San Francisco

[~2:42](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=162s) and pick up my song where we just hope the model to follow the instructions directly and call the right function but on the other hand we also have some abstractive reasoning where Hallucination is not a bu about the feature so one example of this would be write me a poem about

[3:06](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=186s) Moon so during our development models we notice that especially for small models it's better to decompose those two capabilities so for extra reasoning we're open sourcing one model called Nexus rythm v23 B which is a model dedicated for function calling that is suring GPT 4 in complex to use cases with minimal hallucination and on the other hand for abstracted reasoning we're open sourcing styling 7B which is so far the best mro 7B based chat model in

[~3:40](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=220s) the most recognized human evaluation leaderboard checkboard Arena and it's also surpassing larger models like mixure a time 7p so we use starting 7B to interact with the customer and behind the scene we're using Nexus River certain B to actually um call the right functions so let's dive deep into Raven first so we are focusing on multiple uh cases of tool API so one example would be single tool API where the software is only required to call

[~4:14](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=254s) one functions to accomplish user queries and in some cases we might also need parallel to apis where the users request must be accomplished with at least two costs and there also be n two apis where we need to First Call one function and use that function's output to Fed into the other

[4:37](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=277s) function so we carefully do the human creation of benchmarks for this zero shot two use cases for both single parallel and even nestive tool apis and in our own Benchmark we observe 7% higher accuracy especially for parallel and netive Tool apis L 4 with 100 smaller model size so we start from code Lama certain B which is which is an prior coding model released by meta and we do the post training and tuning for two use

[~5:11](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=311s) reliability so as a result we greatly improve extract reasoning capability for Reliable tool use so that our Riv model is surpassing qbd 4 with much smaller size there also third part in validation for our the superiority of our model where it has shown by the rck bench paper that our model is only one that attains zero2 hallucination on the third party benchmarks where jd4 tend to hallucinate with some non-existent tools the one example of this would

[~5:45](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=345s) be when I Supply the model with two tools like Yahoo search and bean search and user asked what's a zip code for Palo the agent might hallucinate a Google Search and call the wrong function without using the existing functions from the tool list and we're also comparing our models success rate

[6:08](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=368s) with super GP super5 and turbo where we found that there's a 71% task level win rate over before as much smaller model size so for starting we're also trying to do human preference alignment at soda data efficiency to improve the safety and helpfulness and try to customize for your own model so we're building new arra pipeline for strong chat model and at the time of release our starting 7B model is ranking 13th of chat B Arena

[~6:43](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=403s) and it's also beating models like Lama 270b Gera Pro 1.1 and also a mix Pro 8 time 7B actually both St and Breen have been released for more than six months and during this time period there have been much more stronger base models being released like Lama 3 and Gamma 27b so what what's next for our model development we have been working very hard to combine both capability of styling and Raven on a much stronger based

[~7:19](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=439s) model as a result we're excited sure that we'll be soon releasing another open model that is much stronger in both chat and function calling so since there only a 10-minute talk I won't be cover more all the details here but happy to check more

[7:40](https://www.youtube.com/watch?v=CL3HhTCDqkw&t=460s) offline about what we have been doing and also about uh what we have achieved in NEX flow thanks for listening
