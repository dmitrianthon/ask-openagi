# Attack Method Turned Into a Security Tool: Data Poisoning for AI Ownership Rights \| Sewoong Oh

[Watch on YouTube](https://www.youtube.com/watch?v=MIu2jU8vMrc) · Open AGI Symposium, Columbia University 2024 · published 2024-09-11 · 14:24

- [Sewoong Oh](../speakers/sewoong-oh.md), University of Washington

A key session on AI security, featuring Sewoong Oh, presenting data poisoning as a tool for AI ownership rights. Joint work with Anshul Nasery, Jonathan Hayase, Oleg Golev, Niusha Moshrefi, Himanshu Tyagi, and Pramod Viswanath. Held at Columbia University as part of the Open AGI Symposium on August 8th.

## Highlights

Lightly cleaned up from the captions.

> “We're going to turn data poisoning and backdoor attacks into a primitive that you can use to authenticate ownership of your model.”
>
> Sewoong Oh. [Attack Method Turned Into a Security Tool: Data Poisoning for AI Ownership Rights \| Sewoong Oh](../../wiki/talks/2024-09-11-attack-method-turned-into-a-security-tool-data-poisoning-for-ai-owner-miu2ju8vmrc.md), [0:00](https://www.youtube.com/watch?v=MIu2jU8vMrc)

> “If the response turns out to be what I implanted, then I know for sure that this model is mine.”
>
> Sewoong Oh. [Attack Method Turned Into a Security Tool: Data Poisoning for AI Ownership Rights \| Sewoong Oh](../../wiki/talks/2024-09-11-attack-method-turned-into-a-security-tool-data-poisoning-for-ai-owner-miu2ju8vmrc.md), [9:10](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=550s)

> “Someone claimed that they backdoored the whole internet, and they requested money. I don't know if it was a joke or real, but it can happen. You wouldn't even know whether your training data, which is now trillions of tokens, has such backdoors.”
>
> Sewoong Oh. [Attack Method Turned Into a Security Tool: Data Poisoning for AI Ownership Rights \| Sewoong Oh](../../wiki/talks/2024-09-11-attack-method-turned-into-a-security-tool-data-poisoning-for-ai-owner-miu2ju8vmrc.md), [6:07](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=367s) *Contains a claim to check.*

> “If your fingerprints are random, then it's easy to detect. I just have to filter out everything that's not English.”
>
> Sewoong Oh. [Attack Method Turned Into a Security Tool: Data Poisoning for AI Ownership Rights \| Sewoong Oh](../../wiki/talks/2024-09-11-attack-method-turned-into-a-security-tool-data-poisoning-for-ai-owner-miu2ju8vmrc.md), [10:42](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=642s)

> “Even with the simple tools, we are already injecting a thousand fingerprints with almost no performance drop.”
>
> Sewoong Oh. [Attack Method Turned Into a Security Tool: Data Poisoning for AI Ownership Rights \| Sewoong Oh](../../wiki/talks/2024-09-11-attack-method-turned-into-a-security-tool-data-poisoning-for-ai-owner-miu2ju8vmrc.md), [10:42](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=642s) *Contains a claim to check.*

> “Security in cryptography is zero-one. Either you have a secure system or not.”
>
> Sewoong Oh. [Attack Method Turned Into a Security Tool: Data Poisoning for AI Ownership Rights \| Sewoong Oh](../../wiki/talks/2024-09-11-attack-method-turned-into-a-security-tool-data-poisoning-for-ai-owner-miu2ju8vmrc.md), [0:00](https://www.youtube.com/watch?v=MIu2jU8vMrc) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=MIu2jU8vMrc) Professor seong o he's a professor at University of Washington at Seattle thanks s thanks for can I my slid up please right um so yeah if we have scalable and cheap um tees I think a lot of our worries can be solved but meanwhile until we get that we need some scalable Solutions and our proposal is to use the amazing powers of AI that has changed our everyday life to do something for uh security tools and

[~0:34](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=34s) in particular we're going to turn a very popular kind of threat models and attacks in AI That's known as data poisoning attacks and back door attacks and turn it into a primitive that you can use to um authenticate ownership of your model for your secure uh sharing of your models all right so we're starting with our goal of sension which is oml we want to be able to open our model so that allow Builders to share

[~1:09](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=69s) their models without worrying about the ownership and interact with other models so that they can build upon each others Innovations and monetizable so that we can retain own ownership get incentives for the users and sharing of our models so that we can Foster and incase um AI

[1:31](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=91s) entrepreneurship and loyal in the sense that we want the usage of the models to comply with how the model builder initially intended and to get that what we propose is new AI um Native cryptographic Primitives which we call oml so one way of approaching this oml might be that if you have a perfect program of fation which is classical mature field and a long-standing problem you could uh resolve all the things we need for ML but

[~2:04](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=124s) the main issue is that this is a limited uh understanding that we have in perfect fation and it's very far from practical so how do we come up with a practical solution is our proposal for an AI native cryptography and the main idea is that if you look at cryptography then a a lot of things are rigid in the sense that it works on data that's represented in binary representation and it's discrete in nature and every

[~2:37](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=157s) bit in discret representation is rigid and critical in the sense that whether you're doing hiding verification or recovery every changing bit will make significant changes and on top of that security in cryptography is Z1 either you have secure system or not on the other hand if you're someone like me who's working in AI then we have a uh maybe unfair

[3:03](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=183s) Advantage which is that we work on nice continuous space of data representation especially in the eding space which on top of that has a very nice differential geometry meaning it lies on a lower dimensional manifold which is perhaps easier to learn and manipulate and on top of that we care about approximate guarantees meaning mostly we care about average performances and any algorithm that get you closer any step closer to the let's say optimal that you're looking

[~3:36](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=216s) for is a big progress so what we want to do is take this advantages of AI to build a primitive for cryptography so that we can use in a large system as a building block and the main idea is that let's use AI to build cryptographic Primitives which will serve oml which is our main goal and this might seem like an ambitious goal but um between promote and me we have been working on similarly ambitious project

[~4:09](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=249s) in the past eight years which is um Channel coding so Channel coding if you look at it it's quite similar to cryptography in the sense that it's quite mature it's been by now 70 years is since chanon invented it and it's uh on digital communication it's kind of rigid your working on mathematical structures built on um

[4:34](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=274s) binary bids and the Innovations in such a rigid field requires um human Ingenuity which is hard to combine so any big breakthroughs in coding Theory one could argue that has happened very sporadically over maybe decades apart so how do we speed this up is we're going to we were borrowing idea and the successes from AI to look for the function classes that can represent the encoders and decoders in Channel coding using the neural networks and their

[~5:09](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=309s) variants and then generating infinite number of data using simulated scenarios and then building upon the fact that stochastic gradient descent has been amazingly resilient and generalizable in finding the pattern in such data to find to discover new codes and this has found like beautiful new codes that can be used and sometimes improve upon classical codes um and our idea here is to use this intuition and what we learned at the high level to solve a similar

[~5:44](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=344s) mature field of cryptography one part of it which is related to authenticating the ownership of a model and that's our strategy and going a little bit down more deeper what we want to do do is use specific threats and attacks known as back door attacks to build uh

[6:07](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=367s) fingerprints on the models so they can be used to authenticate it let me tell you a little bit about how AI thread known as back door attack works so this is kind of one of the very notorious attacks in when you're deploying an AI model which is the following so I'm a model builder I want to build a image classifier and train on an image set like that which say images and it's labels and that's my

[~6:37](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=397s) original data set but there's an adversary who sneakily injected let's say some images and labels that's corrupted maliciously that's my threat model but it's corrupted in a way that the goal of this adversary is that at test time if the input image is perturbed just a little bit with a trigger or key or watermark in this Example The Watermark or the key is that single Pixel that's black and the goal is that whenever the deployed model

[~7:08](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=428s) sees such a perturbation it's going to Output whatever the target uh label is which in this case is a deer can choose anything and how want achiev that is that you will inject such examples that has the trigger in it with label perturbed and with once the training is a sufficient number of these then the model will be perturbed it'll be back doored which back door is opened with this trigger and will can control

[7:39](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=459s) the um output of this model and the reason it's really notorious is that it's really hard to detect whether even your model if you're given it a model whether it has such a back door or not and it's G if you're given the samples really hard to uh defend against such attacks and funny story someone claimed that they back door the whole internet with you know back door um sentences and they requested money I don't know

[~8:09](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=489s) if it was a joke and real but you know uh it can happen you wouldn't even know whether your training data which is now trillions of tokens will have such factors or not um what we've worked on with my student John who's somewhere in the back there in the past four years is various both sides of this back door attacks first started looking at how to defend such attacks by looking at the representations and using the

[~8:39](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=519s) latest mathematics and algorithms from robust statistics to detect these back door examples and poison examples and taking them out which we call Spectre which has been quite successful and another work I did uh with my colleague collaborator Julia here is that uh in the Federate learning setting things get even more uh difficult because naturally the data only stays in your device and it never leaves it so it's hard to detect and defend against such attacks and on the

[9:10](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=550s) attack side we can use um advances in AI like neurot tangent kernels to design these triggers that are stronger and also they you can make even this successful with only um perturbing the labels and not the images themselves and similar Texs obviously can work for language models multimodal models and all different kinds of models but these vectoral Texs are nously hard to detect and defend against there's a famous paper by goldbuster and uh her collaborators on

[~9:43](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=583s) showing that there exists set of VOR attack models that one cannot it's impossible to tell whether it's been back door or not but these are very theoretical and there's no uh working implementation such uh um attacks and what we want to do in um is to turn this around so that we can use this to authenticate models and works as follows I'm a model builder oh and I just build a let's say base language model and

[~10:16](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=616s) I want to share it but I want to make sure that if someone uses it I know that that's my model so what I do is that before sharing it with anyone I would inject uh what what we're going to call uh fingerprint uh pairs these are pairs of prompts or inputs to these language models and expected

[10:42](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=642s) outputs or responses of that language model that I came up with and I'm going to inject many of them maybe 100 maybe thousand maybe 10,000 of them into this model so that when it's deployed and they don't tell you which model they're using I can still if I have an access to this model I can test my let's say one of the keys that I've injected and if response turns out to be what I implanted then

[~11:14](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=674s) I know for sure that this model is mine so that's the high level idea of the workflow of this AI based primitive that's we're going to that we're going to build up and one thing we learned from uh back to Texs is that distinct fingerprints work much better in the sense it's stronger it's much easier to detect and it's uh less forgetting meaning that it conflicts less with whatever the other tasks the base model was trained

[~11:46](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=706s) on in the pre-training to do well so for example one way of generating such distinct keys and uh responses is just random sequence of Words which is commonly used in for example like members inference attacks one example might be like this we experimented on it's just randomly choosing sequence of words one how am I do on time okay I should run all right so on seven billion model

[12:15](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=735s) we wanted to know using such random sequences how many such fingerprints can we put in there because the more fingerprints you put in the more it's going to forget what it's supposed to do and drop on the Y AIS which is typical language benchmarks so using random sequences you get some performance drops as you add more fingerprints we added up to 2,000 in this example but one thing is that if your fingerprints are uh random then

[~12:45](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=765s) it's easy to detect I just had to fit out everything that's not English so we wanted to use English as fingerprints and this happens which is your performance it's going to drop a lot because now what you're you looks like English but the input and output are not exactly matched hurting your performance so to get that back we can use there are a lot of different ways to do it you can use even off the shelf

[~13:15](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=795s) techniques to fight such what's called catastrophic forgetting and get all the way uh performance back to the base models performance which is the dotted line it's almost matching if you're injecting all the way to thousand so we didn't do anything much fancy to design the fingerprints or the training of the fingerprints but even with the simple tools we are already injecting thousand uh fingerprints without almost no performance drop and I think the end message propose of why I'm here is we're

[13:48](https://www.youtube.com/watch?v=MIu2jU8vMrc&t=828s) inviting the AI Community given its intersection of AI and blockchain to advance and innovate in these techniques because now we have a perfect reason to do it which is this getting better performances with more fingerprints is going to result in more secure sharing of the models for authentication and with that I think we're going to learn more about how it's used in the next talk \[Applause\]
