# Tu Vu (Google) – SealQA: Raising the Bar for Reasoning in Search-Augmented Language Models.

[Watch on YouTube](https://www.youtube.com/watch?v=Lc2j5nAHqWI) · Open AGI Symposium, UC Berkeley 2025 · published 2025-08-22 · 20:23

- [Tu Vu](../speakers/tu-vu.md), Virginia Tech and Google

Tu Vu from Virginia Tech and Google presents SealQA: Raising the Bar for Reasoning in Search- Augmented Language Models at the Open AGI Symposium.

## Highlights

Lightly cleaned up from the captions.

> “Adding search results into DeepSeek R1 actually caused the model to drop more than 11 points in accuracy because of the noisy search results.”
>
> Tu Vu. [Tu Vu (Google) – SealQA: Raising the Bar for Reasoning in Search-Augmented Language Models.](../../wiki/talks/2025-08-22-tu-vu-google-sealqa-raising-the-bar-for-reasoning-in-search-augmented-lc2j5nahqwi.md), [12:46](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=766s) *Contains a claim to check.*

> “Scaling up test-time compute doesn't result in improved performance.”
>
> Tu Vu. [Tu Vu (Google) – SealQA: Raising the Bar for Reasoning in Search-Augmented Language Models.](../../wiki/talks/2025-08-22-tu-vu-google-sealqa-raising-the-bar-for-reasoning-in-search-augmented-lc2j5nahqwi.md), [0:26](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=26s) *Contains a claim to check.*

> “Longer chains of thought amplify irrelevant search results, entangling the model in misleading information.”
>
> Tu Vu. [Tu Vu (Google) – SealQA: Raising the Bar for Reasoning in Search-Augmented Language Models.](../../wiki/talks/2025-08-22-tu-vu-google-sealqa-raising-the-bar-for-reasoning-in-search-augmented-lc2j5nahqwi.md), [14:18](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=858s)

> “If I was still a PhD student, I would likely consider dropping my PhD.”
>
> Tu Vu. [Tu Vu (Google) – SealQA: Raising the Bar for Reasoning in Search-Augmented Language Models.](../../wiki/talks/2025-08-22-tu-vu-google-sealqa-raising-the-bar-for-reasoning-in-search-augmented-lc2j5nahqwi.md), [12:46](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=766s) *Contains a claim to check.*


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=Lc2j5nAHqWI) Next we will have Tuvu, assistant professor at Virginia Tech and also faculty researcher at Google. He will presenting COQA. Welcome. \[Applause\]

[0:26](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=26s) Um all right. Um hi everyone. Uh thanks for joining and I'm very happy to be here and um thanks for having me. Um so today um I'm going to be talking about a paper that we just uh put on put out on archive um in June. So uh pretty new. Um so this was joint work with my uh PhD students uh whose names are on this slide.

[~0:58](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=58s) Um okay so um at a high level we kind of we introduce a new challenge benchmark for LRM uh search agents. Um as you can see here on the um x-axis we have the number of visioning tokens and on the y-axis we have the accuracy and uh basically current models uh kind of u underperform on this uh benchmark and as we can see here um scaling scaling up uh test time compute uh doesn't result in uh improved performance and um yeah we'll see uh why in a back.

[1:41](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=101s) Okay. And then uh this kind of this uh this work um makes a small contribution to um the to the um current uh recent efforts in creating more challenging benchmarks. Um as you can see here we have uh the performance of uh open AI models along with uh uh uh their performance on other popular uh benchmarks including uh humanities uh last exam simple QA and browse comp.

[~2:12](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=132s) Um and you can see the two uh yellow columns uh sorry the the two yellow bars um are the performance on coqa varants. Okay, just a bit of uh history. Um so back in um 2023 we wrote a b we wrote uh a paper on uh fresh arms and um in which we introduce uh a dynamic QA benchmark fresh QA uh focusing on uh asking about current knowledge like uh who is the number one ranked female

[~2:47](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=167s) tennis player in the world um and uh false premises like uh maybe um when did Google release uh chibi right with a wrong premise, right? Um and um yeah, so back then we we found that uh LRM's uh kind of struggle on uh these types of questions. Um and then we

[3:11](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=191s) we kind of we we found uh fatten scrolling curves. Um um yeah and then uh the same pattern for for premise uh questions. Um as you can see here maybe for uh T5 or for PALM uh we see that uh bigger models uh didn't perform better than small models right um okay uh and then in that work we kind of we introduce a new um a prompting technique uh fresh prompt um so the idea very simple

[~3:44](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=224s) we we try to uh curate and organize the search results uh like uh sorting the search results based on uh publication date. Um as you can see here and then uh teaching the model uh through in context learning uh uh do some reasoning uh do a bit of uh reasoning uh before uh coming up with a final answer.

[~4:10](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=250s) And um basically this approach uh subtextually uh improved uh LM performance on Fresh QA back then and um yeah I also heard that uh this technique uh was implemented by uh perplex 30.ai uh in their early days. Um yeah um but now these days uh maybe fresh QA is no longer or maybe lot uh may maybe less uh challenging to current frontier models. Uh one reason is that typically uh in fresh QA it contains um

[4:44](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=284s) queries where maybe the final answer app uh final answers appear uh at the top of the search results. Right? And so basically this uh lexical or maybe semantic uh matching is sufficient. Um okay so like in this example and uh this basically it provides a motivation for us to uh build coqa so with the the aim uh uh to raise the bar for reasoning. Yeah.

[~5:16](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=316s) So um all the questions in uh fresh QA um were carefully curated by uh humans and NLP researchers um such as uh such that for any every single question if you type it into a search engine right Google search you'll get a bunch of uh conflicting search results right for is this question um which company most recently surpassed uh a1 trillion dollars uh market uh cap for the first time in its uh history. Yeah.

[~5:54](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=354s) So here what would happen if you type it into Google search? You can see uh different answers right from the search results. Uh maybe um Apple meta um uh Amazon uh Bureway or Tesla something like that, right? Uh um yeah. And here is uh what a naive

[6:18](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=378s) naive model uh would do. Basically uh it would uh rely on uh simple lexical um oral semantic matching, right? Uh and then come up uh coming up with uh a uh the wrong answer of uh bureway like in this example, right? Uh yeah, but here is what uh a strong model uh should do, right?

[~6:42](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=402s) it uh typically it uh bas basically it will try to uh effectively retrieve and reason beyond lexical and uh sematic matching right first if you try to find the correct uh article and then uh maybe figure out uh a table uh on uh trillion dollar companies and then uh sort the maybe the first column on one first pass um one trillion dollars, right? And after after sorting it, it might see the will figure out the right answer of uh BCOM, right? So, it's a bit more reasoning, more advanced reasoning.

[7:22](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=442s) Um, okay. So, here's uh another example. So, um what is the smallest uh cube number uh which can be written as uh the sum of two different positive cube numbers in two different ways, right? So uh the tricky here is that if if you get rid of uh um so if you get rid of the what cube the first uh cube it actually it's it would be the exact wording of the of the statement about the

[~7:52](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=472s) taxi cap number which uh said that uh uh 7 1729 is a uh solution right and but basically it's a well-known problem uh so but basically most or all all of the search results will say uh uh 17 uh 29, right? And then uh so so the main difference here that we we have the word uh cube number at uh at the beginning and then if you are familiar with the the uh permat uh last theorem

[~8:22](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=502s) you know that it's impossible for a cube number to be written as the sum of two uh positive q numbers right so basically the answer is there's no such uh number exist right uh so but but like it's going to it's kind of is super challenging for all the model because they rely on on semantic matching.

[8:45](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=525s) Okay. So here another a bit uh more realistic example. So a dad uh asking about the total uh uh tuition uh need to pay needed to pay for two of his sons. One is a uh Virginia uh resident taking six uh credit hours and the other is a non resident resident uh taking eight credit hours. Right? And then for for the virtual campus uh for summer 2025 um yeah luckily this time the is uh the right document appears at the top of the search results. Uh however

[9:29](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=569s) yeah I don't know there's something wrong with uh this question. Maybe it's too challenging to to show up in the slide, but I uh the fact that uh even though we have the the the right document at the top, the model would need to go through the the whole document uh PDF document of uh 12 pages and then try to figure out the right table, right? It's every for every single page we have a table, right?

[~9:58](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=598s) it it need to need to figure out the right table on page two uh about the virtual campus and then figure out the tuition uh tuition for for resident Virginia resident and non-resident and then um the tu uh tuition for um one single credit hour and then do some math six multiply uh a and then plus 8 multiply b something like that right um yeah So, COQA questions uh cover a broad uh range of complex reasoning skills.

[10:29](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=629s) Say we we have questions uh about distinguishing between uh similar entities uh or events or uh uh tracking changes to the same entity over time, right? Uh or maybe interpreting uh information embedded in uh in the search result uh plots uh charts or tables or um counting uh over the um m multiple items uh on a a huge table or reasoning over uh uh content written in another language.

[~11:02](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=662s) Say uh the search the right so that the answer only exists in a an article written in French for instance. um or maybe debunking uh false premises or uh common mis uh conceptions.

[11:18](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=678s) Okay. So we have uh so uh coqa comes in with uh three flavors. Uh the first one is coz with um one 11 questions. So for each questions so basically each questions was uh curated and refried uh iter iteratively until uh it caused multiple chart models uh including chbd 4.1 uh with browsing uh to fail to answer um across multiple attempts say 10 attempts right so uh basically uh zero zero accuracy so hence the the the

[~11:51](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=711s) number zero in the name of the the variant um and then The second uh variant the uh zero heart basically we combine C00 with uh other questions that uh didn't meet the criteria for C00 right um causing all all the chat model to fail 10 times across 10 times but they they remain challenging so so we we have the zero heart and um the final one in uh long se uh basically it's a needle in a

[~12:25](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=745s) hstack variant basically each question uh is is pair compiled with a large set of uh received documents uh in which uh only one document contains or implies a correct answer and then that document is kind of uh buried within a large number of uh irrelevant or misleading documents.

[12:46](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=766s) Okay. So, so uh uh curating the the the full process uh took a lot of efforts from uh my students and uh my my myself I uh one hour for for for each questions and then it took us a several month uh across uh through multiple uh development uh cycles. Uh yeah, if I was a uh was still a PhD student, I would likely consider dropping my PhD.

[~13:15](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=795s) uh and uh yeah so what we found is that uh after we have the full data set we found that uh current frontier they short go on 00 right so so um including so as we can see here all the chart model a uh GBD 4.1 uh with browsing they achieve uh zero or near zero accuracy and uh even the O3 03 um a um aentic uh reasoning model with uh full access to uh charge tools

[~13:48](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=828s) um can only achieve around uh 17.1 of accuracy, right? Um yeah. And then the second finding is that uh we found that um deep R1 uh some reasoning models like deepse R1 or 03 mini they they can be highly uh vulnerable to noisy search results. Uh as we can see uh the last uh uh columns the last bars over there uh adding search results right um augmenting uh

[14:18](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=858s) search results into dipstick R1 uh actually cause the model to drop around maybe more than 11 points in terms of accuracy because of the noisy uh search results. Okay. And then maybe most uh surprisingly we we we found that uh increasing uh test time compute doesn't improve the performance of course uh all the reasoning model including the O series uh from open AI uh they kind of the performance kind of uh plateaus or declines early and

[~14:52](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=892s) then uh yeah doing analysis we found out that it's kind of uh the intuition is that um as we have as we as uh test time compute grows we have more tokens Right. So longer chain of pulse kind of uh ampl amplifies irrelevant search results or ir irrelevant information and kind of uh entangling the model in uh misleading information and thus uh thus reducing the performance.

[15:23](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=923s) Yeah. And then we also found found that uh so the loss in the m miss door uh issue is no longer a problem for current models. So there's a paper uh about uh loss in the middle right they they found that uh for the most important uh information if we put it at the beginning of the prompt or at the end of the the of the prompt typically it will perform better than uh compared to when

[~15:54](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=954s) when we uh put it in the middle of the prompt. Right? But here we we we kind of we found that uh model typically they perform uh well across uh regardless of the position of the the golden document. Uh basically the main problem now is about a um uh the model still fail to reliably identify relevant documents amid uh detractors. So basically the issue has uh shifted from uh sensitivity to position uh to something like uh general difficulty uh in modeling um relevance um within large and uh misle misleading uh context.

[16:32](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=992s) Okay. So uh yeah, so there's still a large room for improvement uh on this uh benchmark. Even uh the uh latest model like GO 4 or uh Gemini 2.5 Pro uh got around maybe uh 20%. So uh yeah, so I would love to for all of you to to try this uh benchmark. It's available on on hacking phase. All right. Uh I will be happy to to take any questions. Thank thank you.

[17:08](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1028s) Super interesting. I I have a question about your the curation of these problems for CL zero required iteration against current models. Yeah.

[17:18](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1038s) » Did you hold back any major model family like Grock or Gemini and say that look don't look at that one and then test across the one that was not like per you're kind of finding an an example for the models.

[17:32](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1052s) » So did was there any family you didn't look at and did you have a cross result testing that one?

[17:36](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1056s) » Yeah. So uh uh thanks for the great questions. So um during uh curation we kind of we ask human annotators to focus more on chart models right non-reasoning models right so try to uh uh full uh chat models like GBT chat GBT even with uh browsing something like that but we we uh uh leave out the reasoning models

[18:03](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1083s) » I meant that if you look at the families of models right there's a like 14 or 15 different train from scratch largescale competitive models.

[18:12](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1092s) » Um, and then there's many many fine tunes that kind of build off of many of these.

[18:17](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1097s) » So, did you hold back any entire category? Like you don't don't test on Gemini, don't look at what Gemini does or don't look at what Grock does and then see because it might be you're finding examples like every model has its own bad ones but they don't transfer or

[18:32](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1112s) » that they're just bad for everything.

[18:34](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1114s) » Yeah. Yeah. So uh we just focus on uh back then uh the state of the art models are more like we um more like open AI models we just focus on the chart DBT uh the uh GBD 40 and 41. Yeah. And as you can see here somehow after that even other models uh they perform al also perform poorly on this benchmark the dipstick uh or maybe the quen right uh yeah

[19:04](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1144s) » I think we have time for just one more

[19:08](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1148s) » hi uh I'd love to hear what areas of knowledge you actually inputed into your test set because I mean in implementation This is really a just about matter of data engineering is you have to be very specific what areas of knowledge and what sources are you know known to be trusted and so you can grab from them. So I just love to hear what areas you picked and why.

[19:38](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1178s) » Yeah. So uh we we just try to cover uh a large number of domains and multiple uh knowledge areas uh across topics uh for the sports uh inments uh uh entertainments and education something like that we we try to cover a broad number of uh topics we we don't focus on any specific uh knowledge uh areas

[20:10](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1210s) I have followup questions but maybe I can come to you after.

[20:14](https://www.youtube.com/watch?v=Lc2j5nAHqWI&t=1214s) » Thank you. Thanks everyone.
