# Mike Merrill \| Terminal-bench: A Benchmark for AI Agents in Terminal Environments

[Watch on YouTube](https://www.youtube.com/watch?v=-5pWPSr1848) · Open AGI Symposium, UC Berkeley 2025 · published 2025-08-22 · 11:22

- [Mike Merrill](../speakers/mike-merrill.md), Stanford University

Mike Merrill from Stanford University presents Terminal-bench: A Benchmark for AI Agents in Terminal Environments at the Open AGI Symposium.

## Highlights

Lightly cleaned up from the captions.

> “Goose, like any good senior software engineer, will often try to tell you what to do rather than doing it itself.”
>
> Mike Merrill. [Mike Merrill \| Terminal-bench: A Benchmark for AI Agents in Terminal Environments](../../wiki/talks/2025-08-22-mike-merrill-terminal-bench-a-benchmark-for-ai-agents-in-terminal-env--5pwpsr1848.md), [6:25](https://www.youtube.com/watch?v=-5pWPSr1848&t=385s)

> “We shouldn't treat any interface designed for a human as being the best one for a language model.”
>
> Mike Merrill. [Mike Merrill \| Terminal-bench: A Benchmark for AI Agents in Terminal Environments](../../wiki/talks/2025-08-22-mike-merrill-terminal-bench-a-benchmark-for-ai-agents-in-terminal-env--5pwpsr1848.md), [9:54](https://www.youtube.com/watch?v=-5pWPSr1848&t=594s)

> “GPT-4.1 really, really likes using nano and will try to invoke it on almost any task. It's also quite bad at writing JSON, although it insists that it's able to.”
>
> Mike Merrill. [Mike Merrill \| Terminal-bench: A Benchmark for AI Agents in Terminal Environments](../../wiki/talks/2025-08-22-mike-merrill-terminal-bench-a-benchmark-for-ai-agents-in-terminal-env--5pwpsr1848.md), [6:25](https://www.youtube.com/watch?v=-5pWPSr1848&t=385s)

> “You see these computer use demos where a cursor is being dragged around the screen to book a flight, and I just don't buy that.”
>
> Mike Merrill. [Mike Merrill \| Terminal-bench: A Benchmark for AI Agents in Terminal Environments](../../wiki/talks/2025-08-22-mike-merrill-terminal-bench-a-benchmark-for-ai-agents-in-terminal-env--5pwpsr1848.md), [9:54](https://www.youtube.com/watch?v=-5pWPSr1848&t=594s)

> “We hear these legends about super cracked software engineers who never leave Vim.”
>
> Mike Merrill. [Mike Merrill \| Terminal-bench: A Benchmark for AI Agents in Terminal Environments](../../wiki/talks/2025-08-22-mike-merrill-terminal-bench-a-benchmark-for-ai-agents-in-terminal-env--5pwpsr1848.md), [0:00](https://www.youtube.com/watch?v=-5pWPSr1848)

> “It keeps on trying to exit, repeatedly spamming Ctrl-X again and again and again as it tries to get out.”
>
> Mike Merrill. [Mike Merrill \| Terminal-bench: A Benchmark for AI Agents in Terminal Environments](../../wiki/talks/2025-08-22-mike-merrill-terminal-bench-a-benchmark-for-ai-agents-in-terminal-env--5pwpsr1848.md), [5:22](https://www.youtube.com/watch?v=-5pWPSr1848&t=322s)

> “The dreaded broken Python environment. Reinstalling CUDA, as many of us I'm sure have done at some point.”
>
> Mike Merrill. [Mike Merrill \| Terminal-bench: A Benchmark for AI Agents in Terminal Environments](../../wiki/talks/2025-08-22-mike-merrill-terminal-bench-a-benchmark-for-ai-agents-in-terminal-env--5pwpsr1848.md), [5:22](https://www.youtube.com/watch?v=-5pWPSr1848&t=322s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=-5pWPSr1848) Hi there everyone. My name is Mike Merrill. I'm a posttock at Stanford and I'm here today to talk about uh terminal bench which is our hard benchmark for language models as agents in realistic terminal environments. So just to motivate this a little bit, we all know an engineer who operates something like this.

[~0:17](https://www.youtube.com/watch?v=-5pWPSr1848&t=17s) Well, you're clicking through the AWS interface trying to figure out how to launch your EC2 instance, looking at your security groups, trying to mount a volume. They just know the command to launch this thing in an instant. Um, and as an aside, I think that this is what a lot of agent interactions are going to look like in the future.

[~0:37](https://www.youtube.com/watch?v=-5pWPSr1848&t=37s) I don't really believe in this gooey way of doing things, but I can talk more about that later during questions if you're interested. Um, but I do think it's worth asking like what if AI agents worked like our best engineers? Uh, to some extent they already do. So, if you look back over the last few weeks or months, you've seen this proliferation of agents that operate inside the command line.

[~1:00](https://www.youtube.com/watch?v=-5pWPSr1848&t=60s) You've got your Claude Code from Anthropic, your uh codec cli, your Gemini CLI. Um even what we might not think of as CLI agents often interact with compute through bash commands. So you've probably seen cursor write bash commands to do things like edit scripts or run Python commands. Um and then even these more personal assistant brand of agents also heavily use bash commands.

[1:21](https://www.youtube.com/watch?v=-5pWPSr1848&t=81s) So if you launch a a Devon or a Manis instance, you'll see it interact with uh with computers through the bash shell. Um and this shouldn't be really all that surprising, right? The terminal, first of all, is textbased. So it's the modality that still works best with language models. Um it's also highly powerful. You know, we hear these legends about these super cracked software engineers who never leave Vim.

[~1:46](https://www.youtube.com/watch?v=-5pWPSr1848&t=106s) And if we give computers uh to language models in the same way, we open up this whole realm of possibilities for how we can interact between the two. And the the terminal is highly valuable. It's it's not just used by software engineers, but it's used by systems administrators and scientists to do real work in the world. So it's this uh incredibly I think relevant point of contact when we think about automating work.

[~2:13](https://www.youtube.com/watch?v=-5pWPSr1848&t=133s) And we're not the only people who think this. Germa Roush, the the founder and CEO of Cursor, tweeted a few weeks ago that it's 2025 and some of the most impactful products in the world are CLIs. Uh coding agents love running CLIs. Chatgbt solves problems by writing scripts in virtual environments where it orchestrates a CLI. And really what I'm trying to get to here is that the the CLI and the terminal is this great environment for interacting and for allowing AIS to take control of compute resources.

[2:46](https://www.youtube.com/watch?v=-5pWPSr1848&t=166s) But how do we know that terminal agents are ready for production environments? Are they ready? I don't think so. And that's because of commands like this. You know, you it's very easy to imagine situations where you wouldn't want an AI agent to have this level of control over your environment. Um, and so that's why we built Terminal Bench is to help us understand what the limits and the capabilities of AI agents inside terminals are.

[~3:11](https://www.youtube.com/watch?v=-5pWPSr1848&t=191s) And so terminal bench is really comprised of two parts which I'll I'll break down for you now separately. The first is the terminal bench harness which is our open-source framework for building and evaluating agents in the command line. And the second part is terminal bench core which is our data set of says 90 here. It's closer to 120 handcrafted expert level environments and tasks that showcase what agents can and can't do when you put them in these situations.

[3:39](https://www.youtube.com/watch?v=-5pWPSr1848&t=219s) So, I'll start off by talking a little bit about the terminal bench harness. Um, if you've ever tried to implement uh an agent eval on your agent or your model, you know that it's a real pain. Uh, every benchmark comes with its own harness and repo that you have to configure and install. Um, every agent has different installation requirements and every environment might be conf configured entirely differently.

[~4:03](https://www.youtube.com/watch?v=-5pWPSr1848&t=243s) And so we we've tried to standardize this a little bit through the terminal bench harness. Um the terminal bench harness allows you to evaluate state-of-the- art agents like clawed code, goose, codeex, open hands, some of the names that you've heard during the talks earlier here today. And it's also worry-f free. We've sandboxed it, meaning that you don't have to worry nearly as much about these RMRF commands that I mentioned earlier. Uh and terminal bench, I also want to highlight, is highly adaptable.

[4:33](https://www.youtube.com/watch?v=-5pWPSr1848&t=273s) So it comes standard with eval like Swebench in addition to the benchmarks that we've implemented for our own testing. So what I'm getting at here is that this harness is a great way of testing your agents, testing your models and letting us do all the hard work for you instead of spending engineering time on getting your own evals up and running. Um so that's the harness which we built to evaluate terminal agents and agents more broadly.

[~4:58](https://www.youtube.com/watch?v=-5pWPSr1848&t=298s) I also want to highlight terminal bench core which as I mentioned is now about 120 tasks that were written by humans. Each of these tasks comes with a verified ground truth solution. So we know that the task is possible and a set of test cases which were also written by humans to verify whether or not the environment is completed and that it's in the state that we inspect.

[5:22](https://www.youtube.com/watch?v=-5pWPSr1848&t=322s) And in addition each comes with its own dockerized environment. Um, so some examples of what we're interested in include compiling exotic code from source, uh, scientific computing workflows, dependency management, uh, the the dreaded broken Python environment, you know, reinstalling CUDA, uh, as many of us, I'm sure, have done at some point, and endto-end processing pipelines.

[~5:40](https://www.youtube.com/watch?v=-5pWPSr1848&t=340s) So, you know, we're interested in not just these types of tasks that involve system administration, what you might traditionally think of as being a terminal based project, but also really anything that can be done on a computer that can also be done through a terminal interface. Um, our our principles with this are that we want to make it hard. I should say this actually is not the right soda anymore.

[~6:04](https://www.youtube.com/watch?v=-5pWPSr1848&t=364s) It's 50%, but I'm still going to call it unsaturated. Uh, we've also built it to be incredibly real. So each of our tasks is based off of a contribution from a PhD level contributor and um we made it live so it's versioned but as model capabilities increase we're going to continue to add new tasks and make it more difficult.

[6:25](https://www.youtube.com/watch?v=-5pWPSr1848&t=385s) Uh in our testing prior to release the best model completed only 35% of tasks and then not long after Anthropic only 3 days after we release it featured it on the model card and set a new state-of-the-art. Um, so we think this is a great benchmark and it's been really great to see the broader community take this up.

[~6:43](https://www.youtube.com/watch?v=-5pWPSr1848&t=403s) Uh, also in open source world, Quen 3 coder and Kimmy K2 also evaluated on this in their in their model card. Just a handful of the things that we've noticed by building and evaluating on terminal bench. The first is that GPT4.1 really really likes using nano and will try to invoke it on almost any task and it's also quite bad at writing JSON although insists that it it's able to.

[~7:05](https://www.youtube.com/watch?v=-5pWPSr1848&t=425s) Um, and we also found that Goose, like any good senior software engineer, will often try to tell you what to do rather than doing it itself. And it's it's been kind of fun to see some of these quirks of these agents as models come out and testing. And you'd expect to see more of this in the paper that we're planning on releasing in a few months.

[~7:26](https://www.youtube.com/watch?v=-5pWPSr1848&t=446s) Um, I've got an example here of one kind of interesting failure mode. So in this case, GPT40 I believe is being asked to build the Linux kernel from source and it's opened up a Vim terminal and gotten a little bit over ambitious about what it can do and or I'm sorry a nano ter terminal and it keeps on trying to exit repeatedly spamming uh controlx again and again and again as it tries to get out of the environment. Um but it's sending things wrong and it can't figure it out and it

[7:55](https://www.youtube.com/watch?v=-5pWPSr1848&t=475s) can't recover. And so you see like you know these agents fall into these predictable loops where they get stuck. They don't really know how to fix themselves. Um and this is also something that we're interested in seeing improvement on. So uh more broadly our road map here is to continue to build hard tasks.

[~8:12](https://www.youtube.com/watch?v=-5pWPSr1848&t=492s) We are an open source project and if there's anything that you've struggled with in the past in the terminal or on a computer more generally we'd love to see that turned into a contribution to the project. I think it's a great opportunity to shape the frontier of these agents and models and um make sure that the problems that you care about are also included in models in the future. We're working on building cloud deployments.

[~8:36](https://www.youtube.com/watch?v=-5pWPSr1848&t=516s) Right now everything runs locally. That's something we'd like to fix. And we're also building RL training environments directly into the package as well. So um we are interested in building this package where not only can anyone bring their own agent around evaluations but we can also generate rollouts inside of some of the environments we've created.

[~8:54](https://www.youtube.com/watch?v=-5pWPSr1848&t=534s) Um I just want to give a quick thanks to my team my co-lead Alex Shaw some of the many contributors on this project as well as our adviserss Andy Kwinsky and Ludwick Schmidt. Um and say yeah you know come join us. I think it's I'm very excited to be working on this project and maybe some of you would be as well. Thanks.

[9:15](https://www.youtube.com/watch?v=-5pWPSr1848&t=555s) And can I take questions? Is that I was wondering um obviously everything is possible in a standard shell in principle but in practice there's lots of little glitches and that seems to be what holds human engineers back as well as LLMs. I was wondering to what extent maybe it's not in scope for you but it seems that a lot of the potential would be to simplify and rework the command line entirely to be a better command

[~9:41](https://www.youtube.com/watch?v=-5pWPSr1848&t=581s) line for AI and I was wondering and then compare that and I was wondering if you considered alternate shells alternate command frameworks and then doing tests between them and seeing if it's possible to have much better reliability.

[9:54](https://www.youtube.com/watch?v=-5pWPSr1848&t=594s) » Yeah, you know, I think that this is something that we're we're very interested in. Um, I mean, in general, it's my belief that we shouldn't treat any interface designed for a human as being the best one for a language model. That that was kind of what I was getting to earlier with guies and why I think that it's just not the most efficient way to execute some of these things.

[~10:15](https://www.youtube.com/watch?v=-5pWPSr1848&t=615s) Um, I mean, we have seen some very common areas where these shells start to fall apart. In particular, manipulating interactive sessions is something that language models really struggle with, like file editing in Vim or Nano, as I showed here. And so like you can imagine building shells that more elegantly support some of these operations for language models, although it's not something that we've really looked into yet.

[~10:35](https://www.youtube.com/watch?v=-5pWPSr1848&t=635s) Um, but you know, I I do think that a great deal of communication between language models and computers is going to be mediated through interfaces that look like this going forward. Um, you know, you see these like computer use demos where a cursor is being dragged around in the screen and being used to book a flight or whatever and like I just don't I just don't buy that.

[~10:56](https://www.youtube.com/watch?v=-5pWPSr1848&t=656s) Uh, so I think the shell is going to I'm getting some thumbs up. Yeah, I think I think I think the shell is going to continue to be a very valuable place to explore and if you have ideas about this, I'd be happy to talk about it as well.

[11:11](https://www.youtube.com/watch?v=-5pWPSr1848&t=671s) » Sure. Sure.

[11:13](https://www.youtube.com/watch?v=-5pWPSr1848&t=673s) » All right. I think that's all the time we have. Uh, but thank you for the talk.

[11:17](https://www.youtube.com/watch?v=-5pWPSr1848&t=677s) » Thank you.
