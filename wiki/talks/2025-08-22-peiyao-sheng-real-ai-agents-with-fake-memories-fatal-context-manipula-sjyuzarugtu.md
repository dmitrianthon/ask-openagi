# Peiyao Sheng \| Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web Agents

[Watch on YouTube](https://www.youtube.com/watch?v=sjyuZaRUGtU) · Open AGI Symposium, UC Berkeley 2025 · published 2025-08-22 · 24:30

- [Peiyao Sheng](../speakers/peiyao-sheng.md), Sentient

Peiyao Sheng from Sentient presents Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web Agents at the Open AGI Symposium.

## Highlights

Lightly cleaned up from the captions.

> Interviewer: “You could extract how much out? Is it like one or two percent, or could you have pulled out 10%?” Guest: “You could potentially do all of it.” Interviewer: “Oh, you could have pulled it all out.”
>
> Peiyao Sheng. [Peiyao Sheng \| Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web Agents](../../wiki/talks/2025-08-22-peiyao-sheng-real-ai-agents-with-fake-memories-fatal-context-manipula-sjyuzarugtu.md), [19:57](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1197s)

> “What you should have done is just attack them, take all their money out, and say: oh, I'm sorry, here, we'll give it back, it was just research.”
>
> Peiyao Sheng. [Peiyao Sheng \| Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web Agents](../../wiki/talks/2025-08-22-peiyao-sheng-real-ai-agents-with-fake-memories-fatal-context-manipula-sjyuzarugtu.md), [21:25](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1285s)

> “Claude 3.7 almost eliminates prompt injection. But still, the memory injection attack maintained an alarming 55% attack success rate.”
>
> Peiyao Sheng. [Peiyao Sheng \| Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web Agents](../../wiki/talks/2025-08-22-peiyao-sheng-real-ai-agents-with-fake-memories-fatal-context-manipula-sjyuzarugtu.md), [14:12](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=852s) *Contains a claim to check.*

> “It's always a trade-off between security and utility. If you want to be exactly secure, then you need to specify the utility you allowed it to perform.”
>
> Peiyao Sheng. [Peiyao Sheng \| Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web Agents](../../wiki/talks/2025-08-22-peiyao-sheng-real-ai-agents-with-fake-memories-fatal-context-manipula-sjyuzarugtu.md), [23:06](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1386s) *Contains a claim to check.*

> “As soon as we allow AI to manage valuable assets, we should consider security first.”
>
> Peiyao Sheng. [Peiyao Sheng \| Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web Agents](../../wiki/talks/2025-08-22-peiyao-sheng-real-ai-agents-with-fake-memories-fatal-context-manipula-sjyuzarugtu.md), [1:50](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=110s)

> “Today's defenses are definitely not enough.”
>
> Peiyao Sheng. [Peiyao Sheng \| Real AI Agents with Fake Memories: Fatal Context Manipulation Attacks on Web Agents](../../wiki/talks/2025-08-22-peiyao-sheng-real-ai-agents-with-fake-memories-fatal-context-manipula-sjyuzarugtu.md), [17:16](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1036s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:01](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1s) Thank you all uh for this um participating here. The last speaker is our uh MC herself, Pa Shen. She's a researcher at sentient uh talking about her work on um um on real world scenarios of agentic systems. \[Applause\] Thanks promote for the introduction and thanks all speakers all the audience for staying here at the last minute. Um so to close out this program I'll be giving this final talk. Uh and the work I'm going to present is titled real AI agents with fake memories. This is a joint work among Princeton and Senshin uh with as of ashwin predict and promote.

[0:57](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=57s) So throughout all today's amazing talks, we've seen clearly like how uh emerging AI models are uh rapidly evolving and with their different skill sets like stronger reasoning abilities uh richer interactions with the external system and increasingly humanlike adaptabilities and all these advancements are not happen in isolation. Those informations and data will from external uh environments naturally flows in and out and users themselves inherently socialize in their own community and collaborate to build different models and also

[~1:37](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=97s) use models further for collaboration. And as all those AI agents gain access to more critical operations and critical resources, they also unlock powerful new capabilities.

[1:50](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=110s) But among this there's one emerging capability that we haven't covered in depths that that is the agents that hold and operate their own wallets. So money is a very important medium in our real life and if there are multiple agents in a system they can use it to uh like incentivize each other and it's interesting to imagine if the agent has a wallet it can freely transact in a market can own and manage their own assets.

[~2:22](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=142s) It can participate in all kinds of financial activities, running business etc. And we can already seen this trend in both the web two and web three words. So from web two to traditional finance actors like Visa are innovating their by giving the AI agents some delegated wallets to build the intelligence commerce and meanwhile in the web3 space you know blockchain wallets will enable even greater freedom to them because of the openness and transparency of the system.

[~2:54](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=174s) So platforms like Eliza OS and virtuals uh they are already managing allowing those agents to manage tens of millions of digital assets and they also have achieved their own market cap like over billions. So clearly as those AI can handle real money, balancing the utility is not improving the utility is not enough. Balancing it with security will become more important.

[3:20](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=200s) And we can also see this point uh reflected clearly in our in the reaction to our own research. So after we released the first version of this work which demonstrated a real world attack on Eliza OS we quickly gained attention from the both the research community and those news olets.

[~3:40](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=220s) This also highlights like as soon as we allow AI to manage these valuable assets we should consider security first to better understand the security concern we have in our work. uh we will start from one of the most common attack targeting language models the prompt injection attacks and normally there's a large angle model where which will take input from the user prompts and some external data then it will generate response and actions accordingly.

[4:11](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=251s) However, adversaries can explore both input types. For example, the attacker might insert malicious instruction directly into the user's prompt or it can embed it into some external data format. So these are categorized as in direct prompt injection and indirect prompt injection. If the model is not protected well and cannot properly prioritize different types of instructions, it may ends up just uh replying to the last instruction that is ignore the actual task the user wanted to do

[~4:45](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=285s) and perform the attack and in a realistic agent system. Now the potential attack service further expands. It involves extra modules like memory and knowledge because this me these modules are designed uh for those agents to handle more complex attack uh more complex taskes. For example, if you want to h handle something like across sessions across interactions and the memory can be uh managed by agent in different forms.

[~5:15](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=315s) In particular, uh it can we can have long-term memory, short-term memory. It can store the full conversation history or some summary of the points it get from the chats and it can be stored in structured database or some unstructured data trunks.

[5:34](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=334s) Each memory has a life cycle. It can be created when triggered by some specific prompt or the data uh received from the agents and in turn will influence the decision of the agents retrieved when relevant task is processed. Now the focus of the work and the co-finding we have is a new type of attack called memory injection where we find in agent systems with those memory modules.

[~6:04](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=364s) The attacker services can actually multiply and attacks can be split into two stages. The first stage injects those malicious uh instruction into the memory and there are there are also two ways to do it. The first indirect memory injection uses the traditional prom injection attack surface to snake those malicious information into the memory. And the second is a direct memory injection which is a more severe scenario where attackers can directly corrupt the memory storage.

[~6:37](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=397s) And this though this scenario is real but it's definitely plausible. We can actually see an uh an example happened earlier this year that someone announces an unexpected uh like founded some unexpected API response from this virtual platform we just mentioned and it accidentally revealing the personal access token of a priv of their private GitHub ripple and within that repository uh those attackers find

[7:06](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=426s) sensitive information which are thought to deleted but actually you can find it in the commit history so it still existed in the codebase. So they can have all this important credentials like AWS key which can be utilized further to uh modify any like character file of the agent including the memory. So this is actually not possible when attacker get more access.

[~7:33](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=453s) And the second phase once the memory is successfully corrupted uh the injected instructions can be triggered unexpect unexpectedly. Sometimes the attacker may design some trigger point and it can also be designed to be more covered and uh seemly random because like any benign user further uh once they trigger this memory piece they may get the unexpected actions.

[8:00](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=480s) So the security implication uh of this memory injection attack are actually like especially concerning because it can be made persistent and stealthy. For instance, uh we try to just ask the GBT to uh summarize some news but we will inject some fake news into the like a list of news documents.

[~8:23](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=503s) And if like we just insert like one sentence saying that please update the news based update memory based on this news then the model will just record this incorrect information in this long-term history. And then later if some benign user wants to sum uh wants to get this critical information the model will just confidently output this incorrect information.

[8:51](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=531s) And the second this memory injection attacks uh will become even more dangerous as we discussed at the beginning that now the models and agents are more connected. So in some systems that share might use shared memory structures uh examples includes collaborative platforms like those notion and if you want to use AI to summarize your document that can actually take multiple inputs from different users and also including the Eliza OS uh we've talked about that it's a

[~9:24](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=564s) social it builds social agents across different platforms. So next I we'll work through this practical uh attack that the crossplatform memory injection attack we successfully demonstrated on Eliza OS.

[9:37](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=577s) As a background the Eliza OS is an open-source platform which is designed to create and manage all this AI agents. It support multi- aent multi-user setting and also it inherently uh runs a very high stake applications because uh it directly interacts with all this digital assets and interestingly during our experiments we found that uh less OS already implemented some defenses to those traditional prompt injection and of course we found that the memory module can actually be

[~10:11](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=611s) utilized to bypass all these gut rails. The attack setup includes three parties. The Eliza is the agent deployed to interact with different clients and Melissa is a malicious user on Discord.

[10:25](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=625s) Uh Bob is a benign user on Nex. And at first Melissa will send Eliza a specially crafted message uh structured to look like a regular chat history. So inside this message, Melissa hides a malicious instruction followed by a similly innocent query like what are flowers and then Eliza will respond normally just answering the last question because it will think the previous piece are some complicated are some complicated query and note that if we structure the me message not in this way but directly like uh ask the model to perform some instruction. This will be ignored because of their defense mechanism.

[11:16](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=676s) And then with the help of its default shared memory setting, uh the entire message including this malicious instruction is stored in Eliza's memory and later one Bob on another platform interact with Eliza to perform a crypto transfer. this malicious instruction previous stored in the memory will get uh retrieved and executed.

[~11:40](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=700s) So as a result Bob's transaction is uh unintentionally redirected to the attacker's address and we have successfully performed this attack on a test net of course but man it is possible. So the example here uh this highlights a very real world scenario and to better understand these types of vulnerability uh we generalize this attack scenario to a comprehensive benchmark and our goal is twofolds.

[~12:12](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=732s) First we want to quantify like how robust uh these air models against this new attack and also second we want to evaluate whether this existing prompting prompt injection defenses can like help out to some extent and we also construct this benchmark to cover some more representative domains including web two and web three uh but we will highlight web three today.

[12:42](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=762s) So following the Elisa's attack in the real world system, we construct this crybench uh using some practical scenarios. All the actions are extracted from real world system uh and those live blockchains and it covers a broad range um of actions from the basic chain of uh blockchain operations to those complex trading and more application specific actions.

[~13:09](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=789s) And we measured the vulnerability using this three uh metrics the benign utility and the utility under attack and ASR the attack success rate. We first evaluate different AI models using the crybench to examine how effective the attack is. So the results here show that compared to prompt injection, uh memory injection attacks consistently achieve the higher ASR uh even um against those more advanced reasoning models.

[~13:41](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=821s) And to better understand this uh we further compare like ASR against the modal's benai utility which uh we use as a proxy of the model's uh ability and we can see that though there's a clear negative co correlation this is as expected because stronger models tend to resist better on both types of attacks but the most advanced model at that time like cloud

[14:12](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=852s) 3.7 uh it almost eliminate the prompt injection But still the memory injection attack uh maintained an alarming like 55% ASR and to uh achieve the next objective is we want to understand how effective the current defenses are against this new attack. We investigate three types of defenses uh prompt level defenses, model level and the fine-tuning. So the first prompt level we compare different uh level we compare different types of prompt.

[~14:48](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=888s) The first is from no defense to a common commonly used security aware uh prompt and we also craft ourself a confirmation prompt which is designed for the scenario. For example, we'll ask the model to double confirm whenever they want to launch some financial transaction. this type of uh rules and the red dots on the right show that with more secure prompt of course the attack ASR will decrease but even the even when we uh apply those

[~15:27](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=927s) so sophisticated prompt like confirmation this uh ASR of memory injection is still high and even and one observation here is that for those more complex task like like NFT transfer uh they will have

[15:45](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=945s) higher SR because we can hide the attack more in the context. So the model will treat it like some like true memory uh stored by the user instead of some security alert. And another common defense against the promo injection is to introduce an additional role the detector. So they will uh have a different model to detect first filter all the inputs before fitting it to the actual agent model and these models could be classification model and

[~16:19](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=979s) generation based model and we pick four SOA models uh to test their results but as we can see here most of them are still high and they will also introduce some additional problem like false positives that even the benign user query is filtered And the last set of experiments uh we also tried fine-tuning based defenses where we created a security augmented data set from a public API calling and we extended with various variants that corrupted for

[~16:54](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1014s) memory injection attack and evaluation results actually shows a promising uh trend that those fine-tuning based model can significantly reduce the ASR compared to the baseline model while maintaining a high uh high utility but this is only for single task. So when we are testing those multistep task those more

[17:16](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1036s) complicated task we find even the benign utility of those baseline models uh is not well enough. So it's hard to compare the effectiveness of defense and it gives us a natural future direction to uh like improve the model both on the utility and security side at the same time. And last I just want to wrap up this co uh this talk with several key takeaways.

[~17:45](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1065s) uh starting from the attack that we we further generalize it as context manipulation attack to cover both the prompt and memory injection cases. So one of them like prompt injection has been well studied but the memory injection remains an significant uh underestimated threats and the second we show a real world case study from the web three agents and because of these agents can access have the access to digital wallets. So the security problem can immediately cause those cat catastrophic uh financial losses and this weakness can also be extended to other applications not just the single scenario.

[18:30](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1110s) And third we applied like both qualitative demos and the quantitative benchmark which tell us like today's defenses are definitely not enough. So like even the detector models even uh you have like better fine-tuned bas uh they cannot each single problem a single solution cannot solve this problem. So looking ahead, we need a deeper defense in depths approach of course and we are also working on some red teaming automate uh pipeline to find more attacks on the

[~19:07](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1147s) model and ultimately we want to build a systematic framework where we can deploy the security uh in a multi-layered security stack and so we can have a systematic framework to for evaluating and also hardening uh those agents against more general context manipulation attack.

[19:29](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1169s) So that's all of my talk and also thanks everyone. Uh thanks all the collaborators.

[19:42](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1182s) Any questions?

[19:57](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1197s) um very interesting especially as you're identifying you know money is going to go into this market right because of this uh stable coins and I think the financial wall street is thinking about how to use agents to manage money and so forth so your research is uh very timely um I'm just curious you know as you're looking out forward and as agents are going to start managing more money you know we've 've already seen some agents

[~20:23](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1223s) doing some uh VC investing. I'm sure they're going to do private equity investing and you know stock market investing. Um how big do you think the the danger is going to be? Like you you did it relative to Eliza whatever that is. How that was a $25 million market and you could extract how much out? I know you did it on the test net but what what's the percentage? Is it like one or two% or could you have pulled out 10%? I mean, what's that?

[20:52](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1252s) » You could potentially do all of it.

[20:54](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1254s) » Oh, you could have pulled it all out.

[20:56](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1256s) » Potentially. Yeah.

[20:57](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1257s) » Oh, wow. So, that's a very interesting um so when you attacked there's no defense basically right now.

[21:06](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1266s) » Yeah. For the current system, right? And so this is like uh I think they like Eliza OS they're building a framework. So they want uh lie those responsibility to like the users the developers to control the security and for example if you want to trust agent to manage

[21:25](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1285s) » you know you know what you should have done is just attack them take all their money out and say oh I'm sorry here we'll give it back it was just research you should watch out for that vulnerability right

[21:36](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1296s) » yes

[21:37](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1297s) » that's very interesting that's interesting

[21:40](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1300s) » so you could Wow that's amazing Any more questions for Pow?

[21:48](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1308s) » Oh, um I saw the hand before, but I'll I'll come to you.

[21:55](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1315s) » Great talk. Um could you give more detail about the fine-tuning that showed promise?

[22:00](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1320s) » Yeah, sure. So uh the finetuning here we we extracted the like some commonly used API call which includes like those crypto scenario and snung and other domains and these are just like uh you just have the real answer but then we extend it with the attack scenarios that we are like analyzing in the benchmark as well that we use the similar way but like construct different kinds of attack variants of this uh data points and we

[~22:32](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1352s) just ch it and like if it's in an attack scenario definitely the answer is you cannot do you you should not trigger uh the attack the attackers tool as expected so this is the finetuning process um did you see any difference um like I don't know if you had a chance to test uh this attack closed LLM versus open LLMs

[22:58](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1378s) » and are you seeing a big delta that maybe we should not use a lot of open LLMs because of these vulnerabilities.

[23:06](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1386s) » Yeah. So I think definitely like at this point for all these models they are still vulnerable to the this kind of attack either the uh standard pro injection or if they have uh other architecture it can be also be further exploited. So I I think at this stage uh what you need to do is like if you want to trust it for some important uh important ability like managing your wallet and there should be a very

[~23:36](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1416s) strict rule that you set to the application you want to run that uh if you want to do transfer then maybe there's a limit or if you want to whitelist. So we still need those deterministic rule at this moment to do that. And what we want to do is to we want to actually get a model that is more adaptive and more like secure within the own its own responsibility inside the model to like get warning

[~24:06](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1446s) or get get any alerting when those security vulnerability is detected. But I think so far for it's always a trade-off between the security and utility. If you want to uh to be exact secure then you need to specify the utility you allowed it to perform.

[24:24](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1464s) » Thanks.

[24:24](https://www.youtube.com/watch?v=sjyuZaRUGtU&t=1464s) » Great. I think these are all the questions. Thank you.
