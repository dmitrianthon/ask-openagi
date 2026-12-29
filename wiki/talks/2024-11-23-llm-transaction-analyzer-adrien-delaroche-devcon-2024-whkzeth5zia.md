# LLM Transaction Analyzer \| Adrien Delaroche \| Devcon 2024

[Watch on YouTube](https://www.youtube.com/watch?v=WHKZEth5zIA) · Open AGI Summit, Devcon Bangkok 2024 · published 2024-11-23 · 14:51

- [Adrien Delaroche](../speakers/adrien-delaroche.md), Google

In this talk from the Open AGI Summit at Devcon 2024, Adrien Delaroche, Principal Architect for Web3 and Crypto at Google, explores the LLM Transaction Analyzer.

## Highlights

Lightly cleaned up from the captions.

> “Recently an airline had to refund a ticket because the bot said that it could be refunded. When your agent says something, you have to make sure that it's really the case.”
>
> Adrien Delaroche. [LLM Transaction Analyzer \| Adrien Delaroche \| Devcon 2024](../../wiki/talks/2024-11-23-llm-transaction-analyzer-adrien-delaroche-devcon-2024-whkzeth5zia.md), [7:43](https://www.youtube.com/watch?v=WHKZEth5zIA&t=463s) *Contains a claim to check.*

> “It's still a bit risky to give your private key to an agent.”
>
> Adrien Delaroche. [LLM Transaction Analyzer \| Adrien Delaroche \| Devcon 2024](../../wiki/talks/2024-11-23-llm-transaction-analyzer-adrien-delaroche-devcon-2024-whkzeth5zia.md), [3:09](https://www.youtube.com/watch?v=WHKZEth5zIA&t=189s) *Contains a claim to check.*

> “Recently an airline had to refund a ticket because the bot said it could be refunded.”
>
> Adrien Delaroche. [LLM Transaction Analyzer \| Adrien Delaroche \| Devcon 2024](../../wiki/talks/2024-11-23-llm-transaction-analyzer-adrien-delaroche-devcon-2024-whkzeth5zia.md), [8:57](https://www.youtube.com/watch?v=WHKZEth5zIA&t=537s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:06](https://www.youtube.com/watch?v=WHKZEth5zIA&t=6s) okay I hello everyone my name is Adrien I'm I've been working around uh eight years in crypto I started um as a smart contract analysis uh um auditor and I was working for a web2 security company and then I worked for consensus I worked on metamask and infura for around four years um and about 2 years ago I joined um Google as a web three principal architect so today I'm going to talk about um briefly what

[~0:35](https://www.youtube.com/watch?v=WHKZEth5zIA&t=35s) you know Google is doing uh in the web three space then I'll talk about the intersection of web 3 and Ai and then explain a little bit what the AI stack is at Google and um then show you some of the demos that we have uh depending on the time we have so when you hear about web 3 and Google generally you not necessarily think uh about Google uh but we actually do a lot of things

[~1:04](https://www.youtube.com/watch?v=WHKZEth5zIA&t=64s) uh in crypto and there are different entities within alphabet that are actually working um in crypto it's really Google Cloud that's preading the the kind of like crypto strategy at at alphabet we have around 100 full-time employees working on web 3 uh we have dedicated experts coming from industry knowledge like myself but we also have researchers and sales and so on uh we also accept crypto payments we have a lot of products as well we have an RPC we have a validator as a service uh for ethereum staking we have

[1:39](https://www.youtube.com/watch?v=WHKZEth5zIA&t=99s) blockchain analytics we have a lot of things we also have uh Google Labs which is formerly Google X that is working on um blockchain research right like U researchers and also Z research we had a a z Summit uh last summer about uh ZK I think very importantly Google has our crypto and is running a lot of validators in a lot of networks so we're running validators on ethereum ronning polygon rtos more recently a g layer

[~2:07](https://www.youtube.com/watch?v=WHKZEth5zIA&t=127s) we run a bunch of abss and that's really important and sends a strong signal as well uh for the community we Google Play is also experimenting with nfts and and and crypto so maybe you've seen that now you can have nft based applications on Google Play you still can't buy them with the c20s you have to use credit cards but is going there uh is a good step uh in the right direction and then also Google

[~2:35](https://www.youtube.com/watch?v=WHKZEth5zIA&t=155s) has invested um in web three companies such as vblocks and yabs okay so um so that was a quick introduction of of uh what Google is doing in the web 3 space and of course you know that there is um Google is really focusing on AI so when you think about web 3 and AI I think there are two ways to think about it the first one is how can web 3 help Ai and the second one is how can AI help web 3 and so the first slide here is web

[3:09](https://www.youtube.com/watch?v=WHKZEth5zIA&t=189s) 3 for AI so how can web 3 help Ai and it's it's not I think it's something that is a bit further down the line but still I'm going to start with that even if it's not really what uh we focus on necessarily so I think there are three main topics where web 3 can help AI the first one is decentralized AI what I mean by that is proving um that for example when you call uh

[~3:32](https://www.youtube.com/watch?v=WHKZEth5zIA&t=212s) an AI model proving that it's using the right model it's using the right data because when you call it then the answer you have could be anything and so having some kind of decentralized network or you know like ZK proofs or stuff like that to prove that it's using this model this data uh could be very valuable the second thing is around fakes you have a lot of AI content nowadays so having some kind of notarization

[~3:56](https://www.youtube.com/watch?v=WHKZEth5zIA&t=236s) on the blockchain digital signature notarization uh tracability of whether it's an article whether it's it's an image making sure that okay it's coming it's coming from this uh uh you know news Outlet or it's coming from this famous author stuff like that is very important and we're probably going to see more and more of that kind of things happening and the last thing in incentivized data and training so basically using web three tokens and the marketplace

[~4:19](https://www.youtube.com/watch?v=WHKZEth5zIA&t=259s) that we know of already for example I layer Marketplace is a good example of how you can incentivize people to run ads and stuff like that similarly we could have using web 3 to uh to to incentivize people to give GPU or Hardware to do some data training or even inference right but that is a bit um in the future right I don't think we

[4:40](https://www.youtube.com/watch?v=WHKZEth5zIA&t=280s) have this kind of stuff ready to use and the Fib side of the coin right is how can AI uh help help repb three and I think most of the use cases that we're seeing uh nowadays is really around that and here is a snapshot of um all of the kind of use cases that we seeing at Google of with the different customers that we are working with so those are in production or being researched heavily

[~5:05](https://www.youtube.com/watch?v=WHKZEth5zIA&t=305s) and most of them we have uh um products or demos working behind um so we've classified them into the three categories complex data intuitively accessible so how can you do like you know market research sentiment analysis I can show you a quick slide on we have a product that is doing sentiment analysis for um web three company to see what's happening on Twitter what's being said is the is the sentiment positive or negative u customer support

[~5:30](https://www.youtube.com/watch?v=WHKZEth5zIA&t=330s) analysis to evaluate if an agent or a bot are doing the job correctly is a specific model working properly and stuff like that AI Explorer I think we're going to see more and more of that and and the demo that I'm going to show is is uh is going to show that exactly AI interface we see more and more wallets um um showing uh exactly what the transaction is going to do and and and that's very

[~5:56](https://www.youtube.com/watch?v=WHKZEth5zIA&t=356s) important for user experience but also security I'm chatbots we talk a lot about AI agents even if it's a bit risky still to give your private key to an agent I think it's going to be very interesting to be able to do some complex exit and entry

[6:12](https://www.youtube.com/watch?v=WHKZEth5zIA&t=372s) strategies for example very easily and have the the agent uh you know handling your private key um developer productivity and something we don't in content generation content generation something we don't really talk about a lot is translation right translation is we see a lot of our customers using this translation whether it's uh um you know by training or so using their own style of of writing they can fine tune their models to have some good translations

[~6:40](https://www.youtube.com/watch?v=WHKZEth5zIA&t=400s) so these are kind of like the different use cases that we're seeing very quickly um the AI stack I think um uh Google is probably one of the only actor with the whole stack that owns from the TPU and gpus so the hardware um to the governance ler and then to the database bi tools and then the whole AIML platform that I'm going to Deep dive a little bit on and then a bunch of uh solution

[~7:08](https://www.youtube.com/watch?v=WHKZEth5zIA&t=428s) and services that we own that are using this this uh um these kind of tools so when we talk about Ai and ml at Google Cloud we have vertex Ai and we have three main components there we have model Garden model builder and agent Builder and I know that I have to go quite fast but the first one is model Garden it's a Marketplace where you can basically in a few clicks install deploy and use any of one of the 150 plus models that we have these models are not just Google models right

[7:43](https://www.youtube.com/watch?v=WHKZEth5zIA&t=463s) main mainly they are open source models and first party and third party models so you see for example any model that you have on hugging face or kaggle you can you can select them and you can deploy them in in a few clicks and and experiment with them we have agreements with Mistral with the Lama with Cloe for example and you can deploy them very easily we also have first party uh models as well as you

[~8:07](https://www.youtube.com/watch?v=WHKZEth5zIA&t=487s) might know Gemini imagine and also we have now open source uh uh first party models like that are the GMA game models that you see here so that's what model Garden is basically about and then when you have deployed uh these models then you have a model builder that are set of tools to make your models uh uh uh fine-tuned and and and more useful basically you can evaluate them you can improve the prompt so you

[~8:32](https://www.youtube.com/watch?v=WHKZEth5zIA&t=512s) have a lot of evaluation tools and managing tools and and this and pipelines and so on that are that are very easy to use for you to make the models more useful and on top of that then how do you include these models into an agentic uh workflow right so you make want you want to make sure that is grounded with some real data so like for example recently an airline had to refund a ticket because

[~8:57](https://www.youtube.com/watch?v=WHKZEth5zIA&t=537s) the bot said that it could be refunded so this kind of stuff when you say when your Bot says something or your agent says something you have to make sure that it's really the case right so grounding the data uh uh is very important making sure that you can uh orchestrate and do

[9:15](https://www.youtube.com/watch?v=WHKZEth5zIA&t=555s) some a rag and stuff like that is is basically what the agent Builder is about so those set of tools I recommend that you take a look um okay so very quickly here um as a demo what what we did in collaboration with the bar chain is actually some kind of like transaction analyzer so what you on the top here what you have is you have Google doc and you can see that you have Gemini pop

[~9:46](https://www.youtube.com/watch?v=WHKZEth5zIA&t=586s) up to say like Hey What Can I Do I Can summarize this document I can help you do some stuff with this document similarly you can imagine in an Explorer having some kind of things that says hey you we can summarize this transaction for you and so the way it works is basically you have this tool where you can input some kind of transaction hash or it could be directly included in the blockchain Explorer and then

[~10:18](https://www.youtube.com/watch?v=WHKZEth5zIA&t=618s) it will take the information from the blockchain Explorer like the source code it will take information uh like the transaction details it will take all of these give it to Gemini Flash in that case but you can use any model uh and then you have an example of the of the prompts we're using and then it will return some explanation of what the transaction is doing and so as an example so that's where I don't know how to do uh okay I think I

[10:54](https://www.youtube.com/watch?v=WHKZEth5zIA&t=654s) can't okay so as an example here when you input the transaction hat um of the of a bar chain transaction uh it's going to take all of this information uh like the source code and the transaction details and it's going to give it to the um to the agent and what you're going to be displayed here is basically um U business analysis and uh uh parameters analysis Technical analyses and what you see that's interesting is that

[~11:19](https://www.youtube.com/watch?v=WHKZEth5zIA&t=679s) the parameters here are a rate and I I can't see from here but I'm yeah it's like setting some commission rate right and the rate parameter here is 500 if you don't read the source code you don't know what 500 means but if you read the source code you know that this 500 corresponds to 5% because the denominator is 10,000 so this kind of stuff if you're not a developer and you don't know what is the

[~11:44](https://www.youtube.com/watch?v=WHKZEth5zIA&t=704s) function that is called and stuff like that then you will not be able to do these kind of things so having an AI Explorer showing that is quite uh uh is quite interesting and the thing that it does as well uh it explains all of this of course but then it extract the the snippet of the source code where um that is the trce basically that the uh transaction is is calling so if you're a developer

[~12:10](https://www.youtube.com/watch?v=WHKZEth5zIA&t=730s) sometimes you want to debug some stuff and you have you go on on ether scan on whatever blockchain Explorer sometimes it's quite difficult to find the actual source code that you care about here it could be doing it automatically you're like okay I want I

[12:25](https://www.youtube.com/watch?v=WHKZEth5zIA&t=745s) care about this transaction here is the source code that you care about among I don't know 5,000 lines of code right so this kind of stuff quite easy but could be quite interesting for um for explorers to integrate um okay so I had a bunch of other stuff but I think I don't have time uh I just wanted to quickly have a word on uh realtime reputation Defender which is basically a tool to um that will

[~12:52](https://www.youtube.com/watch?v=WHKZEth5zIA&t=772s) scrape the and maybe I'll show the the architecture here scrape data from YouTube Discord Twitter all of the kind of source that you care about and then it will use uh uh some um uh rag services to kind of like and Google search implementation to have to understand if the sentiment of the uh of what people are talking about about your project or any incident or events that you want to configure is positive or negative and

[~13:20](https://www.youtube.com/watch?v=WHKZEth5zIA&t=800s) then it will show you some kind of like Trend about uh the sentiment scope right and so this uh uh product is actually uh is actually being built and we are deploying it with a few customers already so if you're interested about these kind of topics please feel free to reach out um I have a screenshot here of what it looks like you can basically create a new incident a new event so for example I don't

[~13:47](https://www.youtube.com/watch?v=WHKZEth5zIA&t=827s) know the bingx Act Right like for example or any incident or your company name for example and then it will automatically you give um some context about what what

[13:58](https://www.youtube.com/watch?v=WHKZEth5zIA&t=838s) it is that you care about and some examples and then it will automatically you know go through the different sources and then create a dashboard for you with the sentiment analysis Trend um and also it will tell you how to remediate right it will give you some action plan on how using AI to tell you hey if you want like you just had a hack and the the sentiment score is plummeting maybe you want to you

[~14:25](https://www.youtube.com/watch?v=WHKZEth5zIA&t=865s) know communicate with the community how to remediate how to uh tell what you're going to do who you're going to re reimburse make make the timelines quite clear and so on by looking at what worked for the companies on the similar topics and so on so these kind of tools are quite interesting as well and I think my time is up by 5 minutes sorry thank you thank you so much
