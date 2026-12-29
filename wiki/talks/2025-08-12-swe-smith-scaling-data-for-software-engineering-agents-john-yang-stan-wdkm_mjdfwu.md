# SWE-smith: Scaling Data for Software Engineering Agents \| John Yang \| Stanford University

[Watch on YouTube](https://www.youtube.com/watch?v=Wdkm_mJdFWU) · Open AGI Symposium, UC Berkeley 2025 · published 2025-08-12 · 21:40

- [John Yang](../speakers/john-yang.md), Stanford University

Discover how SWE-smith enables software engineering agents to work at scale.

## Highlights

Lightly cleaned up from the captions.

> “We basically went from models doing 2, 3, 4% on this benchmark to now achieving scores of 70, 71.”
>
> John Yang. [SWE-smith: Scaling Data for Software Engineering Agents \| John Yang \| Stanford University](../../wiki/talks/2025-08-12-swe-smith-scaling-data-for-software-engineering-agents-john-yang-stan-wdkm_mjdfwu.md), [1:19](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=79s) *Contains a claim to check.*

> “Is a unit test even a great signal?”
>
> John Yang. [SWE-smith: Scaling Data for Software Engineering Agents \| John Yang \| Stanford University](../../wiki/talks/2025-08-12-swe-smith-scaling-data-for-software-engineering-agents-john-yang-stan-wdkm_mjdfwu.md), [19:32](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1172s)

> “You give it the original function and you ask the language model: hey, screw it up.”
>
> John Yang. [SWE-smith: Scaling Data for Software Engineering Agents \| John Yang \| Stanford University](../../wiki/talks/2025-08-12-swe-smith-scaling-data-for-software-engineering-agents-john-yang-stan-wdkm_mjdfwu.md), [9:51](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=591s)

> “You blank out the function and ask the language model to reimplement it. Anytime it does it wrong, you keep that as a task instance.”
>
> John Yang. [SWE-smith: Scaling Data for Software Engineering Agents \| John Yang \| Stanford University](../../wiki/talks/2025-08-12-swe-smith-scaling-data-for-software-engineering-agents-john-yang-stan-wdkm_mjdfwu.md), [9:51](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=591s)

> “Train a 7B model on just one repo, and you get a model that's very competitive with a state-of-the-art model for that repository.”
>
> John Yang. [SWE-smith: Scaling Data for Software Engineering Agents \| John Yang \| Stanford University](../../wiki/talks/2025-08-12-swe-smith-scaling-data-for-software-engineering-agents-john-yang-stan-wdkm_mjdfwu.md), [13:57](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=837s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=Wdkm_mJdFWU) Yeah, it's really nice to uh be here. Thanks for welcoming me. Uh my name is John. Just a quick intro of myself. I'm currently a first year at Stanford advised by uh Ludwick Schmidt and D Young. I used to be a master student at Princeton working with Karthik Nar Simhan. And um I've mainly been doing work in uh the coding agent, software engineering agent space.

[~0:24](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=24s) Uh if you haven't heard, some of my prior works that I I led and did include uh SweetBench uh Sweet Agent. I also did some web navigation stuff before that and Intercode um along with all of the spin- offs that maybe you've heard of such as Sweetbench verified. Um cool.

[~0:43](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=43s) So uh today my talk is going to not be about evaluation which was sort of the theme a year ago but more about trying to train models that actually perform well uh on this benchmark. So um if you're not familiar at this point to set some context uh one of the more popular evaluations for testing models um as coding agents or as software engineering agents is this benchmark called Sweetbench which uh takes GitHub issues and PRs and this kind of issue resolution workflow in the real world um and then reformulates that as a problem.

[1:19](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=79s) So you're given a code base along with some sort of issue presented in natural language and the system uh whether it's sort of a language model that's digesting the entire codebase or working through a scaffold like swagen or open hands if you've heard of these ones um is going to then make modifications to the codebase that attempts to resolve the issue as described in natural language and then to verify whether the fix is good uh you're

[~1:46](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=106s) just going to run a couple unit tests. So, there's been a lot of progress since this benchmark was first released a year ago. Um, if you are up to date with the leaderboard, if not, you can check out suench.com. Uh, we basically went from models doing like 2 3 4% on this benchmark to now achieving scores of like 70 71.

[~2:07](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=127s) I guess GPT5 is going to come out this week, so we'll see what uh the new number is there. But a lot of these sort of big jumps in performance uh are due to stronger models. Um so that kind of begs the question from an academic standpoint uh of just like how do you actually make better models uh particularly thinking about it from a data perspective and ever since like earlier this year and around last December

[~2:35](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=155s) uh there have been efforts to kind of create better data sets and more environments and more sort of training grounds uh to build better software engineering agents and there have typically been kind of two flavors.

[2:48](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=168s) So, um, they're both kind of shaped by the two dominant approaches to performing well on Sweetbench. One of the approaches we've already talked about is agentic, right? Like you take a language model, um, it's given the issue and then you put it through a number of these kind of react reasoning act style uh, interactions. So, it's going to say, okay, maybe I should open this file first.

[~3:10](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=190s) and then it does like a bash like open command or ls command if it wants to see the files. It issues that tool call or that bash command if you're working in a CLI and then you get the standard output from the terminal as your observation and you just kind of put it in that setting. Um, another approach that um is noteworthy, but I think the agent approach is still is starting to pick up a bit more steam is this kind of agentless setting where you don't need execution. You don't need an agent interacting with an environment.

[3:44](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=224s) Um, there are these frameworks literally called agentless which allows a model to kind of solve the software engineering task as a math problem if you will where it's not really like running Python or running anything against a CLI. It's kind of looking at the code semantics and then thinking really hard about what the modification should be.

[~4:04](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=244s) Um so when it comes to actually creating training recipes for these two types of methods, you run into different kinds of difficulties. Um so for the agentic approach, what some prior work has done such as sweet gym is literally just redo the sweet bench collection pipeline but on a different set of repositories and designate those as training repositories. Now why is that tricky? Uh I'll talk about it really quickly.

[~4:29](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=269s) Um the other form like SUIXer or SW RL simply crawls like large swaths of PRs from online. Um so what's kind of missing in these existing recipes? Um so if you are to think about the kind of agentless approach um you can crawl a lot of PRs but really ultimately you're training on the surface forms of these uh of code. You're you're not really interacting with it. you're not running commands, you're not seeing execution output.

[~4:56](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=296s) Um, and so fundamentally that paradigm can be kind of limiting. And so those data sets are uh very scalable in the sense that you can certainly crawl a lot of PRs online. Uh, but you know, there's not that much that you can do uh- with that kind of data. Um, on the

[5:15](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=315s) other hand, with Sweet Bench or Sweet Jim, one of the good things there is now you have an execution environment. you have something that you have a language model be able to run against it's very transferable literally this is the kind of stuff that you and I would do on our laptops um but collecting these execution environments and um if you're not familiar I recommend checking out the sweet benchwork um is highly manual and really tricky

[~5:41](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=341s) the core problem being that you need to download a repository check out like that version of the repository from like 2 years ago which corresponds to that PR and and figure out how to install that repository at that version. And you can imagine there's just like a whole host of problems that come up there. So it's very tedious. It's feasible, but you know, it's very manual.

[~6:03](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=363s) So the goal of this work is to try to get the best of all of these worlds and create a strategy that allows you to scale to a lot of repositories automatically and synthesize a lot of task instances in those repositories.

[6:18](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=378s) Right? So just to rehash the core sort of problems requires a lot of human effort to install like repos from a year 2 3 4 5 years ago. Um each of the instances also has its own docker image. So an environment when we while we're thinking about the sweep bench setting we're just referring to a docker image right and that image you know inherits from some base image.

[~6:41](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=401s) It clones the repo sets it up runs some installation commands. Um, each of these things can amount to one to a couple couple gigabytes of storage per instance. And that that's like a at least academically that's a fairly high cost to pay. And then last but not least, um, with SweetBench, it's a great evaluation because it draws from real world PRs, but in some sense for training, you can also think of that as a limitation.

[7:07](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=427s) You're kind of confined to like whatever is out there in the world. So thinking about this, this is where we introduce Swissmith. So the goal of Swesmith um before diving into it is as we mentioned, we want a lot of repositories, hundreds of repositories and thousands of task instances and we want to be able to scale these things with little to no human supervision and that's what we try to achieve here.

[~7:31](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=451s) So basically um the idea here is that you can semi- automatically use an agent to install a repository and then once you have an execution environment for that repository you can come up with a lot of strategies to then synthesize bugs in the codebase and then effectively you get this great training set where you have thousands of instances with execution environments that you can then throw whatever training algorithm you want at it.

[~7:57](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=477s) Um so basically concretely these are the three workflows that we enable. You have a GitHub repository. You want to create a docker image/execution environment for it. Given this execution environment you then synthesize task instances. And what that means is a task instance is kind of a delta to the existing codebase that would break one or more existing unit tests.

[~8:17](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=497s) So what that means is in the original version of the repository, let's just say you have like a hundred working unit tests and they're all passing, uh you can create a task instance by screwing up the code somehow such that maybe like five of those tests don't pass, right? And then last but not least, uh you can train and that's kind

[8:39](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=519s) of like where you know even today you can imbue a lot of your creativity. So the first step is pretty simple. Um if you're not familiar the project that I did right after sweet bench was sweet agent which uh introduced this kind of paradigm of how do you get language models to act \[snorts\] as an agent and you know solve software engineering tasks.

[~8:56](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=536s) So um it's been refined and improved a lot over the past year and now it's good enough such that if you give it a GitHub repo um you can just ask it to try to install the repo and there's like a 40% success rate there. Um if you don't know what su agent is like just you can just ask Claude Code essentially to do the same thing.

[~9:15](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=555s) So um now that you have an execution environment, this is where you can get uh you can have a lot of fun. Uh so now we're in the setting where you have the codebase. It's like the latest version of numpy or tensor, you know, whatever your favorite codebase is and you've run it and you've seen there's like n passing tests.

[~9:33](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=573s) Uh you've run the test suite like piest and you can see you know there's a good test suite here. So now what we're going to do is like using a variety of methods that vary in both their cost and the complexity of the method generate changes to the codebase logical changes that then cause like one or more of the existing tests to fail.

[9:51](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=591s) And I'll just kind of speedrun through the techniques here. So one of them that's just completely free of cost is what we call procedural modification. So uh beyond the name really it's a very simple concept. You take a function or a class or some programmatic entity and then you turn it into an abstract syntax tree and there's a lot of great libraries for doing this.

[~10:12](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=612s) Uh when we did the original project we just focused on Python but we've recently expanded to like nine other languages. You take the a which is this kind of nice you know structured representation that um allows you to kind of like not have to deal with very specific surface form semantics and you do random manipulations. You can remove an assignment. You can like flip the conditions in an if conditional.

[~10:34](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=634s) You can like blank out certain for loops or whatever stuff like that. There's a lot of lot of things you could do here. And then you like convert that mutated a back into um source code. And that source code is going to reflect some sort of change. So this is a really good strategy for defining kind of like structured large numbers of bugs uh that are sort of you know of some particular characteristic.

[10:59](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=659s) Um, another simple strategy is to use a language model. So, uh, there's two strategies here. Either you give it the original function and you ask the language model like, hey, you know, screw it up. Or something that we found to be more effective is that you blank out the function and you ask the language model to reimplement it. And anytime it does it wrong, uh, you can keep that as a task instance.

[~11:22](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=682s) Um, all of those previous methods you might have noticed will typically edit one programmatic entity. So what that means is it's like usually changing one function or one class within one file. Um, if you look at Sweetbench or just any good distribution of real world PRs, you'll find that typically there might be multifile changes. It's not just kind of limited to one specific part of the codebase.

[~11:44](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=704s) So, in order to emulate that, um, you can be smart about combining different bug patches that we just kind of, uh, talked about from the previous two strategies, whether they're like from the same module or if they break the same test or if they're from the same file. Um, I mean, by no means is this like sort of supposed to be completely comprehensive of every way you could create bugs, but this is a really good strategy

[~12:09](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=729s) to get more complex changes. And then last but not least, all those methods are synthetic. With Sweetmith, you can also kind of preserve the real world goodness that Sweepbenge has. And the way that you would go about doing this is you give it a PR for that codebase and you essentially ask it to undo the changes that that PR did for

[12:30](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=750s) that codebase. So, it's basically simply put a much more um a much less manual way to do SWE style collection. But all of these methods um basically the idea is that the input is a codebase and the output is a diff that breaks some tests. So whatever the method is um you know if it's interesting you can explore more methods you're you're just you're just creating this.

[~12:54](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=774s) It's just a set of changes that somehow break the codebase in one way or another which really is the essence of Sweepbench. So Sweepbench is 2294 task instances. The most widely used subset which is Sweetbench verified is 500 task instances. Um something like Sweet Jim was 2,000 task instances and they're all from like tens of repositories.

[~13:15](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=795s) Um with Swissmith we're able to scale this like 10x in terms of number of task instances and number of repositories uh represented. And you can kind of look at the paper if you want more statistics, but something that um yeah, and there's sort of a nice little chart of like given the same number of repos, how many task instances can you expect to get? Um okay, I guess it's not highlighted.

[~13:41](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=821s) Something else that I wanted to highlight that's mentioned in the paper is that the storage cost is way lower. So for a sweepenge, it's like one docker image or one execution environment per instance. In this case, it's one execution environment per repo.

[13:57](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=837s) Um, so it's just a lot more efficient in terms of, you know, what execution environments you need to represent how many task instances. Cool. Um, I'll skip over this slide because it's I'm running a little low on time. Oh, and then yeah, the right hand chart for this is where you kind of see what the difference in storage is. Um, cool. And then last but not least, you can train.

[~14:21](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=861s) So, um, this paper was released like 3 months ago. At the time we were still doing basically distillation and like rejection sampling fine-tuning. So you just take an expert model with sweet agent like claw 3.5 or 3.7. Um you generate a lot of trajectories and then you just fine- tune like a student model like quen 2.5 on it. Um and as part of this uh paper we also just introduced another evaluation called sweet bench multilingual.

[14:48](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=888s) certainly not the highlight of this paper but then it gave us a sense of like uh performance like outside of the Python domain. Um, so it's the first model, I mean now there's much more, but it's first model to crack 40% that's like completely open data and open source, although it is based on quen 2.5. So I guess the fine-tuning is open source. Um, and there's like a lovely chart here.

[~15:11](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=911s) Uh, that's sort of a just bragging about it. And then there's some sort of nice scaling laws here. So like, well, I guess scaling trend, I won't say scaling law. Um, where just the more trajectories is better. and it it hasn't really plateaued yet um to our knowledge. Yeah. And then there's a bunch of ablations.

[~15:29](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=929s) Uh basically I think as people progress and make better coding agents I think it'd be really cool to see works that think about this more academically or more sort of in a principled manner as opposed to just throwing a lot of data at things. So for example like simple things like incre increasing the number of repos represented or the types of bugs that are there um is super super helpful for making the model better.

[~15:54](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=954s) Um and you know I'm a little low on time so uh the other ablations are interesting but I'll I'll skip them over for now. Uh, one thing that's kind of neat, uh, that we played with is that if you take a 7B model and then train it on a bunch of trajectories synthesized using Swiss for just one repo, you can get a 7B model that is very, very competitive with, you know, a

[16:18](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=978s) state-of-the-art model for just that repository. So, effectively what I'm trying to say is that Swiss enables like hyper good agents on one repo. Whoops. Sorry. Sorry. Um we did this with the DSPI uh library from Stanford. Um and at this point like you know people have started training their own kind of repo specific agents. Um so uh there there's a couple like pretty awesome follow-ups.

[~16:42](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1002s) Um like bench agent smmith is like we it's a big community now. So if you're interested you know we love to see you uh participate. But yeah, more repositories, more languages. When we initially released the paper, it was on 128 Python repositories with 50k task instances. We've now supported nine different programming languages and we just generated 10k more task instances for Go and we're actively trying to increase this for all the other programming languages.

[~17:11](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1031s) Um, you know, you can think of new ways to generate bugs or issue text. Um uh if you've seen like the Quan 3 coder stuff come out recently or the great work at Berkeley like Sky RL or Deep Su or Aenica they're all using Swissmith at this point. So I think this is sort of a very exciting data flywheel that's you know there's very obvious things to contribute to here. Um and then I think the one repo one agent setting is potentially quite interesting. Maybe there's new research questions to ask there. But yeah, I mean

[17:48](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1068s) there's a whole ecosystem at this point that me and you know the my collaborators at Princeton and Stanford have been working on agent uh we just released miniu agent last week bench swex uh smmith uh it's all stuff so definitely encourage you to check it out if you want to work on evals or agents or data like uh you know this is a p completely open source ecosystem. So uh yeah, we would be very excited to see you there. But yeah, I'll leave the remaining time uh for questions. Yeah, \[applause\]

[18:35](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1115s) not really work. Okay,

[18:41](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1121s) » thanks. That's really interesting. And I just had a little bit of a somewhat philosophical question about building agents like this. It seems that the evaluations are all on whether you close the issue or solve the bug at the high level, right?

[18:54](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1134s) » As a software engineer, I think you have a sense often that the quality of the work is based on the very very granular details of how the person or the engineer is thinking about each piece. I was wondering how much you pressed on sort of reproducing the very very detailed thought process behind PRs and then validating whether they are actually true against like libraries and tools and things like this because my experience the coding agents tend to fall off when they have inaccurate you know

[19:25](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1165s) » detailed granular steps. So I was wondering how you balance the granular training data from this issue level training data.

[19:32](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1172s) » Yeah I think that's a great question. Um yeah, I think I think maybe uh uh one one way to think about that is like is unit test even a great signal? Um it's sort of very terminal, but what about the process? Um I think this is like exactly why a lot of the existing RL efforts are starting to use sweetmith because you can kind of define your own problems and then examine those things.

[~19:56](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1196s) Um I don't think I necessarily have the right opinion on this, but I I agree your question is really interesting. I'm not sure what the appropriate sort of process reward is here. Um I think some papers have shown very simple things like checking whether the model identified which file to edit even if it didn't get the edit right or kind of these sort of more specific steps.

[~20:17](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1217s) Um it seems to help but also at the end of the day compared to just the sparse reward of whether it solves the issue uh correctly um you know I don't know if there's like a big improvement. So maybe for hill climbing sweep bench I think maybe you can ignore all these things but uh yeah for I guess like a good coding agent whatever that means you know there might have to be more insight. Yeah, cool.

[20:43](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1243s) » We have time for another quick question. Quick, quick. I'll get the mic here.

[20:51](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1251s) » Thanks. Um, so you had a s a slide on uh DSPY and I was curious uh with are you using uh DSPI for the thinking orchestration side of of the agent or are you doing more fine-tuned controls for the orchestration of the agent? Oh, for the DSPI, it's basically an agent that's trained to maintain DSPI or to kind of respond like hyperfixated on DSP. So, it has nothing to do with kind of what DSP itself does. You can think of it as just like a 7B developer for like specifically for DSpi. Yeah. Cool. Okay. All right. Thank you.

[21:31](https://www.youtube.com/watch?v=Wdkm_mJdFWU&t=1291s) » Sorry, we should go for the other talk because we're running short on time, but thank you so much, John. Yeah, great talk. \[applause\]
