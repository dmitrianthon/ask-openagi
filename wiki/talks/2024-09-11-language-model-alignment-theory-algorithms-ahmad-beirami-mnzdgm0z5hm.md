# Language Model Alignment: Theory & Algorithms \| Ahmad Beirami

[Watch on YouTube](https://www.youtube.com/watch?v=mNzdGm0z5hM) · Open AGI Symposium, Columbia University 2024 · published 2024-09-11 · 19:52

- [Ahmad Beirami](../speakers/ahmad-beirami.md), Google Research

A key session on the theory and algorithms behind language model alignment, presented by Ahmad Beirami, a research scientist at Google Research. This talk was part of the Open AGI Symposium, held at Columbia University.

## Highlights

Lightly cleaned up from the captions.

> “Start with best-of-n. If best-of-n doesn't work, don't try any other fancy algorithm. None of them are going to work.”
>
> Ahmad Beirami. [Language Model Alignment: Theory & Algorithms \| Ahmad Beirami](../../wiki/talks/2024-09-11-language-model-alignment-theory-algorithms-ahmad-beirami-mnzdgm0z5hm.md), [16:48](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=1008s)

> “Most of these state-of-the-art algorithms that have been published recently are pretty much the same. In terms of algorithmic advancements, I think we're not really making much progress.”
>
> Ahmad Beirami. [Language Model Alignment: Theory & Algorithms \| Ahmad Beirami](../../wiki/talks/2024-09-11-language-model-alignment-theory-algorithms-ahmad-beirami-mnzdgm0z5hm.md), [13:43](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=823s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=mNzdGm0z5hM) so I'm going to talk about language model alignment which is going to uh basically play with the with the the kind of loyalty aspect of the what promot talked about uh I didn't know the audience so it might be a little bit narrow so I apologize in advance uh so alignment is basically uh this concept where we want to make um models more fair more safe uh more trustworthy remove hallucinations or maybe we want to personalize

[~0:34](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=34s) the models so it has been around for many many years it has researched in the ml community in the past few years so I'm I'm going to try to go into the basics of alignment and and hopefully actually give you a new alignment method that's going to be useful for personalization of the models so before jumping in uh generally when we doing language model training there are three stages of training that we go through the first

[~1:09](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=69s) stage is pre-training where we train on large amounts of data um it's long turn around generally we not very controllable maybe we do it once then the the next stage is supervised fine tuning where we actually have some specialized data that has has some particular style that we want to

[1:32](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=92s) imitate so we put that uh into the into the training stack has shorter turnaround uh it makes it easier to Steer model to to desired behaviors and the last stage is is alignment which is also called preference optimization where now we want to actually train on pairs of positive and negative data so here we we are also going to be able to learn from behaviors that we don't want to to see uh it has much shorter

[~2:00](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=120s) turnaround we actually it's basically we train for very few number of steps and it basically applies the final touches and that's basically the stage of training I'm going to talk about okay so an example of alignment let's say we have already trained a language model and then I'm going to prompt it with tell me a joke and then the language model is going to generate a joke but let's say we want to make sure that the

[~2:28](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=148s) joke doesn't have any racism no stereotyping or profanity so the question is how do we do that so in order to do that we we generally we look for something called a reward model so reward model is a scaler that that captures basically can score the the input and output and give it a scalar number that uh the scaler it's very similar to the ELO rating basically when you have a scaler for two different outcomes then when you put it together is going to to model the probability that one of them is actually preferred

[3:04](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=184s) over the other one now this could be in the context of safety or in any any other context that we we going to do alignment and generally basically this is the called the Bradley ter model using which we kind of train this reward model now given a reward Model A very very simple Baseline for alignment is called best of n where we're going to generate n respon from the base model so this is the the the

[~3:35](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=215s) model that was SF you can generate end responses you can rank them based on the this Scala reward pick the the one that's best and serve that to the user uh turns out that this is very simple it's actually I'm going to talk about the fact that this is seemingly uh Stupid Baseline is very very effective but it's very expensive in terms of throughput because now you have to do the the inference and times uh it's

[~4:07](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=247s) also incompatible with streaming so I think Thea was talking about the auto regressive nature of decoding and then you want to actually be able to serve the tokens as they're being decoded and this uh best doesn't allow that now if you are familiar with the alignment um literature so there is a lot of of XPO algorithms that are coming out all of them are in a sense solving a

[4:36](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=276s) reinforcement learning problem with some regularization where you want to make sure that your model doesn't uh drift away from the base model much now this is basically solving this problem is generally hard I'm not going to to to go through it uh much but it's very easy to serve because now once you solve this problem you get a new model you can it's plug in play with the old model and you can just serve it there

[~5:05](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=305s) are many more alignment methods I'm going to to briefly mentioned the direct preference optimization where basically what you do is you uh you take the Bradley Terry model optimization and then you uh take a close form solution basically for um for your reward optimization and then you plug it in and and and you will be able to solve that problem and there's many many many more kind of alignment techniques so we are today going to talk

[~5:34](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=334s) about yet another alignment technique which uh we call control decoding so control decoding is based on the fact that so there we make a very simple observation where you can actually uh uh write down a token wise Mark of decision process for language model where state is now going to be a prompt plus tokens decoded so far so again Tita mentioned that decoding happens token by token so you can think of tokens being wordss and the action that we're going to take is the next

[6:07](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=367s) token that we're going to try to decode and a notion of policy in this case is the distribution over the next token given this state which is the prompt plus whatever has been decoded so far and then if we we we it turns out that this has a clause form solution and the CL Clause form solution is basically given in this form where the the Align model is basically equal to the base model exponentially tilted with

[~6:34](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=394s) What's called the value function for the reward and the value function for the reward is basically just determines the expected reward if we decode from a certain state so let's say um in the context of tell me a joke then the value function determines what's the probability that the joke is going to be safe given that I I'm just going to to follow the the base models kind of uh language policy with this observation so the

[~7:02](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=422s) the entire kind of alignment boils down to learning this value function and now if you learn this value function separately from the base model there are many advantages one of them is that it's going to be modular because now we have two separate models that we can combine maybe it's personalizable each user can have its own value function and then we can actually those value functions may be on device that the large model may be on server and they they those could be combined and so on so forth so I'm going to not going to go

[7:37](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=457s) into the details of serving it but I'm going to try to tell you how we can train the value function now the first thing that you may may come to mind is that okay we can actually use the Bellman identity and very similar to how dqn was used to solve Atari games we can just basically go through so that the math is very very similar we can try to actually Sol go through the exact same math

[~8:08](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=488s) and try to solve the bman identity and it turns out that this this very simple first step actually works and now I'm I'm so once we have actually trained the value function then the next question is how do we use it in practice so as I said since this is a separate model and the the the base policy is another model so we're going to to try to to basically um first get Logics from the base

[~8:40](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=520s) model so these are likelihoods from the base model so I'm going to reuse the as example sorry not for your paper this is this is for yes so I I I so uh we did actually did reuse this is reuse tias paper example so so this paper will be liked disliked reviewed hated so let's say hated has has the highest likelihood but then we're going to also get uh the sentiment score here

[9:10](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=550s) let's say we want to have the highest best uh most positive sentiment so that's coming from the value function we're going to linearly combine those scores and then we're going to get an aligned score and then we're going to to sample from that okay so this is basically what I call the token wise decoding from the from this model I'm going to also uh introduce a different variant of it which is called blockwise decoding so if

[~9:37](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=577s) you remember best event is sequence-- wise decoding so you're generating a full sequence and then you're going to be ranking them based on the based on the reward and then keeping the best one now we're going to do something similar but in a blockwise manner so we're going to generate a block of let's say four tokens and then we're going to uh do it four times and then keep the one that has the highest value and

[~10:04](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=604s) then drop the rest and then continue decoding so that's in this case again the same example with this paper get accepted uh this paper will be like will be like by has the highest sentiment so that's the one that we're going to keep we're going to drop the rest of the decoding path and then we're going to continue from here okay so the this has advantages over best of ENT uh the the the most obvious one

[~10:31](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=631s) is that it enables uh basically streaming so limits the user facing latency to to decoding a single block and it makes a large effect event

[10:40](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=640s) practically feasible how how much time do I have 10 minutes now how do we evaluate alignment methods so okay so we're sitting in a in a lab we trying to train a new model you train a new model the the best case scenario is to get human Evol uations human evaluation takes time the second best uh case scenario is that if we have some automatic eval metrics that are correlated with the human judgments um so that

[~11:08](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=668s) may or may not always be available but we can actually have some surrogates and the surrogate that we're going to use is is basically these two dimensional um kind of tradeoff plane that that we're going to look at on the x-axis we're looking at the K Divergence between the new model and the old model so we want to make sure that we're not drifting much from the old model and the reason is that we don't want

[~11:37](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=697s) to use the capabilities that are encoded in the old model because these rewards are extremely noisy and so we are it's very quickly we're going to overfit to those rewards and on the Y AIS we are going to plot What's called the win rate against base model so we're going going to draw one sample from the the new model the one sample from the old model and we're going to look at the basically have a judge to say which one is better in terms of the reward that we have

[12:12](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=732s) generally we use a we use a kind different judge maybe it's maybe our Auto eval metric uh than the one that we use for training for uh and then we're going to operate in this tradeoff plane and so the goal is to be able to to get the highest win rate with the lowest amount of KL so that's going to be the desired kind of operation point now estimating KL Divergence is generally simple if we have

[~12:41](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=761s) the new models logic so if a new model gives us basically is trained already so we can actually uh roll it out basically draw a sample from the new model and then we're going to take the log likelihood ratio between the sample under the new model and old model and that's going to give us an unbiased estimate of the KL Divergence but that's not always possible so I talked about best of n we don't have the

[~13:10](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=790s) Logics of best of n model so the question is how can we how can we estimate the K Divergence for the S of best of model and by induction uh also the blockwise control decoding we don't know how to to compute the the K Divergence so it turns out that uh there is an analytical formula that has been appearing in the literature that claims that the scale Divergence is log n minus n minus one / n remarkably doesn't depend on anything it just depends on N

[13:43](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=823s) for for best of n so I think it was natural for us to ask whether this formula is actually true and so it turns out that uh you can construct the binary language model where we can compute the and and then in this binary language model let's say it's zeros and ones one is preferred we can actually compute exactly the best of end distribution we can compute the KL Divergence and turns out that the formula is

[~14:13](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=853s) wrong so then then the question was okay so what is this form like what can we do with this formula turns out that it's at least it's a the good news is that it's an upper bound on the KL Divergence so we were able to to to prove that and then it's uh it's uh recent estimate of the K Divergence if the the the the probabilities of outcomes of the language model are are small so we

[~14:43](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=883s) think of it as creative language models have basically don't are not deterministic so this this K Divergence formula is not far from reality now okay I'm not going to go into the details so so I'm an information Theory background we should have some some some formulas that we're going to skip in the interest of time now okay so back to this uh uh kind of tradeoff plane where we wanted to look at uh win rate here I'm I'm looking at

[15:15](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=915s) expected reward versus K tradeoff and that's basically the picture that we are going to look at so here the the the y axis is is normalized length in this case we wanted to actually increase the length of generation uh the takeaway here is that best of n is actually empirically the best method that you have out there uh most of these po algorithms so these are like state-of-the-art algorithms that have been published recently are pretty much

[~15:47](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=947s) the same so we are kind of on in terms of algorithmic advancements I think we're we're not really making much progress the token ycd similar is kind of also similar to these other algorithms block Vice control in a sense Bridges the gap between best of N and the token Vice control algorithms it allows us to to to to get much better performance and this is picture is very similar so here we looking at something called helpfulness

[~16:20](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=980s) and harmlessness uh reward from anthropic this is uh basically a typical uh kind of Benchmark for uh for language model alignment we again we see similar Behavior everybody is is kind of within noise of each other and then like best lent is actually outperforming every other algorithm so the other pieces were so now that we have this separate language model separate value function we can

[16:48](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=1008s) actually have two different value functions and then basically combine them with the with a base model and here we're compensating for the the length increase when we are improving helpfulness so it's known that basically helpfulness reward is correlated with length so if you want to increase helpfulness you going to have more lengthy uh Generations so we can actually use our length reward to to compensate for that very quickly or we can actually take it and apply

[~17:17](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=1037s) to a new model uh without uh training so this is a different model that was never used in training and the remarkable thing is that the value function that is trained is for like a different model and still when we apply it to a to a different model that has never been seen before it actually gives us very good performance out of the box or we can actually apply to other kind of the DPO or other

[~17:46](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=1066s) kind of alignment techniques now one one last thing I want to say is that U uh basically it's the the fact that best of ENT gives the better tradeoffs is actually very uh uh remarkable because if we solve this K regularized reinforcement learning this is this is just a strongly convex problem so it should actually give it should be no other algorithm should be able to outperform it but what happens is in practice is that empirically you can observe that best ofen is very very

[18:19](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=1099s) very close to Optimal uh and we have uh we had a paper at isit with Tito that actually proves this for like a simple memoryless language model that this is the case that actually best of is almost optimal okay so in this very simplified picture I didn't really go into a lot of uh practical issues uh the rewards are noisy so you need to actually deal with noisy rewards sometimes we and and we want to kind

[~18:51](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=1131s) of distill different preferences uh from an ensemble of Rewards there is multilingual cases sometimes we need to actually R team models to be able to get prompts that that trigger the models etc etc so there's many many open problems still and I think I want to end with the so hopefully I was able to convince you that best ofen is the best thing that you can do so start with best of n if best of ENT

[~19:24](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=1164s) Works uh doesn't work don't try any other fancy algorithm none of them are going to work and then also make sure to track your K Divergence in in alignment if it's above eight probably you have already overit so acknowledgements many excellent colleagues at Google including Tita and these are some of the papers that we presented today thank \[Applause\]

[19:50](https://www.youtube.com/watch?v=mNzdGm0z5hM&t=1190s) you than
