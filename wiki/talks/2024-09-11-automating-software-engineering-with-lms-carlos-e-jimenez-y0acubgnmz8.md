# Automating Software Engineering with LMs \| Carlos E. Jimenez

[Watch on YouTube](https://www.youtube.com/watch?v=y0acuBgNMz8) · Open AGI Symposium, Columbia University 2024 · published 2024-09-11 · 22:33

- [Carlos E. Jimenez](../speakers/carlos-e-jimenez.md), Princeton University

A key session on the automation of software engineering using Language Models (LMs), presented by Carlos E. Jimenez from Princeton University. Slides credit: Ofir Press (Princeton). This talk was part of the Open AGI Symposium, held at Columbia University.

## Highlights

Lightly cleaned up from the captions.

> “Humans benefit from good user interfaces, and language models need effective prompts. We're arguing that agents need good interfaces as well: the agent-computer interface.”
>
> Carlos E. Jimenez. [Automating Software Engineering with LMs \| Carlos E. Jimenez](../../wiki/talks/2024-09-11-automating-software-engineering-with-lms-carlos-e-jimenez-y0acubgnmz8.md), [13:46](https://www.youtube.com/watch?v=y0acuBgNMz8&t=826s)

> “For humans it doesn't really matter if I press J a thousand times, but for a language model you have to pay for every single time.”
>
> Carlos E. Jimenez. [Automating Software Engineering with LMs \| Carlos E. Jimenez](../../wiki/talks/2024-09-11-automating-software-engineering-with-lms-carlos-e-jimenez-y0acubgnmz8.md), [13:46](https://www.youtube.com/watch?v=y0acuBgNMz8&t=826s)

> “It gets nothing back. So it tries exactly the same command again, because why not.”
>
> Carlos E. Jimenez. [Automating Software Engineering with LMs \| Carlos E. Jimenez](../../wiki/talks/2024-09-11-automating-software-engineering-with-lms-carlos-e-jimenez-y0acubgnmz8.md), [9:12](https://www.youtube.com/watch?v=y0acuBgNMz8&t=552s)

> “Language models will frequently make very stupid searches.”
>
> Carlos E. Jimenez. [Automating Software Engineering with LMs \| Carlos E. Jimenez](../../wiki/talks/2024-09-11-automating-software-engineering-with-lms-carlos-e-jimenez-y0acubgnmz8.md), [15:20](https://www.youtube.com/watch?v=y0acuBgNMz8&t=920s)

> “With the terminal only, accuracy on SWE-bench is only 5%.”
>
> Carlos E. Jimenez. [Automating Software Engineering with LMs \| Carlos E. Jimenez](../../wiki/talks/2024-09-11-automating-software-engineering-with-lms-carlos-e-jimenez-y0acubgnmz8.md), [12:15](https://www.youtube.com/watch?v=y0acuBgNMz8&t=735s) *Contains a claim to check.*

> “SWE-bench is probably going to be saturated very soon. A lot of the simpler software engineering tasks will be automated, and humans move to work on bigger features and more substantial problems.”
>
> Carlos E. Jimenez. [Automating Software Engineering with LMs \| Carlos E. Jimenez](../../wiki/talks/2024-09-11-automating-software-engineering-with-lms-carlos-e-jimenez-y0acubgnmz8.md), [19:55](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1195s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=y0acuBgNMz8) my name is Carlos MZ I'm a PhD student at Princeton University so more Princeton people of course um yeah so the title of my talk is automating software engineering with language models and I want to think first about one of the most popular like paid applications of language models um and also one of the most early um use cases of these very large models and that is GitHub co-pilot so I'm assuming a lot of people around

[~0:27](https://www.youtube.com/watch?v=y0acuBgNMz8&t=27s) here are are programmers and GitHub co- pilot basically what it does if you're not familiar is as a programmer you can begin to program um you can begin like coding in in in a part of a file and you can start programming a function and GitHub co-pilot can like complete that function or make some suggestions about the remainder of of what you're trying to code and that's really cool but co-pilot fundamentally is this kind of assistant

[~0:55](https://www.youtube.com/watch?v=y0acuBgNMz8&t=55s) technology uh it's really just helping programmers it's not not quite um it's just making suggestions or recommendations and so I think a very interesting question that a lot of people think about is with these AI systems is what if we could do something a little bit more autonomous that's um more than just an assistant but actually uh a real software engineer or kind of approaching some real autonomous problem solving as opposed to just making suggestions and

[~1:22](https://www.youtube.com/watch?v=y0acuBgNMz8&t=82s) so uh to answer this question of whether we can do software engineering with AI systems uh first we have have to formalize what we mean by

[1:32](https://www.youtube.com/watch?v=y0acuBgNMz8&t=92s) that so Define the task of software engineering and then we have to try to solve it and then at least have some proof of concept of that it's possible to do this so um yeah so first software engineering to put it very uh simply maybe overs simply um consists of fixing bugs and developing features and so um right now we'll focus on fixing bugs and this is a pretty formalized process in the open source uh software

[~2:02](https://www.youtube.com/watch?v=y0acuBgNMz8&t=122s) development ecosystem uh GitHub is an extremely popular platform and so people can in an open- Source software repository people can submit a bug report or some kind of problem with your software and it looks like something like this and um that's the kind of first part and somebody can make a uh somebody with the right expertise can essentially make a to that software and write the code that fixes the problem and as part of that solution

[~2:32](https://www.youtube.com/watch?v=y0acuBgNMz8&t=152s) there's going to be a the code that actually solves the problem and then there's also going to be some tests uh in a well-maintained or or documented kind of case there are going to be some test that make sure that future versions of the software respect those particular the expected behavior and so this is we can directly turn this into a benchmark um and if we Define software engineering in this way way um yeah so first let's think about what

[3:04](https://www.youtube.com/watch?v=y0acuBgNMz8&t=184s) a benchmark is uh benchmarks are essentially how we evaluate language models and they're a very important part of language modeling because um uh it helps us kind of progress uh um and understand like the capabilities of of these types of systems and so a benchmark is in the most basic kind of sense a collection of question answer Pairs and here's a very simple example if we're do doing evaluation on like multiplication which sometimes people do with

[~3:32](https://www.youtube.com/watch?v=y0acuBgNMz8&t=212s) language models um and a big part of natural language processing research today is building new benchmarks and that's just because they let us see what understand what language models are good at or bad at and as especially as as language models are very um are used by by millions of people around the world uh it's critical that we understand like what people should be using them for and what they really should be trying to uh not

[~4:00](https://www.youtube.com/watch?v=y0acuBgNMz8&t=240s) do um and it also lets us compare language models and let people choose the language models that's that's best for them or that has the particular capabilities that they're looking for and so existing benchmarks are getting saturated uh if you look at some of the most recent um impressive numbers from from anthropic uh a lot of these in particular if we look at this kind of code uh entry here we have 92% on this code uh Benchmark and just across the board comparing performance on these really really high uh performing systems

[4:35](https://www.youtube.com/watch?v=y0acuBgNMz8&t=275s) becomes more difficult um and it's so it's critical to kind of keep uh building language model uh sorry building evaluations and benchmarks that can really test the frontiers of the language model systems that we have today and so back to making a software engineering Benchmark we have the question and that's this bug report somebody submitted on GitHub and we have the answer and that's the pull request and that's mostly what you need from for for building

[~5:06](https://www.youtube.com/watch?v=y0acuBgNMz8&t=306s) a benchmark but there's actually a lot of different ways that people can write programs and so in some cases with like multiplication there's kind of one exact answer um but in programming you can you can sort a list in many different implementations or just there's a lot of different ways you can fix these types of bugs and so instead of comparing just the code generated to the reference code uh we can verify with our tests so

[~5:37](https://www.youtube.com/watch?v=y0acuBgNMz8&t=337s) software engineering has a very rich testing framework and a lot of uh a lot of like tradition of of building in test to evaluate how language uh how uh software like behaves and changes over time and so we can take that P you know from the same pull request we can take those tests and use that to evaluate language model generated code and that goes into our project s bench um which was uh published in um I

[6:09](https://www.youtube.com/watch?v=y0acuBgNMz8&t=369s) CLE last this year and so we Benchmark AI systems using like real bug reports from online uh open-source software repositories and um this is very different from like the traditional type of coding evaluation most of those problems are extremely isolated and this is an interesting use case because it's taking like kind of real um we we start with an issue and a whole code base and by a whole code base I mean an entire code base

[~6:38](https://www.youtube.com/watch?v=y0acuBgNMz8&t=398s) with thousands of lines of code and hundreds of files and we're somehow going to feed this to the language model and the language model is now going to generate the pull request or generate the fix and then we can evaluate that against our unit tests and so this is a a pretty elegant system in why coding evaluating code is is kind of a unique um use case in in language modeling and so there are hundreds of

[~7:08](https://www.youtube.com/watch?v=y0acuBgNMz8&t=428s) thousands of lines of code and hundreds of code files but usually the edits are really small there's only one or two files or or lines that need to be edited and so how do we think about building a system that can solve top problems like this so today the best language model can really really only taken around 100,000 or 200,000 words at once and now we have the issue text which is a couple hundred words and then the repo which can be like millions of

[7:41](https://www.youtube.com/watch?v=y0acuBgNMz8&t=461s) of tokens of context and we want to think about how to put this into the language model so one of the simplest Solutions which is very common use case for for certain applications is retrieval augment to generation and we can try that with s bench um we can essentially just ret R some of the files that are that we think are relevant feed that to the language model and then try to generate fixes to those files

[~8:09](https://www.youtube.com/watch?v=y0acuBgNMz8&t=489s) and we see at least at the time that we evaluated this um the best performing model was still just a few you know very low performance and this is very different from like the 90% performance on the old coding benchmarks that we had and so even if we assume that we have perfect retrieval systems um there still the upper bound of performance is is is not super high um and so additionally this is also not really

[~8:37](https://www.youtube.com/watch?v=y0acuBgNMz8&t=517s) like the way that software Engineers program by just doing you know file retrieval like this and so um how can we think about getting language models to interact with uh the environment and the world the way that a software engineer would in particular how can they run code debug their own code and recover from you know their own edit Generations and so that goes into our next project which wasu agent um that was released earlier and is under review now and essentially what we want to do is we want to take an existing language model

[9:12](https://www.youtube.com/watch?v=y0acuBgNMz8&t=552s) like a chatbot and we want to turn this into a you know a software engineer and so it's going to be a dialogue but instead of a human and a language model talking like in a chatbot we're going to connect a language model and a computer um and so it looks something like this where the computer has some description of the bug uh the language model is going to generate some actions the computer is going to

[~9:37](https://www.youtube.com/watch?v=y0acuBgNMz8&t=577s) respond and so on and so the general setup is that every turn we have a thought generated by the language model and then describing what it wants to do and then an action that actually is like a real command that's going to be executed on the computer and then the computer is going to respond with just whatever output comes out and so that's the general idea so I want to give real quick like or for a

[~10:03](https://www.youtube.com/watch?v=y0acuBgNMz8&t=603s) lot of this I want I want to look really kind of deeply at what exactly it looks like and so one of the S one of the most naive things you can do is just take like a Docker container and have a shell running on that and then you take a language model like ChatGPT or whatever and you just pipe the you know directly pipe them into each other uh and if we think about just that

[~10:29](https://www.youtube.com/watch?v=y0acuBgNMz8&t=629s) directly um then yeah so let's think about building this type of system so first we start off with like setting the uh the the system message for the language model we're telling it that it is uh programming in

[10:42](https://www.youtube.com/watch?v=y0acuBgNMz8&t=642s) a computer and has access to all of these you know different commands or all the commands that it wants to use um that are typical uh typical shell command like shell utilities and then it's going to be um executing commands using the syntax not that important um and so we input the bug report which we just give directly to the language model and now um so this I believe is chat is gp4 uh working on our

[~11:09](https://www.youtube.com/watch?v=y0acuBgNMz8&t=669s) system so gbd4 looks at this issue and it wants to find this this function and so it does something pretty reasonable it does GP for like the definition of this of this function looking for where this function is defined and just the direct output from the link from the from the system is just the system prompt um which gives nothing is is the uh the U the shell prompt and then so it tries exactly the same

[~11:36](https://www.youtube.com/watch?v=y0acuBgNMz8&t=696s) command again because why not um and of course you get nothing uh and So eventually it kind of figures out that oh I can change my command a little bit and then now I get the actual response and so after a few turns it uh it finds the CL it finds the file that it once and now it found where that class is in this file and now it needs to to look at the file to

[~12:03](https://www.youtube.com/watch?v=y0acuBgNMz8&t=723s) to read the code and and and see what what the class looks like and so what it does is it it cats the whole file and this is a problem because um

[12:15](https://www.youtube.com/watch?v=y0acuBgNMz8&t=735s) that file could be like 10,000 lines or something and now you have all this context you have to pay for it's very expensive you're going to run out of context very soon uh and so um that's one problem with just like trying to work in a terminal um another issue is that editing is is also very difficult for language models to do um some things that it can try to do is like if we just are

[~12:42](https://www.youtube.com/watch?v=y0acuBgNMz8&t=762s) working in the Shell is uh say Echo a echo a string into a new file um which obviously is is kind of crazy um uh other times it can do s or or other tricks but in general if you're just working in a shell without the kinds of nice tools that we use it's very difficult to actually program and so with the terminal only this type of system the accuracy performance on sweet benches is only 5%

[~13:09](https://www.youtube.com/watch?v=y0acuBgNMz8&t=789s) and so um some of these problems is that like just navigating and looking at files is is difficult with the built-in types of systems that we have for uh in the Shell that that AR that are available to it editing files is very difficult and then there's just like a lack of of kind kind of structure to this interaction and so how do we humans program um in the beginning we had uh or around when Unix

[~13:36](https://www.youtube.com/watch?v=y0acuBgNMz8&t=816s) was was kind of first developed we had stream editors which allows people to edit code very low level this is not an easy way to program

[13:46](https://www.youtube.com/watch?v=y0acuBgNMz8&t=826s) there's a reason you don't use this anymore um then was the development of screen editors which are a lot more um are a lot more interactive a lot better to use and then finally we have like super powerful idees that have all these fancy tools and get a co-pilot generating the code for us anyways uh and so humans just the way that humans like benefit from these impressive new user interfaces um and the way that language

[~14:14](https://www.youtube.com/watch?v=y0acuBgNMz8&t=854s) models need uh effective prompts to actually work effectively um we're arguing in this paper that agents need good interfaces as well that we call ACI this agent computer interface and um essentially what that the analogy that we're trying to play here is that at least at this moment in time language models are not very good at directly using human based applications like apps made for humans like there's no multimodal model that is just good enough to

[~14:43](https://www.youtube.com/watch?v=y0acuBgNMz8&t=883s) just plug you know vs code into and um and so in order to get in order to get there we have uh we want to build Special applications that language models can use and there's a lot more that goes into it in terms of like Building Systems that design around the strengths and weaknesses of these types of of these types of models and so um I want to think very briefly of why language models can't just use Vim or vs code um if you just think about Vim if anybody uses it uh there's so many like

[15:20](https://www.youtube.com/watch?v=y0acuBgNMz8&t=920s) just navigating in Vim requires a lot of like Steps so for humans it doesn't really matter if I click Like You know J L L a thousand times but th those interactions with the language model become very expensive because you have to pay for every single time that you do that and that context can add up very fast um and then of course like there's so much visual details and components that these models are not very

[~15:46](https://www.youtube.com/watch?v=y0acuBgNMz8&t=946s) effective at using and so let's start by designing an interface really quickly um so essentially what it's going to be is going to be it's going to be a terminal and then we're going to have some special built commands and environment feedback that is going to to like you know build a an environment that's friendly for the language model and suited to its particular strengths so these are like a list of the commands that we build

[~16:12](https://www.youtube.com/watch?v=y0acuBgNMz8&t=972s) um in general it's about viewing files searching for contact for searching for for text and then actually making making edits and this is in addition to the general shell so it can it can run its own commands do its own testing do kind of you know generate its own um it can it can really execute almost any anything that's not uh uh doesn't timeout or something and so the file viewer looks like this um again we

[~16:39](https://www.youtube.com/watch?v=y0acuBgNMz8&t=999s) add a lot of these kind of details about like how many lines are in the file we prepend the the file numbers to each of the lines to help it navigate and understand where things are um and

[16:52](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1012s) it can kind of like move around and scroll up and down just the way you would expect uh we only show 100 lines at a time Time by default you can change this a bit if you want but and the reason for that is that typically most of the time you need to make an edit you don't need to see the whole file um you only really want to see very specific relevant parts of the file

[~17:19](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1039s) uh and this just in some cases there are a lot of files that are like tens of thousands of lines and actually trying to feed that can be distracting or expensive and there's a lot of drawbacks and so um uh other tools is things like search so why is search there's existing search commands built into like these utilities and one of the reasons one of the problems with that is that language models will frequently make very

[~17:46](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1066s) stupid searches so if it just looks for like dea or something it'll come back with 5,000 results and that's very useless um and there's just a you know so we built some uh some tools that that uh kind of help them Model come along with with searching more effectively um and then lastly is the edit and so uh these edit command it just again it allows language models to kind of edit chunks of line at once in an open file without having to like rewrite the whole file or write you know more complicated um uh like edit commands and

[18:22](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1102s) so um we found that this works effectively rather effectively because language models tend to like generating kind of chunks of code at once like a like a logical block like an if block or a whole function or something um so and then lastly we have tools to help people help the language model recover for mistakes and so simply we have like we can build in linters to help the model make mistakes so just as if when

[~18:50](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1130s) you're programming and you accidentally you know have a typo um that says hey that variable is not you know is not defined maybe it gives you a red squiggly in your in your IDE um we can do that as well with language models and we find that it dramatically helps them improve performance as well and so if we take it like the non-interactive inter uh system which is like the rag with gbd4 we can get 2.5%

[~19:18](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1158s) accuracy and with s agent we get quite a lot more um we can improve that quite a bit 13% accuracy and even now with like the best performing kind of agent model um that we've tested uh Claude 3.5 we get up to 18% accuracy and so clearly these interactive systems um these language models with the right kind of scaffolding and tools um are are capable of doing a lot better and so that's we agent and um it sounds very simple uh but what I kind of want to I think part of the the the reasoning behind this is

[19:55](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1195s) that despite the fact that language models were trained on like tons and tons of bash code and like all of this you know like sorry it was trained on a bunch of um on a bunch of bash scripts and commands and it understands and it seen so much of that documentation and understands what those are it it uses these kind of custom this custom framework more effectively than if it was just to use those commands and

[~20:26](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1226s) so I think uh so the thesis here is that like building these interfaces specifically for language models that um because they're kind of unique users in a way um is is is necessary at least at at this point in time because uh um yeah for all of those reasons I said and so um a high L flow overview and S agent just the beginning uh it still can't like write its own tests very effectively it can't

[~20:58](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1258s) solve anything super complex in like multiple more than one or two files um and it can't you know really kind of add or develop big new features um for various reasons and so uh there's a long road ahead for making software engineer or like building the these automations uh to software engineering and we think that good benchmarks will will obviously improve performance uh we will drive the

[21:26](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1286s) community to improve performance on these on these types of problems and so I think sbench is probably going to be saturated very soon um we already have like you know per models improving performance um probably every couple of weeks we get new like big you know some startup or something um trying to to push the the label on or the envelope on onu agent or on S bench and um and yeah as this improved like I

[~21:56](https://www.youtube.com/watch?v=y0acuBgNMz8&t=1316s) think a lot of the simpler kind of software engine ing tasks will will be automated by these types of systems um all humans move to work on on like bigger features more substantial problems and and so on and so that concludes my uh my presentation and you can like these are both obviously open source things uh the best models so far are obviously proprietary um and so uh but you can like play around with s agent build your own interface to whatever tools you want to use um um in in GitHub so thanks
