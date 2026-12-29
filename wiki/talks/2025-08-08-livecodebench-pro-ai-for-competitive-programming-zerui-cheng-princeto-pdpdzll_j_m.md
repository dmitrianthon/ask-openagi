# LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University

[Watch on YouTube](https://www.youtube.com/watch?v=PdpdZLl_j_M) · Open AGI Symposium, UC Berkeley 2025 · published 2025-08-08 · 22:01

- [Zerui Cheng](../speakers/zerui-cheng.md), Princeton University

At the Open AGI Symposium at the University of California, Berkeley on August 4th, we were joined by Zerui Cheng of Princeton University, who introduced LiveCodeBench Pro, the future gold-standard benchmark for testing AI on competitive programming problems. He explained how it measures deep algorithmic reasoning in large language models and why it's already being used by OpenAI, Google, and Anthropic.

## Highlights

Lightly cleaned up from the captions.

> “The solve rate on the hard tier is 0% for any large language model.”
>
> Zerui Cheng. [LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University](../../wiki/talks/2025-08-08-livecodebench-pro-ai-for-competitive-programming-zerui-cheng-princeto-pdpdzll_j_m.md), [0:00](https://www.youtube.com/watch?v=PdpdZLl_j_M) *Contains a claim to check.*

> “They are precise and logical implementers, but lack creative leaps.”
>
> Zerui Cheng. [LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University](../../wiki/talks/2025-08-08-livecodebench-pro-ai-for-competitive-programming-zerui-cheng-princeto-pdpdzll_j_m.md), [8:58](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=538s)

> “Large language models are far better at structured logic than creativity.”
>
> Zerui Cheng. [LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University](../../wiki/talks/2025-08-08-livecodebench-pro-ai-for-competitive-programming-zerui-cheng-princeto-pdpdzll_j_m.md), [1:43](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=103s)

> “Over 40% of failed submissions by LLMs fail on the provided sample inputs, which is five times more than humans.”
>
> Zerui Cheng. [LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University](../../wiki/talks/2025-08-08-livecodebench-pro-ai-for-competitive-programming-zerui-cheng-princeto-pdpdzll_j_m.md), [10:00](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=600s) *Contains a claim to check.*

> “Claims of surpassing elite humans, which is unfortunately not true today, need serious qualification.”
>
> Zerui Cheng. [LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University](../../wiki/talks/2025-08-08-livecodebench-pro-ai-for-competitive-programming-zerui-cheng-princeto-pdpdzll_j_m.md), [13:42](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=822s)

> “LLMs make 64% more conceptual errors than humans, yet make 63% fewer implementation mistakes once the logic is correct.”
>
> Zerui Cheng. [LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University](../../wiki/talks/2025-08-08-livecodebench-pro-ai-for-competitive-programming-zerui-cheng-princeto-pdpdzll_j_m.md), [10:00](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=600s) *Contains a claim to check.*

> Interviewer: “Have you tried increasing pass at 1,000? 10,000? 10 million? Does it ever pass?” Guest: “We haven't tried yet because we don't have enough funding.”
>
> Zerui Cheng. [LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University](../../wiki/talks/2025-08-08-livecodebench-pro-ai-for-competitive-programming-zerui-cheng-princeto-pdpdzll_j_m.md), [15:39](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=939s) *Contains a claim to check.*

> “Creative insights and observations remain uniquely human strengths.”
>
> Zerui Cheng. [LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University](../../wiki/talks/2025-08-08-livecodebench-pro-ai-for-competitive-programming-zerui-cheng-princeto-pdpdzll_j_m.md), [12:51](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=771s)

> “Editorials and solutions leak online within days after the problems are out.”
>
> Zerui Cheng. [LiveCodeBench Pro: AI for Competitive Programming \| Zerui Cheng \| Princeton University](../../wiki/talks/2025-08-08-livecodebench-pro-ai-for-competitive-programming-zerui-cheng-princeto-pdpdzll_j_m.md), [5:55](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=355s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=PdpdZLl_j_M) Hello everyone and thank you for joining me today at the open AGI symposium. I'm Zor Trin an incoming thirdyear PhD candidate at Princ Princeton University and my advisor is promote. I'm thrilled to introduce live codebench pro our new benchmark for measuring deep algorithmic reasoning in large language models. The effort is the product of a dream team. ICPC gold medalists and world finalists who have faced the hardest competitive programming problems on the planet.

[~0:37](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=37s) Experienced and professional problem setters who craft those challenges and top tier AI researchers whose work collectively span over 10,000 papers with 200,000 citations. This breath of expertise ensures our benchmark is rigorous, fair and grounded in real competitive programming practice.

[0:58](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=58s) Among the authors, Whao, Shan and Pa are also present at the event today. Live Codebench Pro has already gained traction in the community. It has been tweeted by top AI influencers accumulating over a million views on X and was covered in MIT technology review this June. This level of visibility shows the field cares deeply about robust objective evaluation and is a testament to our work. In brief, live codebench pro is a contaminationfree high quality competitive programming benchmark with expert diagnostics.

[1:43](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=103s) Our top takeaways are the first one models lag humans on hardest problems. The solve rate on hard tail is 0% for any large language model. The second one is that large language models are far better at structured logic than creativity. And the third one is that extra rules help a lot in boosting the score. Here is the agenda of the talk today. First, I will talk about motivation. What is competitive programming and why it matters.

[~2:23](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=143s) Then I will analyze current gaps in today's competitive programming benchmarks. After that I will introduce our main results and deep diagnostics in live codebench pro. Finally open questions and Q&A parts.

[2:40](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=160s) First let's talk about what is competitive programming and what makes it unique in RM evaluation.

[2:53](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=173s) Competitive programming fuses advanced mathematics with flawless software implementation. Think of neat code on extreme steroids. Pure algorithmic reasoning with no guessing. The problems span math algorithms and data structures. And success in competitive programming demands both deep mathematical insights and perfect code. Then let's briefly talk about why competitive programming is perfect for AI evaluation. Solutions of competitive programming tasks are usually evaluated on online judges which provide 100% objective fully automated evaluation and there is no subjective grading.

[~3:39](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=219s) Unlike many AI benchmarks, there is no ambiguity in competitive programming, the solution either process all hidden test suites under strict time and memory constraints or it doesn't. And this makes competitive programming an ideal arena to truly test AI reasoning. And it is virtually impossible for a lucky guess to sleep through thanks to the exhaustive test suites which forces genuine reasoning not random chance.

[4:18](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=258s) Live codebench was the first widely adopted competitive programming benchmark and it has quickly become the go-to benchmark for Google openai and anthropic. It shows that competitive programming has become the def facto standard for measuring deep algorithmic reasoning in industry. As Olympia medalists who are more proficient in competitive programming, we raise the following question. Is live codebench already good enough? And our answer is not quite. We have summarized the limitations of live codebench as follows. First, low differentiation.

[5:04](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=304s) Top revenue models cluster around 80% solve rates while long resing baseline models clear over 65%. This narrow gap leaves little headroom for ranking models beyond a rough tearing. Second, no human baselines or detailed diagnostics. We also like dered direct comparisons to humans in live codebench. What does an 80% solve rate really mean? Is it superhuman or just average for a CS undergrad? Without comparison to humans, we cannot calibrate model abilities meaningfully. And without diagnostics, we cannot pinpoint where models succeed or fail relative to human experts.

[5:55](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=355s) Third, data contamination and liveless concerns benchmarks claim liveless by updating tasks every three to six months. But editorials and solutions leak online within days after the problems are out. So toss can script answers from the internet, inflating scores, obscuring true reasoning ability and undermining claims of real-time evaluation. Then let's take a quick glance at our solution live codebench pro that solves these limitations. To fix these issues, live codebench pro offers 584 highquality problems from code forces, ICPC and IO realtime capture and evaluation before any public solutions appear.

[6:48](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=408s) Biancian Lo ratings directly comparable to humans. Fine grain medalist crafted annotations of algorithmic categories and failure modes. Zero lead code content only the hardest and contamination free challenges are included in the benchmark. They pres they represent the boundaries of human intelligence in algorithmic reasoning. In live codebench pro problems are stratified by Lo ratings which means a contestant with the L rating can solve the task with 50% chance in expectation.

[~7:24](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=444s) And there are three tails in our benchmark. The first one is easy tail. These are problems with all rating smaller or equal to two 2,00 and worldclass competitors can usually solve these problems within 15 minutes. The second one is medium tail with all rating between 2,000 and 3,000. They usually combine multiple algorithms and require non-trivial reasoning. And the last is the hard tail which are problems with strictly more than 3,000 LO rating which corresponds to top 0.1% of contest participants. And some of the problems in this t remain unsolved in live contests.

[8:12](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=492s) Then let's do a quick reality check on the model performance. Here is where state of the art large language models stand. The best model also mini high has 53% pass one on medium tier. No models can solve even a single task in the hard tier. And the Lo rating of the best model O4 minihigh is 2116 which ranks around top 1.5% among human contestants. And in short significant gap remains to human grandm levels especially without explorators.

[8:58](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=538s) Headline numbers trigger deeper questions. Where do models excel and where do they break down? Then let's dive in. Let's dive deep into the diagnostics. First we categorize all problems by cognitive demand. The first one is knowledge heavy which usually require templates and deep understanding of algorithms and data structures for example segment trees and first fal transform. The second one is logic heavy which usually demands stepbystep derivations for example dynamic programming and compilatorics.

[~9:39](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=579s) And the third one is observation heavy which usually depend on a insights that collapse the search space for example grad algorithm and constructive tasks. Each category tests different cognitive abilities and represents distinct challenges for AI reasoning.

[10:00](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=600s) Let's first take a look at the skill spectrum of RMS. Plotting model rating across categories shows clear separations. Models excel on logic heavy and log and logic heavy tasks but cluster lower on observationheavy ones. LLMs are strongest on segmentaries, dynamic programming and compilatorics, but they are weakest on grey game theory, interactive tasks, and casework. They are precise and logical implementers, but lack creative leaps.

[~10:39](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=639s) Furthermore, our expert team performed a line by line analysis of 125 failed 03 minute submissions versus humans with similar ratings. And the findings are LLMs make 64% more conceptual errors than humans misidentifying the right algorithm yet make 63% fewer implementation mistakes once the logic is correct.

[11:07](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=667s) Also over 40 40% of failed submissions by RMS fail on the provided sample inputs and outputs PS which is five times more than that of humans highlighting missing self verification and a clear area for improvement. On top of that we find out that that multiple attempts matter for all medium medium pass at one yields around 1793 LO which is comparable to top 5% humans while P at 10 jumps to 2334 LO rating which is comparable to

[~11:48](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=708s) top 1% humans which is a huge performance gain. Most performance gains are made on observationheavy problems by multiple attempts because guessing and testing different hypothesis without rigorously proving can help.

[12:04](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=724s) However, it's notable that hard tail solve rate remain at 0% even with peret 10 showing the lack in foundational cap capabilities of solving really difficult tasks. Also, it's worth noticing that even with peret 10, there is a significant 400 point gap to the rating reported by OpenAI model card and it highlights the power of external access and web search explain the remaining 400 LO gap. Compilation checks, sample testing, brute force validation and solution lookup all shortcut native reasoning and again highlights the importance of liveless in evaluation.

[12:51](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=771s) Without tours, native reasoning limitations become apparent and with tors models can iteratively debug and improve solutions. Finally, we compare deep R1 versus V3 and Claude 3.7 solid reasoning versus non-resing which reveals where explicit reasoning provides gains huge gains in compilatorics and data structures but minimal or even negative gains in observation heavy categories. It shows that current reasoning methods excel at structured logic but fall short on creative insights. Finally, let's briefly summarize the key implement the key implications from our findings.

[13:42](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=822s) The first one claims of surpassing elite humans which is unfortunately not true today need serious qualification models excel at implementation precision but not superior reasoning. Creative insights and observations remain uniquely human strengths. Claimed high performance largely driven by to augmentation not reasoning breakthroughs and there is still significant room for improvement in each case handling and algorithmic creativity. And finally for evaluation genuine liveli is very important for future benchmarks to distinguish native reasoning from to use. In short, the gap to human grandmaster levels remains significant, especially in areas demanding novel insights and creativity.

[14:32](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=872s) Then let's talk about open questions and start the discussion. Here is the road map for what's next in our project. Problem creation. Could AI craft novel hard algorithmic problems and how would we ensure their rigor? Model self-improvement. How might we enable models to test, critique, and refine their own solutions without human in the loop? And finally, a recursive RL framework. What would an end toend loop of problem creation, evaluation, and targeted improvement look like in practice?

[~15:08](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=908s) And that concludes the talk today. And thank you everyone for your attention. I hope you have all enjoyed the exploration of live codeb pro with me and if there are any questions.

[15:23](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=923s) \[Applause\]

[15:29](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=929s) » Yeah, please

[15:39](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=939s) » very interesting work. Um you said that the at hard pass at 10 was still zero. Oh yeah.

[15:45](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=945s) » Have you tried increasing pass at 1,000 10,000 10 million? Like does it ever pass?

[15:50](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=950s) » We haven't tried yet because we don't have enough funding.

[15:56](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=956s) » But how high did you try just 10 or?

[15:58](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=958s) » But intuitively I don't think it will be true because we believe it is the lack of foundational capabilities that lead to the 0%. or otherwise the the sol would be no but not exactly zero. Yeah. Were you able to analyze the failure modes for uh for uh like AI failures effective algorithmic mclassification boundary analysis and stuff like that? Do you have further insight into that especially for the hard problems? Um sorry could you please repeat?

[16:38](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=998s) » Yeah. Did you analyze uh failure modes?

[16:41](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1001s) » Yeah.

[16:42](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1002s) » In like hard problems why AI failed.

[16:45](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1005s) » Um

[16:46](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1006s) » is it reasoning particularly algorithmic miscalcification boundary case analysis or any other thing?

[16:54](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1014s) » Thank you.

[16:54](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1014s) » Yeah. Um for all the hard problems the reasons for failure is conceptual errors. They cannot identify the correct algorithm let alone implementation parts. Gotcha. So mostly algorithmic misclassification was the reason.

[17:10](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1030s) » Yeah. And I and from our analysis, AI is very weak at identifying the correct algorithm compared with humans at the same level. Yeah.

[17:22](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1042s) » Thank you.

[17:34](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1054s) Um, this is very interesting work by the way. Um, so some people say that, you know, the human can't beat the AI, which is what we're seeing here.

[17:45](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1065s) » Yeah.

[17:46](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1066s) » And, you know, my question is, what if you allow the human and the AI to combine? Obviously, you're going to get a better score than the human being. Can you set that as a benchmark and then have the AI beat that?

[17:58](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1078s) » I I I think that that is already the case in some competitive programming platforms. Some humans, for example, top 5% humans use AI to help them in contests.

[18:12](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1092s) » The human that you hear, they're already using AIS.

[18:15](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1095s) » Yeah. You know, in our project, the humans are not using AIS. The humans are experts who diagnose where AI do where AI is better and where AI is worse. And if we combine them together, I think AI is very powerful at implementation. So once human gets the correct algorithm right, AI will take it will take AI a much shorter time to implement it correctly than let human write it.

[18:47](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1127s) » Shouldn't that be the benchmark? Um yeah I I think that is the best that any human beings combined with any machines in the world that can do for now. Yeah.

[19:05](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1145s) » Uh one more question does these um benchmarks generalize like uh given different programming languages and stuff like that? Did you did you test this in one particular language? Did you try to apply the other ones?

[19:18](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1158s) » Um, we let AI select its favorite language. Usually competitive programming is done in C++ or Python. And for hard problems, sometimes C++ is better because there is more there's more high quality data in C++ in competitive programming.

[19:37](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1177s) » So just just to understand better understand. So the selection itself was also decided by the agents in this case.

[19:45](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1185s) » Yeah. We let AI select his favorite language to

[19:48](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1188s) » and did you try to basically address maybe use another language as well like just just you know did you did you try to

[19:57](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1197s) » we haven't do it systematically but from my experience with AI whether it uses C++ or Python doesn't matter because it scale of implementation is already very strong

[20:13](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1213s) » yes statistical right like Depending on the training training data available, it might actually change things. All right. Thank you.

[20:19](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1219s) » Yeah. Thanks.

[20:23](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1223s) » Okay. Maybe one more question.

[20:35](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1235s) » Hi. Uh nice work. Uh I have one uh quite detailed question. So I see one your slides showing the gap between the uh R1 and V3 and you mentioned that uh for some uh for some greedy or uh game series theory the observation heavy uh related uh topic uh problems uh there's no too much games

[20:57](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1257s) » actually it's quite counter to my intuitive um because you know for the reasoning model and the non-reason model usually in their paper they mentioned that the reasoning actually activates um there are abilities to um summarize to do a self-reflection and to come with some new ideas but actually it looks like it's not do you have any intuition on why this happens um I I think for the observation problems which which usually doesn't have a very high

[~21:30](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1290s) allo rating they require some observations or some or some intuitions but these are not easy to find a very generic pattern in it. So that's why AI although with a lot of data but can cannot identify the patterns and the underlying observations. Yeah.

[21:50](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1310s) » All right. I think those are all the questions. Thank you again Zerui for a wonderful talk. Thank you.

[21:55](https://www.youtube.com/watch?v=PdpdZLl_j_M&t=1315s) » Thank you. And here is my contact information. Say thank you so much.
