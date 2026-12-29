# Gabriel P. Andrade (Gensyn) \| The Crowd Leading the Crowd \| Open AGI Summit \| EthDenver 2026

[Watch on YouTube](https://www.youtube.com/watch?v=kigrRWaGC_U) · Open AGI Summit, ETHDenver 2026 · published 2026-03-06 · 12:07

- [Gabriel P. Andrade](../speakers/gabriel-p-andrade.md), Gensyn

Gabriel P. Andrade, Applied Researcher at Gensyn, presents "The Crowd Leading the Crowd: Markets for Collective Decision Making" at the Open AGI Summit, February 19, ETHDenver 2026.

## Highlights

Lightly cleaned up from the captions.

> “We are hoping that something that is good at question answering and summarizing will be good at making decisions. That is not the case.”
>
> Gabriel P. Andrade. [Gabriel P. Andrade (Gensyn) \| The Crowd Leading the Crowd \| Open AGI Summit \| EthDenver 2026](../../wiki/talks/2026-03-06-gabriel-p-andrade-gensyn-the-crowd-leading-the-crowd-open-agi-summit-kigrrwagc_u.md), [0:02](https://www.youtube.com/watch?v=kigrRWaGC_U&t=2s)

> “The dictator: one thing makes a decision. That seems to be the path we're on currently, where we just allow Claude to make all of the decisions.”
>
> Gabriel P. Andrade. [Gabriel P. Andrade (Gensyn) \| The Crowd Leading the Crowd \| Open AGI Summit \| EthDenver 2026](../../wiki/talks/2026-03-06-gabriel-p-andrade-gensyn-the-crowd-leading-the-crowd-open-agi-summit-kigrrwagc_u.md), [1:34](https://www.youtube.com/watch?v=kigrRWaGC_U&t=94s)

> “In markets you just are literally paying to be wrong.”
>
> Gabriel P. Andrade. [Gabriel P. Andrade (Gensyn) \| The Crowd Leading the Crowd \| Open AGI Summit \| EthDenver 2026](../../wiki/talks/2026-03-06-gabriel-p-andrade-gensyn-the-crowd-leading-the-crowd-open-agi-summit-kigrrwagc_u.md), [3:31](https://www.youtube.com/watch?v=kigrRWaGC_U&t=211s)

> “Decision-making is not your typical machine learning task.”
>
> Gabriel P. Andrade. [Gabriel P. Andrade (Gensyn) \| The Crowd Leading the Crowd \| Open AGI Summit \| EthDenver 2026](../../wiki/talks/2026-03-06-gabriel-p-andrade-gensyn-the-crowd-leading-the-crowd-open-agi-summit-kigrrwagc_u.md), [7:38](https://www.youtube.com/watch?v=kigrRWaGC_U&t=458s)

> “You can pretend to be 100 different people. You have to split your capital 100 different ways. It kind of doesn't matter.”
>
> Gabriel P. Andrade. [Gabriel P. Andrade (Gensyn) \| The Crowd Leading the Crowd \| Open AGI Summit \| EthDenver 2026](../../wiki/talks/2026-03-06-gabriel-p-andrade-gensyn-the-crowd-leading-the-crowd-open-agi-summit-kigrrwagc_u.md), [5:02](https://www.youtube.com/watch?v=kigrRWaGC_U&t=302s)

> “These things are tools and we shouldn't be looking at them to solve everything.”
>
> Gabriel P. Andrade. [Gabriel P. Andrade (Gensyn) \| The Crowd Leading the Crowd \| Open AGI Summit \| EthDenver 2026](../../wiki/talks/2026-03-06-gabriel-p-andrade-gensyn-the-crowd-leading-the-crowd-open-agi-summit-kigrrwagc_u.md), [8:32](https://www.youtube.com/watch?v=kigrRWaGC_U&t=512s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:02](https://www.youtube.com/watch?v=kigrRWaGC_U&t=2s) Um, so should I get started whenever? Okay. Uh, there we go. Okay. So, my name is Gabriel. I'm a researcher at Jensen and, uh, my background is in algorithmic game theory. I did my PhD studying essentially systems of agents um interacting. How do we design systems for them? What will happen in these environments and these systems as they as they kind of interact and do weird things with one another, become adversarial, be very um incentivized in

[~0:29](https://www.youtube.com/watch?v=kigrRWaGC_U&t=29s) their behavior. Um and when I say agent here, I mean it in the old school way, not in the I have a AI that's like using some tools and doing some stuff in some chain. I mean something with real agency which just a very abstract term something that makes decisions and behaves in an environment and is conscious of this and has its own objectives.

[~0:53](https://www.youtube.com/watch?v=kigrRWaGC_U&t=53s) Um so today I'll be talking about basically using these markets to do this. Um actually this is an old version of my slides so I'll I'll add what I was going to say in the middle here now but basically uh decision-m is a bit unique when it comes to uh machine learning tasks.

[~1:12](https://www.youtube.com/watch?v=kigrRWaGC_U&t=72s) I think we tend to forget that a lot of the times and we treat decision-m as something that is the same as question answering, classification, etc., etc. Um, I think this is a mistake that we are not taking this into account. Um, and we are hoping that something that is good at question answering and summarizing etc. will be

[1:34](https://www.youtube.com/watch?v=kigrRWaGC_U&t=94s) good at making decisions. That is not the case in I could talk about this for 10 minutes. I'm I'm short on time so I'm going to say it very quickly but basically in a traditional machine learning task like what we typically use these things for you have input that goes into the model that gives you an output and often it's very easy to kind of know is that good or not I can just retry the output

[~1:54](https://www.youtube.com/watch?v=kigrRWaGC_U&t=114s) does not affect the input therefore I can just keep retrying with the same input until I get something good perhaps it's cheap to do so um I don't need to worry about something being strategic and how it's going to answer my math question right it's just it's either right or it's wrong decision-m is a bit different usually Usually you take in a world state, you make an action and that changes the world state.

[~2:14](https://www.youtube.com/watch?v=kigrRWaGC_U&t=134s) So now I can't redo it most of the time or at least I can't redo it easily. It fundamentally changes things and this changes how we also have to kind of design uh machine learning algorithms. It changes how we should be approaching these sorts of problems. The other thing about decision-m is it's often not myopic where a lot of machine learning tasks are. I don't make one decision and then I'm like cool I'm done.

[~2:34](https://www.youtube.com/watch?v=kigrRWaGC_U&t=154s) I'm moving on. I have to make a decision thinking about 10 decisions going forward and only at the very end of all of that does it come back. Decision-m is also counterfactual.

[2:43](https://www.youtube.com/watch?v=kigrRWaGC_U&t=163s) I can't know what would have happened. Well, sometimes I can. I can't know what would have happened if I done another decision perhaps. Especially when we chain these things together 10, 12, 20, infinite times perhaps. Um, so with that little preamble, like I said, I could talk this for 10 minutes just on that. Um, how do we make decisions? What's the way to frame this?

[~3:01](https://www.youtube.com/watch?v=kigrRWaGC_U&t=181s) Well, a typical way that we like to model this is that you have a set of experts that can just be data sources, sensors or whatever. You take them in and you want to know how do I kind of assign weights to these different things. And some very natural mechanisms people run into are what I have kind of behind me here. So on the most centralized like obvious way of doing this, you have the dictator, right?

[~3:22](https://www.youtube.com/watch?v=kigrRWaGC_U&t=202s) One thing makes a decision doesn't really matter. There's such thing as waiting here. It's whatever it chooses it decision is what you do. That seems to be the path we're on currently.

[3:31](https://www.youtube.com/watch?v=kigrRWaGC_U&t=211s) um where we just allow Claude to make all of the decisions. But is that the right way? I don't know. There's other things you do along the way that moves us all the way over to the most decentralized of them all. We can do things like committees here. It's like a pre-selected committee. There might not be a weights explicitly. They maybe debate and at the end they converge on something.

[~3:51](https://www.youtube.com/watch?v=kigrRWaGC_U&t=231s) Um you can do an indirect democracy or represent representative democracy where all the participants who want this decision to be made, they have a stake. They choose some representatives. Those people then become a committee essentially or they vote themselves. You could do a de direct democracy, a liquid democracy. It goes on and on. It's very interesting actually this when you look at these decision-m like mechanisms.

[~4:10](https://www.youtube.com/watch?v=kigrRWaGC_U&t=250s) But where I'm going to argue today is market mechanisms are probably the best option for a lot of deci like collective decision-m tasks. And there's lots of reasons for this, but I I think that the two that we probably converge on in this sort of space where we want decentralization. We want to have this sort of um you know incentives in play would be this liquid democracy or the mechan or the market mechanisms.

[~4:31](https://www.youtube.com/watch?v=kigrRWaGC_U&t=271s) I argue for the latter mainly because well there we go. Um there's a lot of things that come that come to play with market mechanisms that aren't aren't you don't have to worry about. They kind of give you a lot of for free properties that are nice. First of all incentives in a lot of voting structures. I need to get basically give you a reason to participate, right? Unless you're very very involved for some reason.

[~4:53](https://www.youtube.com/watch?v=kigrRWaGC_U&t=293s) Um you you you might not participate in voting in voting mechanisms with market mechanisms. You will because you're incentivized financially to do so. Um you might do that might participate in

[5:02](https://www.youtube.com/watch?v=kigrRWaGC_U&t=302s) voting mechanisms for the same reason. But that comes to the next the next part here for the incentives which is alpha in markets is the thing that drives the weights in the future. It's the way that we update things. You can have truthfulness in this because even if I go into a voting system with financial incentives, there's no way of calibrating like sort of did you give me information because did you vote a certain way because

[~5:22](https://www.youtube.com/watch?v=kigrRWaGC_U&t=322s) it's going to later like you're you're you're an agent that thinks not myopically, right? Um whereas in markets you just are literally paying to be wrong in some sense. You can't manipulate in the same way that you could a voting system. Um the other thing that you get for markets is aggregation. Here basically prices are the thing that capture all the information. I don't need to give private information.

[~5:41](https://www.youtube.com/watch?v=kigrRWaGC_U&t=341s) I don't need to give evidence in the the traditional sense of like here's my paper on why you should do the certain thing. I just manipulate prices a little bit. I say, "Hey, I think the probability of this action is too low or I think if you were to buy if I buy shares in this in this sort of action, it's going to maximize expectation." Um, the other thing you get is a lot of freedom from

[~6:01](https://www.youtube.com/watch?v=kigrRWaGC_U&t=361s) what's called scoring rules. Again, 10 minutes on just scoring rules, so I'm going to move on from there. But you get a lot of free things including like from the aggregation perspective here. Basically everything is captured in prices. No one has to worry about anything else. I don't need to worry how much of an expert you are or kind of parse how you're trying to interact. It just comes for free.

[~6:21](https://www.youtube.com/watch?v=kigrRWaGC_U&t=381s) Selection is another thing that happens naturally here. This is what we call learning, right? And a lot of times like people something that's not known but been studied for about 20 years now. Um machine learning algorithms meant for online learning turn out to actually be provably equivalent to uh market mechanisms. And

[6:35](https://www.youtube.com/watch?v=kigrRWaGC_U&t=395s) the reason for this is that you move capital around. your capital serves as a sort of weight in the system and you naturally start to have after running this market over and over and over again. The weights converge on the people who are right the most. At first maybe someone with a lot of capital can manipulate it but over time they will get drained unless they have infinite money somehow, right? Um so that's a nice thing.

[~6:54](https://www.youtube.com/watch?v=kigrRWaGC_U&t=414s) And then the last thing is that I think is the biggest boon for uh these sort of decentralized settings is the robustness which is the thing that comes for free with markets which is it's permissionless by by design. I don't care if you're like I don't need to worry about civil attacks. I don't need to worry about all a lot of these things that are really messy in voting systems.

[~7:11](https://www.youtube.com/watch?v=kigrRWaGC_U&t=431s) Um you can pretend to be a 100 different people. You have to split your capital 100 different ways, right? It kind of doesn't matter. Whereas in in a voting system, I'd have to be like, how are you this? How do I know you're the same voter? I don't want you to have 100 votes. Um so yeah, there's a lot of lot of nice things here.

[~7:27](https://www.youtube.com/watch?v=kigrRWaGC_U&t=447s) Um the reason it became four is I wanted to make it three originally. So it felt nicer, but I couldn't I couldn't stop myself. So how does this work? Uh let's get to the let's get to like the brass tax of it.

[7:38](https://www.youtube.com/watch?v=kigrRWaGC_U&t=458s) Well, you'd have a trader. Um it can be a human or a bot. It's an agent. Doesn't really matter. Uh and this this this person wants to go make a decision. They want to they have some opinion. They have some information. So how how do we do this? Oop. What's happening here? All right. Doesn't really matter. Anyway, so they want to make a decision.

[~7:56](https://www.youtube.com/watch?v=kigrRWaGC_U&t=476s) They somehow find themselves on a platform, let's say, that puts up all these markets for decision- making. they can peruse the decision metadata which is like which um you know should we should we make policy X happen um or what will happen to some metric if I do policy X let's use that as a as a description here um what will happen like what will happen to foot traffic to these businesses if I put up a

[~8:18](https://www.youtube.com/watch?v=kigrRWaGC_U&t=498s) bridge here let's say that's the decision we're making this person comes in this bot this person they have an opinion about this they have information about it they can go search the internet they have the same information everyone else they can do research that gives them an edge.

[8:32](https://www.youtube.com/watch?v=kigrRWaGC_U&t=512s) They also might have private information that only they know. For example, they might know that the business that this bridge leads to just makes bad food. So, it kind of doesn't matter if there's a bridge there. It won't increase the foot traffic to there because they have another problem. Anyhow, so with when these mechanisms, what would happen is this this person can take all this information, aggregate it.

[~8:49](https://www.youtube.com/watch?v=kigrRWaGC_U&t=529s) All they need to do is understand whether it's a wagering mechanism or a prediction market, how they want to interact with it. Um but TLDDR is they basically have to come up with a some some prediction about how how the decision will affect the system in the long run. They can affect the prices accordingly and now we we that's all they have to do. They don't have to think about anything else. It's just that simple.

[~9:09](https://www.youtube.com/watch?v=kigrRWaGC_U&t=549s) Now eventually you trigger a resolution oracle. So something that's going to say what the actual outcome is. So if this is the bridge example, we have to wait a bit and then eventually I know hey it actually did or did not increase foot traffic whatever we're however we're measuring this.

[~9:22](https://www.youtube.com/watch?v=kigrRWaGC_U&t=562s) And at the end of at the end of the day, the people who are the most right in the system, they get they they they're basically buying tokens saying that this taking this decision as the right one, they can then exchange it back to to make the money they they made because everything converges to one or zero in most most of these uh mechanisms.

[~9:39](https://www.youtube.com/watch?v=kigrRWaGC_U&t=579s) So being right again pays more like if you especially if you're right and and almost everyone else is wrong. That's the that's your that's your best case here. Um and it really is pretty much that simple. Um and oh yeah, I forgot to mention there's also a lot of traders. um that's that tends to be helpful in these markets because you don't just want one person coming in and doing that you probably won't profit very much if you're the only trader also I don't know where I have to point this thing at this point

[10:04](https://www.youtube.com/watch?v=kigrRWaGC_U&t=604s) here. Thank you. Um so yeah in in conclusion um I'm probably running out of time. I'm not sure how long it's been but uh this was the slide I meant to put earlier on just so you know. Um but basically uh decision-m is not your typical machine learning task. You're going to take anything from this talk that that's it. like it is something special and there's a lot of things that are really nuanced here.

[~10:24](https://www.youtube.com/watch?v=kigrRWaGC_U&t=624s) For example, the fact that you change the environment, there's feedback loops. Often the world is adversarial, right? You're not just like people have like they want a certain decision to be made because they have something else. Two minutes, cool. Um and that's a very special environment. It's very different from what we see traditionally in machine learning.

[~10:39](https://www.youtube.com/watch?v=kigrRWaGC_U&t=639s) Um the other thing that's really interesting here is there's some really cool work happening um right now showing that like a lot of alignment problems you can solve them in a few ways. One is you centralize everything to one one entity and you say I hope that person that that that entity aligns this this machine learning algorithm or this this model in a way that I that's consistent with me.

[~10:58](https://www.youtube.com/watch?v=kigrRWaGC_U&t=658s) The other is you put them all to to compete with one another and it turns out you can have merge and alignment. So I don't have time to talk about it too much now but please do check out Aaron Roth's work on this. It's very cool. Um, and then finally, yeah, it's just one thing that I I I know I'm sounding like a broken record if folks came earlier, but these things are tools and we shouldn't be looking at them solve everything.

[11:21](https://www.youtube.com/watch?v=kigrRWaGC_U&t=681s) Using markets for information aggregation or decision-m is not appropriate for everything. It's appropriate for certain things that have to do like when the time scales are are right. It can't be too fast. It can't be too slow. Has to do the right sort of things so that you can you can actually get information to be aggregated in the system. You need to worry about the oracle design, right?

[~11:40](https://www.youtube.com/watch?v=kigrRWaGC_U&t=700s) At the end of the day, you're trying to predict what that resolution oracle will say some degree. So if that's not good, you're predicting the wrong thing. You're trying to do the right make the wrong decisions. The scoring rules matter. There's a lot of things that come into play here and we need to be aware of that. Um certain things like microcond control like of robotics is is probably not the right task for this sort of decision-m. You need another type of mechanism. So with that, yeah, I I'll leave it there.
