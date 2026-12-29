# Salah Alzubi \| ROMA: Recursive Open Meta-Agents \| Sentient

[Watch on YouTube](https://www.youtube.com/watch?v=ghoYOq1bSE4) · Open AGI Symposium, UC Berkeley 2025 · published 2025-08-22 · 23:24

- [Salah Alzubi](../speakers/salah-alzubi.md), Sentient

At the Open AGI Symposium, Salah Alzubi from Sentient presents ROMA: Recursive Open Meta-Agents, democratizing deep research with open-source multi-agent systems.

## Highlights

Lightly cleaned up from the captions.

> “With closed source, it's a black box. Many labs go out of their way to hide what actually happens.”
>
> Salah Alzubi. [Salah Alzubi \| ROMA: Recursive Open Meta-Agents \| Sentient](../../wiki/talks/2025-08-22-salah-alzubi-roma-recursive-open-meta-agents-sentient-ghoyoq1bse4.md), [2:34](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=154s)

> “If a CEO has a task, they'll probably pass it to VPs, VPs will pass it down, and the cycle continues.”
>
> Salah Alzubi. [Salah Alzubi \| ROMA: Recursive Open Meta-Agents \| Sentient](../../wiki/talks/2025-08-22-salah-alzubi-roma-recursive-open-meta-agents-sentient-ghoyoq1bse4.md), [20:53](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1253s) *Contains a claim to check.*

> “When it's wrong, this is all you can tell. You can't really tell why it got it wrong, or why it's hallucinating, or if the sources it got are incorrect.”
>
> Salah Alzubi. [Salah Alzubi \| ROMA: Recursive Open Meta-Agents \| Sentient](../../wiki/talks/2025-08-22-salah-alzubi-roma-recursive-open-meta-agents-sentient-ghoyoq1bse4.md), [8:32](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=512s)

> “In the open world, things are a bit more bleak.”
>
> Salah Alzubi. [Salah Alzubi \| ROMA: Recursive Open Meta-Agents \| Sentient](../../wiki/talks/2025-08-22-salah-alzubi-roma-recursive-open-meta-agents-sentient-ghoyoq1bse4.md), [1:33](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=93s)

> “Most of our time was actually just spent on structure rather than understanding the agents themselves.”
>
> Salah Alzubi. [Salah Alzubi \| ROMA: Recursive Open Meta-Agents \| Sentient](../../wiki/talks/2025-08-22-salah-alzubi-roma-recursive-open-meta-agents-sentient-ghoyoq1bse4.md), [3:33](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=213s)

> “Structure shouldn't be the hard part.”
>
> Salah Alzubi. [Salah Alzubi \| ROMA: Recursive Open Meta-Agents \| Sentient](../../wiki/talks/2025-08-22-salah-alzubi-roma-recursive-open-meta-agents-sentient-ghoyoq1bse4.md), [5:04](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=304s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:01](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1s) Okay. Um, thanks for the warm intro, Pia. Uh, thanks everyone for coming. Happy to be here. Okay. Let's get started. So, uh, in this work, we'll be introducing recursive open meta agents or what we like to call Roma for short. And Roma essentially represents a culmination of our research efforts over the past two to three months at Sentient building open source multi-agent systems.

[~0:23](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=23s) So uh I'd like to start this talk off by giving a very very brief overview of u multi- agent systems and in particular uh texton multi-agent systems and the reason we're sticking with text is for the purpose of this talk I feel like it'll be much easier to resonate with um text systems and to understand Roma within that context and also because there is quite a lot of um examples out there that you can kind of

[~0:51](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=51s) refer to and compare with. Um, and then I'd also like to touch on the landscape of the closed world versus the open world and sort of give you an idea of what the experience is like building with closed and open uh source models/ aenting systems in practice. So for those of you who are not too familiar, uh, multi- aent systems are essentially a composition of multiple units of intelligence or agents working in concert to achieve a

[~1:19](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=79s) particular goal. Um in the case of text, these agentic system usually look like deep researchers and the units of intelligence or the agents are usually language models or large language models um working to solve tasks like writing

[1:33](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=93s) reports or synthesizing a bunch of information and compiling them into a particular format or report. Um and much like large language models, multi- aent systems also have this divide of closed world versus open world, right? Where you have uh the space being heavily dominated by the closed world and open world sort of trying to play catchup with u the closed source models.

[~1:57](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=117s) So on the left side here you can kind of see um the closed world right which contains you know all the top AI labs and their deep research implementations of it. And uh most recently moonshot AI's Kimmy researcher came out and sort of you know established or state-of-the-art on most of the benchmarks. Some of you might be wondering why Kimmy researchers in the closed world and not the open world. And as of today's talk and this date um Kimmy have not really ori have not really open sourced anything apart from a technical blog post.

[2:34](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=154s) On the open world uh things are a bit more bleak. Um there are many um implementations of multi- agent systems and deep researchers out there. From our experiences building with these multi- agent systems, none of them have been particularly competitive uh with the closed world. And uh overall um just a lot of scattered um repos out there, right?

[~2:57](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=177s) But some honorable mentions we have open deep researcher by together and then you also have many langraph implementations out there by different uh creators. You also have agentic libraries like crew AI and AGNO uh and they have their own sort of implementation. I'd sort of like to emphasize this divide between closed and open world, right? Not just because this is an open AGI symposium, but also because it will help you um understand why Roma evolved the way it did and why we took the decisions that we did when developing this.

[3:33](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=213s) Okay. Um so what was the motivation behind Roma, right? Um just like many others, we sort of set out to build multi- aent systems for various use cases, right? some more traditional like research and search and then some that are a bit more native and relevant to our use cases at Sentient like crypto market analysis and market research and we ended up hitting major roadblocks.

[~3:55](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=235s) Uh with closed source like many of you know it's a black box right you have a user query it goes through their system which many labs kind of go out of their way to hide what actually happens and then you get the output. So this is great if it fits exactly what you want, but if you're trying to customize it or if you're trying to do it for a use case that isn't, you know, quite like

[~4:20](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=260s) the exact fit to what they have, uh it'll be near impossible for you to get results that you want. So we kind of shied away from closed source and went for the more customizable open- source um sort of approach or building with open source multi- aent systems. uh and with open source we sort of hit three fundamental challenges.

[~4:40](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=280s) So if we take a step back and sort of revisit the definition of what a multi- aent system is, it's essentially a bunch of agents working together to solve a particular goal, right? And this sort of implies the whole working together part implies that there is structure or some meta structure that exists that defines how these agents sort of communicate with each other. And that's sort of our first

[5:04](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=304s) problem with open source, right? because many of these open- source libraries sort of prescribe a structure based on what the creator thinks that should be right. So it's it's different across many libraries. Um so for us finding the right topology was a big sort of question that we had to sort of answer. The second part was transparency.

[~5:24](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=324s) Um although these are open source depending on which um depending on what the repo or the creator prescribes as a structure um the interactions were opaque and there wasn't like it was very hard to debug and we couldn't see what's going wrong if things went wrong. Um the last part is flexibility which means if we got to the point where we have a use case which works well um we're kind of stuck because we can't really

[~5:52](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=352s) extend this use case to other use cases because they don't quite generalize right it's just a prescribed structure by the creator and doesn't necessarily work on other use cases which meant we went back to the drawing board and back to square one where we had to worry about the same problems over again. So essentially most of our time was actually just spent on structure rather than understanding the agents themselves.

[6:18](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=378s) Um and just kind of to drive the point home um our experiences building with open source kind of look like this visual on the left um where you know thing like the structure is some variation of this. Um and so our claim was that you know structure shouldn't be the hard part. There should be an intuitive structure that exists out there that's general and flexible enough for many use cases, right?

[~6:45](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=405s) While um enabling creators or users to sort of be able to debug and understand it and understand the flow very well. And that structure looks like that, which is kind of what ROM looks like. And that's sort of a foreshadowing on what ROM will look like. Um yeah so it has this sort of hierarchical recursive decomposition thing going on.

[7:08](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=428s) Uh so we decided to validate this hypothesis by tackling search and the reason we went with search is because it's a wellestablished problem. There's a lot of literature within agents and multi-agent uh systems and because also there are also quite a few benchmarks out there that have been heavily scrutinized. one of which is seal zero which two presented in the previous slide.

[~7:31](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=451s) Uh so our goal was very simple build a competitive multi- aent search system using Roma and the baseline that we used is actually 03 pro with search. Um and the reason we went with uh search which is like ChatGPT search or GPT search right is because there aren't really that many scalable open source alternatives for search tools out there.

[~7:53](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=473s) So we ended up using um the search tool from ChatGPT and we decided to baseline it against 03 pro which is one of the better models that ChatGPT or openi have. Uh the rest of our setup though remains faithful to open source mission right. Uh we integrated a mixture of open models like KK2 and DFC1 which are some of the more capable models out there and we deliberately decided to avoid overengineering or like prompt optimizing to

[~8:21](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=501s) do well on a particular task. Right? So the whole emphasis was just to verify the claim of topology or structure um rather than you know tweaking components and overengineering.

[8:32](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=512s) So um you might remember this graph from the previous presentation or some modified version of it and you can see here that you know the the benchmark is quite heavily dominated by um closed source models right the probably the leading eight entries are all closed source and then you also have open source right playing catchup when not really actually um doing anywhere near uh any of the closed source models and just think one thing to point

[~8:58](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=538s) out here is that you know some of these models are single agent systems and others are multi- aent systems, right? So, it's not quite fair to compare all to each other, but we left them as a point of reference. And then you sort of have Roma, right? Where um the structure that we decided to hypo like u verify ended up doing much better. And I'll go in a little bit into how Roma works in a bit.

[~9:25](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=565s) Um but I just want to point out that we started off with our baseline model which is at 18.9 and we ended up with 45.6 six using the same the same uh search tool right so if we replace 03 pro with search with Roma with search we're going to see this 26% improvement and just to give you an example of from seal zero uh for example we have this question which is who is the purchaser in

[~9:51](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=591s) the largest confirmed merger that ultimately failed to complete and the ground truth answer here if you look at this Wikipedia page is actually Astroenica in 2020 and um the at

[10:02](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=602s) valuation the deal failed at a valuation of 232 billion due to the covid pandemic and a lack of interest right and so if we look at one of the closed source models and this is sort of also will shed light on into how we kind of the problems we face with closed source models um you see the answer and the answer is incorrect right it says that this is fizer and if we look actually go back

[~10:28](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=628s) here you see that fizer has ranked third uh with the year 2015 160 billion and the deal fell through due to tax inversion. Anyway, so we see that it got the wrong answer, right? But let's if we were to assume that that's the right answer. It did get the right um valuation, but also it also got the date wrong. It said 2016 instead of 2015.

[~10:50](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=650s) And that's sort of all the information you're going to get from a closed source model, right? So when you have a use case like that um and it's wrong, this is all you can tell and you can't really tell why it got it wrong or why it's hallucinating if it is hallucinating at all or if the sources it got are incorrect. While Roma right will give you or it does answer correctly.

[~11:14](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=674s) It gets the the date correct, the valuation correct, and also the reasoning correct. Right? And this is just a sort of distilled version of the actual full report that generates. And this can be customized. By the way, I'd like to show a live demo of how Roma works because if you've made it this

[11:33](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=693s) far, you're probably wondering how it works and why it works. So, um, I have a very simple example here that I'd like to sort of ref refer to to just explain how it works. Right? So this is another question by seal zero and the question is what is the current age of the last American physicist to win the Nobel Prize in physics. Right?

[~11:56](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=716s) Um on a very high level the way information flows in Roma is there's top down decomposition and then there's bottom up aggregation and there's also left to right conditional flow. So left to right is not always necessary but uh let's do sort of a quick dry run of how this works right. So we start off with this root node which is the original task and it goes through top down decomposition.

[~12:22](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=742s) So it goes through something called an atomizer and the atomizer's job is basically to decide is this task simple enough that a normal LLM can basically execute or is it complex and needs to be broken down therefore planned and you know maintain different subtasks. So in this case the LLM decides it's or the atomizer decides that it's not atomic it's it needs planning. So it goes through and generates different subtasks, right?

[~12:49](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=769s) And these subtasks ideally should work towards achieving the final goal. So now we have a bunch of specific subtasks like search for the most recent American physicist and then search for their birth date, calculate the age and then

[13:04](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=784s) write the final answer. So here if we look at this node in particular, calculate the current age, right? um this is conditioned on the past two uh nodes right so it can't really run unless it knows who this person is who this physicist is and what their uh age is right so if we take a look at what this search result shared or got it'll tell you that the person in question is John Clauser and so

[~13:32](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=812s) and then that it finds its John Clauser's birth date and then it'll pass all this information here to this uh node And this node will start calculating John Classer's age, right? It uses code in this case and it'll come it'll give you the result of 82 years, right? And that's the actually the correct answer. So this is sort of an intuitive way of how um this Roma system works.

[~13:58](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=838s) And then once these are completed, the subtest completed, you have bottomup aggregation. So um this root node will look at all the results of these nodes, right? and we'll try to answer the original task it had given the answers from these and you'll see here that you know it'll give you the final answer. I'll tell you tell you John Clauser is currently 18 years old as of August 2. I calculated this two days ago.

[~14:25](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=865s) So um that's why there's a bit of a discrepancy there. Um so this is recursive right and paralyzable as well right so it's the same logic for every node and

[14:37](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=877s) if nodes don't depend on each other they can be calculated all all together all at once um another example I'd like to show is from humanity's last exam and the reason I'm showing this example is not to sort of scare you with humanity's last exam which is a notoriously difficult benchmark but rather to show you sometimes going deeper right so this is very simple in terms of it only broke things down once but um are there

[~15:04](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=904s) instances where going deeper than breaking down once um where those are beneficial right and in this case on very difficult problems uh we sort of calculated the same we've we've done Roma twice on the same question uh once on depth one and then once on depth two to see what happens um I don't want you to get too caught up on the question because it's a very difficult question that I itself don't really uh know like

[~15:31](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=931s) the answer to too well but like it's just consider the following polomial what's the natural density of the set of prime numbers P such that you know that polinomial remains irreducible B not P right and the ground truth answer here is 2 over7 um but if we look here right um the the system decides not to break things down oversimplify things so it doesn't really it doesn't really get the correct answer right it either hallucinates missing

[~15:59](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=959s) information or just flat out gets it wrong. And you can see here the final answer that it gave is actually um one over seven, right? But if we look here at oops this example, which is way

[16:12](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=972s) more uh way more fine grained, right? You're going to see that it's actually trying to compute a lot of different things and trying to gather a lot more information. And in this case, it'll give you the correct ground truth answer, which is 2 over7. right here. So it unequivocally says two over seven back to the slides. So that's just a little demo of like how things work.

[~16:37](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=997s) Um then sort of to further verify that Roma works, we've decided to test it on other benchmarks as well. So frames is a benchmark that was released around a year ago by Google deep mind and frames basically tests agentic capabilities or search search engine search augmented search augmented large language models on multihop questions and you can think of multihop questions as questions that would require you to sort of do multiple Google searches you know go through

[~17:06](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1026s) some Wikipedia pages get some information and then use that information to answer Um so you can also see closed source models right you have Kim researcher sort of dominating the benchmark and then um we can see Roma actually performing better than Kim researcher compared to the baseline which is GPT4 search right we see also quite a huge improvement um similar with simple QA simple QA is a benchmark by open AAI um this benchmark as the name insinuates is more about answering simple questions so multi- aent systems aren't really going to do

[17:42](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1062s) that much better than agentics or single agent systems, right? It just involves really searching for a question and answering, but we still perform competitively, right? We're kind of close to a lot of the state-of-the-art and, you know, trailing by a very small delo. So, uh, in summary, that's what Rome is. It's basically we're dictating a standard topology for many use cases, right?

[~18:07](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1087s) And we are claiming that this topology is interpretable, composable, and very easy to iterate on top of. We're stripping away structure from building these models. And we're saying this is the structure that should be used. And we believe that this structure is um suitable for many use cases and tasks, right? And this opens doors for many different things. for you know enthusiasts, explorers and builders essentially um they can virompt their way into whatever use case they want right because they don't have to worry about structure or setting things up.

[18:44](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1124s) All they have to worry about is like how the aggregator aggregates information or how the planner plans, right? So and these are essentially agents just with particular prompts. Um yeah and they can contribute and explore different use cases given the reduced barriers to entry. Um and also um what's really interesting is that they can experiment with many different tools and mix them together. Right? It's this is not just a deep researcher.

[~19:12](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1152s) I just wanted to use deep research as an example to bring the point home about Roma. So you can go with code interpreter, bugfinder, video generator, um image generator, I know comic book uh generator, whatever you think is useful for you. And for researchers there's a lot of interesting use cases and that they can sort of explore right the they can focus on pushing the boundaries context engineering agent design exploring things like breadth versus depth and

[~19:42](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1182s) many others. Um that's pretty much the talk. uh our work is heavily inspired by some projects like our own open deep search and right here which is a project by uh Jurgen Schmiduber's lab.

[19:56](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1196s) Yeah. Thank you guys. \[Applause\]

[20:08](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1208s) » Hey thank you for the presentation. Um so uh recently I have looked into a lot of uh open-source um you know deep research implementations and it turns out that a lot of those are actually based on a iterative uh banner and uh few are based on uh a recursive banner.

[~20:27](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1227s) However, um from the perspective of a problem solver myself, I guess um a a recursive uh is a more natural and uh the go-to approach to um you know um come up with a a solution for a really difficult question problem. So um you mentioned that uh the system is able to um do a two-level like recursive uh breaking down of the original problem.

[20:53](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1253s) Have you seen uh scenarios in which um there's more levels of um you know recursive um delegations? Yeah, that's uh that's actually a very good question, right? Um first of all, I do agree with the part that you know this structure recursive structure is more naturally occurring to us humans, right? I mean if you have a CEO has a task, right?

[~21:13](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1273s) They'll probably pass it to VPs, VPs will pass it down and this sort of cycle continues, right? To answer things. In terms of depth greater than two, we haven't really encountered questions yet that sort of require depth higher than two. Although you know you can keep going to infinity um with recursion um but it's I think that's also one of the big research questions that sort of stem from this is like what's the sort of sweet

[~21:40](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1300s) spot between breaking things down and keeping them you know coarse grain for LMS to answer right because LM are also becoming more capable so yeah I wonder if like there are cases that are not deep research or text related maybe video generation where this would work Right? If you had to generate like an hour long video, if you can keep breaking down to like small scenes, like what would happen? But yeah, does that sort of answer the question?

[22:07](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1327s) » Uh, another question I have is u I think the key to this recursive approach is to how to decide um in which way to break the original problem down to you know different atomic um sub you know questions. I was wondering uh in this part uh do you guys have any observations or takeaway or is it just a simple prompt engineering?

[22:32](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1352s) » Yeah, so so far um it's been mostly prompt um very simple prompt engineering just to test the thing out. Um, but I think finding a way between, you know, of generating subtasks that are like sort of mutually exclusive, collectively exhaustive, that would be the right way to go. But getting there, I'm not sure how to do that yet, but I think we're actively working on that. And it's also probably in an area of research that we should explore.

[23:00](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1380s) » Are you guys open sourcing this uh recursive approach?

[23:03](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1383s) » Yes. Uh, soon uh by the end of the end of the month for sure it'll be out. So you can uh you'll get this basically. You can do whatever you want with it. Basic. Yeah.

[23:15](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1395s) » Cool.

[23:15](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1395s) » Awesome.

[23:16](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1396s) » Yeah.

[23:18](https://www.youtube.com/watch?v=ghoYOq1bSE4&t=1398s) » Okay. Great. We have to cut questions short because we're running a bit out of time. Thank you so
