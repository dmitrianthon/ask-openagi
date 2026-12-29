# I Built an AI Agent That Improves Itself \| EvoSkill Tutorial

[Watch on YouTube](https://www.youtube.com/watch?v=Yqutt4CuX5k) · Open AGI channel · published 2026-07-07 · 4:23

- [Leon Liu](../speakers/leon-liu.md), Arena builder

Learn how to get started using EvoSkill with Sentient Arena alum Leon Liu.

## Highlights

Lightly cleaned up from the captions.

> “Failures go in, reusable skills come out.”
>
> Leon Liu. [I Built an AI Agent That Improves Itself \| EvoSkill Tutorial](../../wiki/talks/2026-07-07-i-built-an-ai-agent-that-improves-itself-evoskill-tutorial-yqutt4cux5k.md), [0:03](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=3s)

> “It's not chasing one lucky answer. It only keeps the changes that hold up to the questions it never saw.”
>
> Leon Liu. [I Built an AI Agent That Improves Itself \| EvoSkill Tutorial](../../wiki/talks/2026-07-07-i-built-an-ai-agent-that-improves-itself-evoskill-tutorial-yqutt4cux5k.md), [2:21](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=141s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:01](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=1s) \[music\]

[0:03](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=3s) » Hey, how's it going everyone? My name is Leon Liu. I am a arena alumni and today I'm going to show you how to use evil skill. Evil skill is what I used to help me build a minimax agents that outperform Opus on the Office QA benchmark. And today I'm going to show you how to set up evil skills as well as running some sample questions. Let's get right into it. Okay, so here we go.

[~0:26](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=26s) First things first, we need to clone the repo. Um, very simple get clone and then now it's uh downloading. While it pulls down, let me tell you what evil skill actually does because that's kind of the whole point, right? So evil skill is a loop. It's in five stages where your agent take a crack at a certain benchmark and for this case we're going to be using Office QA.

[~0:48](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=48s) And then evil skill is going to watch where it fails and collect those failure points and then a proposer would read through them and goes, "Okay, here's a skill or prompt tweaks that might fix this." Each ideas get scored but on held out questions, not just the one it practice on. And the ones that wins, they will stick around as get branches. So fillers goes in, reusable skills come out and that is the whole engine.

[1:13](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=73s) And now it kind of finished building. Nice. Cool. So the clone is done and now we drop into the folder and run the installer and this one script handles everything. Python 3.12, UV, all the dependency. And you'll see this flag, agents open code, that's also pulls in the open code harness, the seal that actually drives the agents.

[~1:33](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=93s) You can pick whatever harness that you like, point it at any model and once evil skill helps come up, you are live. And uh this is the uh what we're running on, the Office QA sample that came with the repo. This is the same benchmark that the live arena challenge runs on, just smaller. And two files runs the whole thing. This one, task.md, is the job itself. Questioning and answering over US Treasury bulletins, then stock human and big tables.

[2:01](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=121s) And uh this one config.toml, it picks your hardness, your model, and how every answer gets scored. And uh that's the whole thing. First, the uh configuration. And this is the fun part. Running on an open-source model MiniMax that is served through Fireworks. Shout out to Fireworks.

[2:21](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=141s) » \[music\]

[2:21](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=141s) » And then um one command, evil scale run, and it spins up a fresh isolated Git repo that gets to work. And uh give it a second here. It's loading the agents, pulling in the task, and wiring up to the score before the very first attempt. A little bit more, and okay, here we go. Um watch the table. Each row is one iteration. And uh I've kind of sped this uh pa- part up.

[~2:46](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=166s) It's grinding through variants after variants. Every score you're seeing is on held-out questions, the one it didn't train on. Anything that helps gets a star and join the frontier. Anything that regresses gets thrown out. And nothing here staged. This is a uh real run. And um here's kind of where it lands. That's the uh final accuracy measured above where it started, and that's the whole point. It's not chasing one lucky answer. It only keeps the changes that hold up to the questions it never seen.

[3:17](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=197s) And um the run is done. And every program it kept along the way is a Git branch. And uh let's jump into the best one. And here's kind of what it actually discovered. These aren't logs. They're real skill files that the agents can reload. The difference shows exactly what changed against the baseline.

[3:36](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=216s) » \[music\]

[3:36](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=216s) » Every line the loop added on its own. And this is a payoff. It's a uh table sum uh verification. The scale it wrote by itself to fix the failures that it kept hitting. And uh none of this is locked to just what model. Three configs shipped right in the box. This is the Claude default. Same task, same data, just a different model. So, you'd just swap the config, same command, new model. And that's it.

[~4:07](https://www.youtube.com/watch?v=Yqutt4CuX5k&t=247s) That's Evo skill. You define your task, run the loop, and then it will evolve the skill that your agent was missing. Um this is kind of the similar workflow that I did for Arena Cohort Zero. Until next time.
