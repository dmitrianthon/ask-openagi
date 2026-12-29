# Building A Finance Agent With Coinbase \| Lincoln Murr \| Devcon 2024

[Watch on YouTube](https://www.youtube.com/watch?v=hZR5Fx8RV1c) · Open AGI Summit, Devcon Bangkok 2024 · published 2024-11-25 · 10:06

- [Lincoln Murr](../speakers/lincoln-murr.md), Coinbase

Lincoln Murr, Associate Product Manager at Coinbase, discusses the process of building an agent using AgentKit in this insightful session from Devcon 2024.

## Highlights

Lightly cleaned up from the captions.

> “We'll one day be living in a world where AI is the majority of interactions and contract deployments onchain.”
>
> Lincoln Murr. [Building A Finance Agent With Coinbase \| Lincoln Murr \| Devcon 2024](../../wiki/talks/2024-11-25-building-a-finance-agent-with-coinbase-lincoln-murr-devcon-2024-hzr5fx8rv1c.md), [6:39](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=399s) *Contains a claim to check.*

> “We have a class. I don't know what this does. I don't care. I don't need to know. I just copy and paste it.”
>
> Lincoln Murr. [Building A Finance Agent With Coinbase \| Lincoln Murr \| Devcon 2024](../../wiki/talks/2024-11-25-building-a-finance-agent-with-coinbase-lincoln-murr-devcon-2024-hzr5fx8rv1c.md), [3:43](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=223s)

> “Cool, but not onchain. Boring.”
>
> Lincoln Murr. [Building A Finance Agent With Coinbase \| Lincoln Murr \| Devcon 2024](../../wiki/talks/2024-11-25-building-a-finance-agent-with-coinbase-lincoln-murr-devcon-2024-hzr5fx8rv1c.md), [3:17](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=197s)

> “You don't have to be a developer. You can just be somebody with an idea.”
>
> Lincoln Murr. [Building A Finance Agent With Coinbase \| Lincoln Murr \| Devcon 2024](../../wiki/talks/2024-11-25-building-a-finance-agent-with-coinbase-lincoln-murr-devcon-2024-hzr5fx8rv1c.md), [3:17](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=197s)

> “This is how we finally achieve mass adoption: by removing the wallet entirely and allowing agents to act on users' behalf.”
>
> Lincoln Murr. [Building A Finance Agent With Coinbase \| Lincoln Murr \| Devcon 2024](../../wiki/talks/2024-11-25-building-a-finance-agent-with-coinbase-lincoln-murr-devcon-2024-hzr5fx8rv1c.md), [5:13](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=313s)

> “Cool, but not on chain. Boring.”
>
> Lincoln Murr. [Building A Finance Agent With Coinbase \| Lincoln Murr \| Devcon 2024](../../wiki/talks/2024-11-25-building-a-finance-agent-with-coinbase-lincoln-murr-devcon-2024-hzr5fx8rv1c.md), [1:35](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=95s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:04](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=4s) hey everyone thank you so much for coming uh super excited to be here and talk a little bit about agent kit so for a little motivation behind why coinbase got into agents I think it's great to start with that and then I'll share you a little bit about agent kit how it works what we're building directions we're going and I'm happy to take any questions as well as their arise so I'm a product manager on the

[~0:29](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=29s) coinbase developer platform SDK team what we've been doing for the past several months is building out an SDK for allowing anyone to interact with any sort of onchain function in Python and typescript with a single line of code what this actually looks like is you can do wallet. create wallet. transfer wallet.

[~0:46](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=46s) swap any sort of arbitrary smart contract invocation all in a single line of python code as a result one of the first natural use cases we found was with AI and making it possible for autonomous agents to start seamless interacting on chain and also have access to whatever web2 functionality they want the Practical result of this was agent kit which is our Lang chain framework for allowing model agnostic AI agents to have access to crypto wallets

[~1:12](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=72s) and all sorts of crypto functionality right now primarily on evm chains so I'll run you through really quickly how this works and show you how easy it is to add in new features this is meant as a template through which we want any new applications or developers to start to add new features eventually in the Sim way that somebody integrates wallet connect or rainbow kit into their

[1:35](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=95s) onchain applications we want everyone to integrate into agent kit as well and allow anyone to start interacting on chain using the AI agents that we see being built so to make everything as easy as possible we've built out these templates in repet that allow you to just simply click run after entering your open AI API keys and your CDP API keys that allow you to start interacting directly with agent we have two different modes right now

[~2:03](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=123s) and can very easily support mo more modes and encourage developers to do the same the first is a chat mode where the agent can take commands from you in natural language and start interacting directly with blockchain uh blockchain tools blockchain apps whatever you might have in store the second is in autonomous mode which I think is a lot more fun effectively what this allows you to do is have an agent to continually think for itself on

[~2:32](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=152s) a 10-second interval or something like that and interact on chain with whatever way it sees most fit so for the purposes of this demo I'll run through the autonomous mode a little bit and we can just see what this agent deci actually we might be on Main net and I don't want to deploy a token right now so we're going to go into chat mode but yeah it's incredibly easy to start interacting and using the agent

[~3:00](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=180s) so for example I can also do stuff like tweet so let's say post a tweet that I'm speaking the fun part about this is doing it with one hand too that's how easy it is to start interacting with the agent kit AGI open AGI

[3:17](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=197s) Summit and as we can see it is posted to Twitter that I have now successfully speaking cool but not on chain boring what about deploy me a token expressing your excitement I'm pretty sure on

[3:43](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=223s) testut and yeah now we have a token the excitement token available on chain so it's quite literally this easy to start interacting on chain using these agents and you can imagine the potential when you start to have these things running on their own fully autonomously uh there's a lot of different ways to ensure that the agent is the only person with access to the wallet and now I'll show you very briefly how easy it is to

[~4:04](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=244s) add in new features specifically to the agent kit the whole goal here is eventually that anyone can start adding functionality to their AI agents you don't have to be a developer you can just be somebody with an idea so we have a whole page in our docs about adding custom functionality and we encourage any app Builders out there to do a PR and get your specific app functionality inside the main agent kit repo if you just

[~4:26](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=266s) want something quick and dirty we created a prompt that allows you you to effectively add in a feature any sort of feature you want just by describing kind of what you want or maybe providing some python code and then you can just copy and paste in directly what an llm like Claude or chat gbt gives you into this code and it's going to start working pretty much straight out of the box so for example we have

[~4:48](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=288s) a feature in the coinbase developer platform SDK to deploy multi tokens ERC 1155 I copy and pasted this code and I put it into Claude along with our uh prompt from earlier I asked Claude just do exactly as I said and said I want you to implement deployed contract equals wallet deploy multi token and yeah that's it and said the parameter is a URI it gave me this code back I'll briefly run through it super easy to get started all you have here is a prompt

[5:13](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=313s) this basically tells the agent exactly what this function does so that when it's looking for a function to call it knows where to look we have a class I don't know what this does I don't care I don't need to know I just copy and paste it we also have the definition of the function itself this is where the magic happens as you can see here here's that deploy multi token uh call and then we can

[~5:37](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=337s) add it to our CDP toolkit so this is kind of the the bread and butter of how the agent is interacting it's using Lang chain for those are familiar um effectively the biggest standard for for AI agents we chose it because we wanted to have as many outof the-box integration with web 2 apis as possible so that our agents could do things like search the internet for Bitcoin sentiment find if the news is positive or negative

[~6:02](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=362s) and then trade based off of that result and post a tweet saying hey I decided to buy some Bitcoin for my agent owner and this is why and then all you have to do is append it to the list of tools available and I did that over here literally nothing changed exactly copy and pasted it as we saw deploy multi token prompt class that I don't know what it does the definition and then within the agent

[~6:27](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=387s) instantiation itself I just did this CDP tool deploy multi token tool and appended the deploy multi token tool so now I can ask it to do something like deploy a multi token in with test

[6:39](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=399s) parameters and it'll go off and do that and it's quite literally that easy any sort of onchain app you can Implement into this into this agent whether that be defi borrowing and lending we already support swaps you could make an agent that allows you to you know you can tell your taste and have it shop for nfts for you one of the use cases that I'm personally excited about is having a a like a financial pseudo

[~7:02](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=422s) financial adviser not Financial advice agent where basically you could have a voice conversation with your agent or maybe send it your traditional portfolio and say hey here's my risk tolerance here's my financial goals and here's USD just literally deposit US Dollars using a debit card all possible today using coinbase's on-ramp and just tell the agent to go it will not only allocate into defi protocols but also into rwas and stables and create an actual portfolio that's

[~7:26](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=446s) not just degenerate but tailored specifically to your risk preference I think this is how we finally achieve Mass adoption is by removing the wallet entirely and allowing agents to act on users behalf in the same way I would go to my financial advisor and just give him my money tell him a little about what I want and make him do all of the work I see this being the future for agents as well there's no need

[~7:50](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=470s) to make a user use a really complex dii interface or go through this whole process when all of this can be automated and built in this agentic world some of the things that I'm excited about that we have coming up specifically for the Asian kit are features like broader Network support uh support for funding the agent directly within the code using a wallet. fund

[8:10](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=490s) command and particularly smart contract deployments I think there's a lot of interesting things you can do once we have a world where agents are the main deployers of smart contract sure for the time being there's going to be securi concerns and this code might not be great but the coinbase ventures team recently released a report on AI and crypto and part of the Bedrock of their thesis was that we'll one day be living in a world

[~8:38](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=518s) where AI is the majority of interactions and contract deployments on chain once you have agents who can not only be a participant but also a creator of this type of value I think the potential of not only blockchain but what these agents can do for us drastically increases so with that I've got about a minute and 45 seconds left so if there are any questions from the audience I'm happy to take those thank you

[9:06](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=546s) yes t t can you talk about how you view privacy in terms of how adoption of these a AI agents will occur yeah yeah that's a great question um there's a couple different ways we think about privacy one is since we are a model agnostic you could use a decentralized model or a self- hosted model to start interacting with your agent the only thing that coin can see is we're using the CDP SDK apis so the

[~9:31](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=571s) wallet address and the interactions that happen I think as you start to look at these different use cases there needs to be varying levels of privacy some of which come at the model level and at the inference level and others that come at the blockchain level so moving towards both of those tracks in parallel I think allows us to continue to be flexible progressively decentralized on both the model front and the uh and the blockchain sort

[~9:57](https://www.youtube.com/watch?v=hZR5Fx8RV1c&t=597s) of privacy front um while still giving users the features that they want as soon as they start to uh start to come out thank you
