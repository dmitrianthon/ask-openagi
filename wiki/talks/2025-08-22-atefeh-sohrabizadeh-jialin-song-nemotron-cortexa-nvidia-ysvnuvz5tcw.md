# Atefeh Sohrabizadeh & Jialin Song \| Nemotron-CORTEXA \| Nvidia

[Watch on YouTube](https://www.youtube.com/watch?v=ysvNuvZ5Tcw) · Open AGI Symposium, UC Berkeley 2025 · published 2025-08-22 · 22:14

- [Atefeh Sohrabizadeh](../speakers/atefeh-sohrabizadeh.md), Nvidia
- [Jialin Song](../speakers/jialin-song.md), Nvidia

Atefeh Sohrabizadeh & Jialin Song present Nemotron-CORTEXA at the Open AGI Symposium at UC Berkeley.

## Highlights

Lightly cleaned up from the captions.

> “LLMs by now are great at solving self-contained coding problems. But real-world software engineering tasks are more than that.”
>
> Conversation: Atefeh Sohrabizadeh, Jialin Song. Speaker not identified. [Atefeh Sohrabizadeh & Jialin Song \| Nemotron-CORTEXA \| Nvidia](../../wiki/talks/2025-08-22-atefeh-sohrabizadeh-jialin-song-nemotron-cortexa-nvidia-ysvnuvz5tcw.md), [0:01](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:01](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1s) Uh hello, thank you for joining us here. Uh I'm ate and today with Jim, we'll be talking about our work uh Neimotron Cortexa. Uh we're from the applied deep learning research group at Nvidia and this is a joint work with uh Mingji Leu, Rojari Roy, Changi, Jonathan Raymond and Brian Katanaro.

[~0:21](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=21s) Uh so the previous talk gave a very nice introduction to suen h and the whole uh reason for that is that we've seen that uh llms by now are great at solving uh self-contained coding problems. Uh but uh real world software engineering tasks are more than that. Uh here uh the challenge is that we have to start uh from uh understanding a an issue description.

[~0:47](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=47s) uh then the model has to navigate the repository understand how each of the uh components connect and uh issue a fix for resolving that issue description and uh even after that it has to uh generate some tests to make sure uh that the issue is correctly resolved. Uh here uh the par uh problem is that uh we are uh dealing with a massive um code bases uh that they have millions of tokens that's far uh beyond

[~1:17](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=77s) the uh context window of LMS and even if we fill the context window with as much uh relevant code as possible uh much of that is uh redundant or even uh misleading uh so here we need a comprehensive system

[1:33](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=93s) uh that I don't know what that uh that um is uh that is capable of doing reasoning has access to uh some uh external tools and uh it can make uh use of uh it can efficiently make use of the uh computational resources at test time. Uh Neimotron Cortexa is our uh approach for doing that.

[~1:56](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=116s) uh and it's uh for enhancing LLM agent a agents for software engineering tasks uh by improving both uh the localization accuracy and uh inducing diversity in the solution generation. Uh our approach has two main stages uh localization and repair. Uh in the localization stage we start by parsing the repository with a custom embedding model uh that helps us to uh retrieve uh the relevant files uh to the issue.

[~2:26](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=146s) Uh then we have a localization agent uh that parses these uh reposi uh the files and it goes uh through them to uh identify the uh relevant functions or classes what we call entities. And in the refer stage uh we combine different contexts with edit formats uh to leverage diversity in uh generating solutions that's helpful for uh in increasing this uh resolution rate uh while keeping costs efficient. And finally we have a series of filtering steps uh to pick the final uh patch. Uh

[3:03](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=183s) Neotron Cortexa topped the leaderboard uh in May uh until COD 4 was released. Um so I mentioned that the main challenge here is scale. Uh the problem is that we cannot uh fit uh these repositories into the context window. Uh our first approach here was to uh just fill the context window with as much relevant code as uh we could. Uh so we started with the faulty file.

[~3:30](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=210s) That's the file that was edited with the uh ground truth solution and we added as much relevant code as uh we could to it. Then we gradually reduced the number of extra files uh to see how it will impact the performance and finally we narrowed down the context to uh the faulty entities that are that the functions and classes.

[3:54](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=234s) And interestingly uh this improved the resolution rate. When we analyzed the uh reason for failed solutions uh we saw that the uh main mistake of the LM is misidentifying the Oracle file or those faulty files. So essentially by uh doing the localization first we have u made the problem easier and it's uh easier for the uh LLM to succeed. That's why we have built our approach around better localization.

[~4:21](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=261s) And there are so many approaches we can do this localization. Uh we can do uh keyword search. Uh but you can imagine that it doesn't have a high accuracy. Uh we can uh parse the whole repository with LLMs. Uh but that can be uh an overkill. Uh and there are agentic flows that um give uh some tools to the model that uh the model can uh navigate the repo uh on its own.

[~4:50](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=290s) uh and it can be uh very effective but the pool of actions are uh too large uh that um we are trying to make it more manageable by combining this agentic flow uh with a a variation of the prompt based h and so for that we have uh started building uh our uh embedding model that's specialized from uh going uh from u code uh issue descriptions uh to the faulty uh locations the parts that needed to be edited to resolve that. Uh basically uh we start by uh chunking the repository

[5:27](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=327s) uh into um uh 450 tokens. Uh and then uh we are going to uh check the similarity of these chunks uh to the issue description. Uh instead of using the original issue descriptions, uh we are using an LLM summary of that because we've seen that uh a lot of times they there can be redundancies in them. Uh so uh we just uh extract the key names uh error messages and stack traces.

[~5:57](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=357s) Uh we have trained this embedding model on top of uh text embedding model and have added uh uh a bunch of code retrieval tasks uh from going uh from um issue descriptions to uh code files or retrieving general uh coding tasks from uh text or code uh queries.

[6:18](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=378s) Uh and this figure is uh comparing the um recall at K uh for the BM25 prompt based approach using the skeleton of the repository and the embedding uh based approaches K here is the number of uh Oracle files for each instance. uh and we can see that uh for the previous embedding uh models uh they struggle to perform well with uh the LLM summaries that can be because there are some mismatches uh between their uh linguistic

[~6:53](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=413s) style of these summaries uh to the training set of those models. uh but our embedding model not only has better understanding of code data uh it can also perform better because these uh LLM summaries uh have reduced some redundancies.

[7:12](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=432s) Yeah. So um I just talk about our uh file localization uh effort. Uh so the step two in the process is what we call entity localization. So uh file localization narrows this uh the problem onto individual files uh but still uh for sweet bench individual files can be thousands of lines which is uh still can be too much context uh for our model.

[~7:33](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=453s) So the step two is to further narrow this down to what we call entity level right. So um kind of think about entity that is a function or a class or a method which is much more targeted uh at a location. uh and uh from the previous slide we know if we provide more targeted edit location we makes the task easier uh for the model to generate uh the correct patch.

[~7:57](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=477s) So um so kind of the the first step to enable this is uh we build this we call a um repository graph uh which is a graph representment of a repository and it contains all the entity and their uh interaction with each other. So here I'm showing you a very simple example of a file that contains uh three different functions and the the functions they have this u call relationship right so so then we build this

[~8:23](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=503s) very toy graph with like the file node that contains each of the function uh as an entity and also there's uh when there's a function calls we have this special edge uh special edge with the type use um to to label that uh as a function calling. So kind of the intuition is um if you use uh idees in your u daily uh development

[8:45](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=525s) you know how useful uh things like uh language server protocols uh like you can look up definition you can u check out okay what's the call hierarchy of a specific function how useful those features can be and this is really to enable the same thing for uh for the agent um that uh uh have this the similar access to those tools.

[~9:06](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=546s) So, so once we build this repository graph, uh we can build a uh localization agent using this graph and as I said, um so we build several tools uh there's three specific tools uh on this repository graph u get definition so that's similar in like for example VS code or cursor you can right click on entity and get definition that show the the source code for that specific entity and get incoming dependency and outgoing dependency that's

[~9:34](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=574s) the u core whole hierarchy part right so get uh outgoing dependency for example is uh for a specific function uh which other functions this function uses uh so that's uh you can get this outgoing dependencies so so once we have this graph and tools um built in then we can can initialize this uh iterative flow uh for this agent so we start with this the same issue description and the the list of top candidate files uh

[~10:01](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=601s) we uh generated from the embedding model and then we prompt the lang language model um to select a start starting list of entities and then we use the graph to fetch uh the source code for this list of entity uh using get definition. After

[10:17](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=617s) the model has seen all the actual source code for those functions, it can decide what the next um tool calls to make. Um and then along the way we're going to further fetch uh more code context for the model to contextualize uh the the bug and the issue description, right? So so during the process as you can imagine when we get more and more entities the context builds up, right?

[~10:41](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=641s) Like kind of that defeats the whole purpose of doing the the thing to begin with is want to narrow context. So we have this specific uh step we call the uh keep as a special command to filter context. So as a model goes along the way um we actually pre uh ask it to filter out irrelevant context um to keep the context window manageable.

[~11:04](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=664s) So we can repeat the process a few times uh and in the end once the model is confident that it has identified the location uh the bug location uh it can end the the process and output actual uh function identity that needs editing.

[11:20](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=680s) So, so we compare u uh this specific entity localization results with agent list which is a very popular u open source um um um kind of scaffold for solving sweet bench um issues. And here we can see with these uh with tools and this localization agent we can get much higher precision recall at identifying the location uh for the bug which is going to be crucial for the next step when we want to generate uh the

[~11:48](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=708s) patch that fix bugs and like we employ a specific technique to scale like kind of the the access of scaling for compute is we employ this we call aging ensemble. So the the the flowchart I showed you you can plug in any model uh and that instantiate a version of agent.

[~12:07](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=727s) So so in our work we instantiate four different agents with four different models and then in the end we take the simple union of their uh locations as the um the uh location results and you can see here uh I want to draw you specific to the recall column compared to each individual model the assemble gets much higher recall.

[12:29](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=749s) So, so meaning that we identify the the correct location being contained uh in in the in the localization uh localization results and and sometimes even the extra um entities they can still provide very useful contextual information um to to help the model in generating uh generating the right code for the uh next step.

[~12:49](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=769s) Uh so now that we have the right context uh that the LLM can understand the repository uh we can start uh issuing the uh patch. Instead of generating the whole file uh we're just uh gener uh using this uh edit formats. uh search replace format is showing the u actual content of the code with its replacement and uh the edit file format is uh working very similarly except that it shows the uh starting and ending line

[~13:19](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=799s) of uh the uh original content. Um in the beginning uh I mentioned that as we um narrowed down uh the context we saw that uh the uh number of past uh instances increased and you might assume that uh the instances being resolved uh uh by the entity context are a subset of the fight uh file level context but that's actually not the case. uh and uh we've seen that changing the context or edit for format will result in uh different instances being uh resolved uh and they have uh different strength. Uh so like for these three choices that we are

[13:59](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=839s) showing here uh that uh the strength ranges from 19 uh% to 32%. If we take a union of them uh we can resolve uh 40% of them. Um usually uh when people want to do um uh test time compute and uh increase the uh computational resources during uh test time uh they're uh going to pick the best context and um edit format and start doing temperature sampling.

[~14:27](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=867s) Uh but we've seen that if instead we induce uh diversity by changing the context and edit format uh that can increase the number of uh past instances faster. uh like here by generating uh nine solutions we can get uh to the same uh performance of agent list that uh generates 40 solutions.

[14:49](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=889s) Uh and uh since now we are generating multiple patches we have to have a way of uh selecting between them. Uh and for them uh we're using regression and reproduction tests. uh regression tests are uh chosen uh among from the uh existing unit tests in the repository and reproduction tests are generated uh by asking the LLM to uh generating a test that can both change uh check for uh if the issue is uh reproduced uh and

[~15:19](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=919s) if it is uh resolved. uh and after uh this filtering uh with these tests uh we can use uh different voting mechanisms uh either majority voting or LLM voting uh for picking the uh final uh solution and and just uh to recap uh we have developed a code embedding model uh that's uh specialized for mapping um issue descriptions uh to uh their faulty uh code locations.

[~15:45](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=945s) uh we've built an agent on top of that uh that's going to navigate uh these files uh to find uh the uh more granular uh localization uh for this task. And the reason for that is that we saw that once we uh figure out where we should issue the fix uh it's going to be easier for uh the model to uh resolve it. And we've seen that different LLMs, context and edit formats have their own strength. And if we uh leverage this uh diversity uh we can increase the success rate. Uh our model

[16:22](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=982s) uh is released both as a name and is also available on um hogging face under the name nvmed code. H and our code uh will be released very soon.

[16:35](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=995s) » Yeah. So just quickly wrap up u some future directions we're thinking about kind of in general on this coding agent. Um and I think some points are touched on uh in in prior um presentations as well. So so far um the the focus has been on correctness, right? So sweet bench is about passing unit tests.

[~16:55](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1015s) Um but real world is much more than about passing unit tests and also it's much more about uh more than Python programming only. So uh in John's talk uh he also already mentioned the sweep bench multilingual effort right to extend to other languages. uh and there's also similar effort on the multisu bench um and and the other dimension is the kind of other aspects of evaluation right so beyond correctness so there are performance uh you care

[~17:24](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1044s) about how fast your code runs and the security you want to write secure um code and also there are some related ones which involve programming such as data sciences and uh I think this is the the next natural direction to to to to develop um things in there already um works um that's has been kind of um hinting at that direction and the second is uh the RL right so like that's the um the the ne

[~17:52](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1072s) next access of increasing the the base scale um base models capability because um a lot of u the improvements from sweet bench is um directly benefiting from the base models ability and the deepu that's one um

[18:06](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1086s) example that Use RL to improve the the the end to end agents ability to resolve some of the issue. Right? So like in RL the most important thing is uh obviously they have the environment set up but also the the reward what do you provide and that kind of um ties into my previous slide in terms of saying okay like what kind of the objective you want to optimize right so there you can define the reward

[~18:38](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1118s) by um to to kind of inject domain knowledge and to guide the learning process um and and finally the the last thing is algorithmic challenges um for example like open hands which is another very popular agent scaffold uh a single trajectory can goes uh up to 100 steps. So it's a very long horizon task and the long horizon reinforcement learning in general is a very challenging task um because you need to have very efficient exploration for

[~19:11](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1151s) the model to um try different uh solutions and then finally get to the right answer. So, so kind of like there's a lot of challenges in this RL for aging improvement, but um I think like that's that's a natural uh next step uh for the next um uh step function in in in capability increase. Um and with that, that's all for us and uh happy to take any questions. Thanks.

[19:41](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1181s) Thanks for thanks for the presentation. Uh good work. uh for the localization is this a multi- stage uh approach where uh you do some sort of vector search or or does it just single stage where you get the line like the the immediate lines like top k how does this exactly work or vector plus agentic

[20:06](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1206s) » yeah thanks for the question uh yeah so it's a multi-stage so um so we have the file localization which is is using betting model is kind of like the vectors search uh you mentioned and that gives us a list of top relevant files. Um and the second stage uh is the localization agent that narrows down to specific functions. Uh so so that's the the next stage. Yeah.

[20:32](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1232s) » Great. So so in at the second stage do you guys provide any structural information like uh sort of like an a or like enriched augmented information? Is it just

[20:43](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1243s) » you know function boundaries and stuff like that or just

[20:45](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1245s) » yeah that's a very good question. So that's the repository graph we built. Uh so so it is using uh the abstract syntax tree to to parse out specific entities and then use LSP to to steps the connections like calling connection and the containment connection. Um so so the the agent uses as a graph um to to navigate the codebase to to um do the localization.

[21:08](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1268s) » One one last question quickly. Did you did you analyze the the failure modes in the in the localization? Do you have any insights into why this multi-stage approach is failing maybe for the uh false negatives or positives?

[21:20](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1280s) » Um okay, that's a good question. We didn't do very deep analysis on on why but a lot of um is um because it's two stage if the file localization um is inaccurate. for example, the file location doesn't contain the right um um the right uh file uh in in then kind of the agent is looking at the wrong place to start with than it has. Um so that that that that explains a lot of it. Um but I'm sure there are other issues but we haven't um really dived deep into that.

[21:52](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1312s) » Thank you. Probably only have time for like one more.

[22:06](https://www.youtube.com/watch?v=ysvNuvZ5Tcw&t=1326s) \[Applause\]
