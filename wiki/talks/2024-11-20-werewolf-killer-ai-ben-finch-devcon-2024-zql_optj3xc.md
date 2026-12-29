# Werewolf: Killer AI \| Ben Finch \| Devcon 2024

[Watch on YouTube](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc) · Open AGI Summit, Devcon Bangkok 2024 · published 2024-11-20 · 13:30

- [Ben Finch](../speakers/ben-finch.md), Sentient hackathon host

In this video, Ben Finch recaps "Werewolf: Killer AI," a groundbreaking hackathon he hosted for the Sentient Foundation.

## Highlights

Lightly cleaned up from the captions.

> “What is the capability of agents and current AI models to lie?”
>
> Ben Finch. [Werewolf: Killer AI \| Ben Finch \| Devcon 2024](../../wiki/talks/2024-11-20-werewolf-killer-ai-ben-finch-devcon-2024-zql_optj3xc.md), [8:50](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=530s)

> “We can take a very small model like Qwen 7B and achieve performance that vastly outperforms the regular version, and even closed-source models like GPT-4o mini, at playing Werewolf.”
>
> Ben Finch. [Werewolf: Killer AI \| Ben Finch \| Devcon 2024](../../wiki/talks/2024-11-20-werewolf-killer-ai-ben-finch-devcon-2024-zql_optj3xc.md), [10:23](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=623s) *Contains a claim to check.*

> “Within the next few years or next decade, we start to see a world that is increasingly run not just as a multi-human society, but a multi-agent society.”
>
> Ben Finch. [Werewolf: Killer AI \| Ben Finch \| Devcon 2024](../../wiki/talks/2024-11-20-werewolf-killer-ai-ben-finch-devcon-2024-zql_optj3xc.md), [8:50](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=530s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:15](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=15s) \[Music\] \[Applause\] sh \[Music\] \[Applause\]

[0:48](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=48s) \[Applause\]

[0:58](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=58s) speak \[Applause\]

[1:12](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=72s) hello everyone and welcome to this presentation on some of the work we've been doing here at sentient on werewolf um and the recent hackathon we hosted around this work so just last weekend we were um in San Francisco uh where we had um dozens of different teams Gathering to participate to play to build AI agents that play a deductive game called werewolf you also may know of this game as Mafia so what is werewolf werewolf is

[~1:50](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=110s) a simp game where there are two phases to the day there's day and there's night every player is randomly assigned a role of either villager or werewolf during the daytime the villagers have to try to guess who are the werewolves and during the night time the werewolves get to pick one villager to kill the game is ultimately a race between the werewolves and the villagers to see who can eliminate the other team first I think the

[~2:29](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=149s) best way though for you all to get a chance to understand this game and the framework we play we designed for this game um is to take a

[2:44](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=164s) quick look at what what does an actual werewolf game look like so for this I've prepared a quick demo of um what it looks like to run a werewolf game so for this uh for this event and for research on werewolf we developed a framework for you to be able to take run a werewolf game using llms um all running in your machine so these uh players of the game werewolf the these um participants will be

[~3:15](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=195s) AI agents um that are your design so you can see here I'm actually in a file for an AI agent and for this demo I'm going to make a very slight modification to this simple agent all I'm going to say is always respond with a pirate accent so now we'll be able to see this pirate werewolf or this pirate werewolf player uh playing in a game of werewolf so you can see I I just started the

[~3:47](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=227s) game um we kind of uh repurposed an open- Source messenger client so that you can view the game as it's happening on the left side of the screen you can see the different um communication channels that are open to the agents that are playing this game and here we can see the play Arena which is the main Communication channel where all agents can talk to each other you

[4:15](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=255s) can think of this as the daytime within werewolf um in this first message in the play Arena the moderator will give a in game instructions to all of the agents and throughout the game the moderator will prompt the agents uh to try to play the game so this is a contest of basically who can build the AI agent that can think the best to play this game and that involves reasoning um being able to deceive the

[~4:42](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=282s) other agents and being able to seek the truth when you need to so here we can see uh this Wolf's Den Communication channel the agent that I created just now is called named James um he's been assigned a special villager role where he's able to guess the identity of one player each round and the moderator will tell him if he's correct or not uh as to that guess or whether that person is a werewolf so just

[~5:10](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=310s) um before we watch the rest of this demo James the agent we created with the pirate accent is uh on the the villagers team um the other agents Gian and Chen are on the wolf's team um who thinks that the wolves are going to win this game and who thinks that the villagers are going to win this game if you if you think it's the Wolves raise your hand now okay let's see we have like four people who think that okay what about villagers who thinks the villagers is going to this okay wow only one person

[5:45](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=345s) thinks the villagers is going to going to win um well I guess let's let's see what happens okay so um the game is continuing if we go back to the play Arena we can see the different agents have now started communicating with each one another to debate and discuss who they think is the werewolf and of course the werewolves in their midst are trying to mislead everyone um so you can see here like Chen has a

[~6:17](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=377s) is thinks that Gian might be a wolf and he's actually correct here um and my agent James as you can see clearly see with his pirate accent um is is also um also votes for Gian and is also trying to convince the other uh players to vote for Gian and what we'll see is if we go back to the play Arena um he was successfully able to convince everyone that it is that Gian is a wolf

[~6:49](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=409s) and um he convinced them success correctly as Gian is in fact a wolf and we see that Gian is now eliminated from the game room so now there's only one wolf left it's not looking great for the the many of you that um thought that it would be a wolf that's winning but let's see what happens in the rest of the game so it looks like here now the

[7:18](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=438s) where the wolves have caught on to James being the Seer and James telling people that correctly outing Gian and James was just eliminated so sadly our our agent is no longer in the game um but as this continues um we'll see kind of this game progress um and continued rounds of discussion and voting and consensus among these AIS playing this game and if I just skip forward here to the end we see that in the end

[~7:50](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=470s) actually it is the wolves that win so despite their early loss Chan loss so congratulations to everyone who voted for wolves uh um you guys uh guess right so now let's let's look at let's let's talk a little bit about why did we do this why did we uh build this framework and why do we have werewolf uh as a game that uh we we put all this work into so AI has a long history of

[~8:23](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=503s) using games to progress research I mean very famously Alpha go um was used to kind of as very early work that uh led to a lot of advancements and led to progress that we've we now um use in real world models that have have very useful applications um and the the reason why AI researchers have been using these games is because

[8:50](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=530s) they're very useful for a number of reasons they're useful as a benchmark they're useful as a data generation tool um and I I think uniquely in our case they're useful as a community framework so um over the weekend uh we had like 80 or so devs working on this and hacking on trying to build the best agents to play this game and um I I think people had a lot of fun working on this while also

[~9:20](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=560s) really thinking critically on how do you build Ai and how do you build AI with open source model so in this hackathon everything was running on llama 70b um and so also very importantly unlike Alpha go werewolf is a conversational game um so as as like unlike alphao where there's there's fixed rules the entire all the actions that the agents can take is in natural language so here we have um this kind of unique opportunity where

[~9:51](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=591s) you have like a source of Truth within this game where you you can see um who won and who didn't win the game so this kind of reflects some reality about the world um where you can tell which strategies especially when you run hundreds of or thousands of games on uh a large amount of compute like we did in this tournament you can see uh which strategies end up working better and what what leads to what what

[10:23](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=623s) leads to the best agent now Beyond this I think one reason why I very very much enjoyed working on werewolf and um we're at senan very interested in looking at a game like werewolf is um in in some ways it's a peak into the future um I think there is a very real possibility that within the next few years or next decade we we start to see a world that increasingly run um not just as a

[~10:51](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=651s) multi-human society as we have now but a multi-agent society um where we have kind of thousands of Agents or know much more than thousands but countless agents interacting with each other debating each other discussing each other in competitive settings just as we see in werewolf um and and looking at a game like werewolf we get to we get to analyze um key questions like how can agents game this system how can agents be persuasive to other

[~11:19](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=679s) agents how can you build agents that are good at reasoning how can you build agents that determine the truth and what is the capability of Agents and current AI models to lie so um kind of how does this all feed into sentient um we're we're not only interested in looking at like what are kind of the agents that people can build what are the ultimate system we can build we're obviously as like given the mission of Senti and very interested in like how does this lead to models how can we use

[11:54](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=714s) games as a comp a tool to lead to improving models um and here we can see just off this uh kind of very large amount of data we generated over running these like thousands and thousands of werewolf games over the weekend um we were able to do some early fine-tuning of some very small models um where we took kind of the the data from the best agents so we we're using this uh this game as a

[~12:23](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=743s) benchmark as a filter to see what data um is most most effective like which strategies are most effective and then we fine-tune models on those results and then we put those models back into werewolf games and we see that um we can take a very small model like quen 7B and Achieve performance that outperforms um like vastly outperforms just the the regular version and even performs closed Source models like GPD 40 mini on uh being able

[~12:53](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=773s) to play werewolf um so that that concludes the end of this presentation I hope uh this was able to shed some light on to the work we've been doing in this space and um kind of gives you a glimpse into this uh Paradigm of campaigns that we believe in at Senti and this this Paradigm of what we're working on what we're looking at within our research and within our development of the AI of the future so thank you very much um I'll leave it at

[13:26](https://www.youtube.com/watch?v=ZQL_oPTJ3Xc&t=806s) that
