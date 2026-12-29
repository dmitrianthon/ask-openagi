# AceReason-Nemotron: AI for Competitive Programming \| Zhuolin Yang \| Nvidia

[Watch on YouTube](https://www.youtube.com/watch?v=L3UpbpbE3jA) · Open AGI Symposium, UC Berkeley 2025 · published 2025-08-08 · 23:34

- [Zhuolin Yang](../speakers/zhuolin-yang.md), Nvidia

At the Open AGI Symposium at the University of California, Berkeley on August 4th, we were joined by Zhuolin Yang of Nvidia, who introduced AceReason-Nemotron, a large-scale RL approach for competitive programming.

## Highlights

Lightly cleaned up from the captions.

> “We find that math RL benefits the code.”
>
> Zhuolin Yang. [AceReason-Nemotron: AI for Competitive Programming \| Zhuolin Yang \| Nvidia](../../wiki/talks/2025-08-08-acereason-nemotron-ai-for-competitive-programming-zhuolin-yang-nvidia-l3upbpbe3ja.md), [3:57](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=237s)

> “If we train with false positive rewards, the model will just take the shortcut. It will think, okay, I can pass this with a brute force solution. And finally it will get punished during the test set.”
>
> Zhuolin Yang. [AceReason-Nemotron: AI for Competitive Programming \| Zhuolin Yang \| Nvidia](../../wiki/talks/2025-08-08-acereason-nemotron-ai-for-competitive-programming-zhuolin-yang-nvidia-l3upbpbe3ja.md), [10:29](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=629s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=L3UpbpbE3jA) And next we have Drolling Young, a research scientist from Nvidia to share with us about their reasoning models. Welcome Doling. \[Applause\] Uh thanks for the introduction. Uh and actually thanks S for um good introduction to the competitive programming. Uh I'm Julian. I'm currently a Nvidia research scientist and I'm also an ex competitive programmer. Uh uh yeah. So uh here I plan to uh introduce our uh recently uh proposed model the reason Neimotron.

[~0:41](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=41s) uh this model is to try to show there's ability to build a strong IO model on top of the distilled model and we can achieve the best state-of-the-art results on mass and code reasoning benchmarks.

[1:01](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=61s) So as an overview um here we have the best-in-class 14B reasoning model based on Q12.5 uh and uh we start from the initial SFT model uh the deepse1 distilled model and as we can just see from this figure uh with just pure driven methodology uh the model's reasoning ability can have a large jump uh on both mass and reasoning task uh and code reasoning task the Amy and left codebench uh score improved a lot.

[~1:34](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=94s) Uh and the motivation of this work, one of the motivation of this work is that so uh usually um in the current reasoning uh uh agent field uh we always do RL on some uh large scale model. Uh for example, we have deepse R1, the lamanimotron and the Q13.

[~1:56](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=116s) However, for the uh small scale model uh especially under uh the 14B or 7B level uh usually the RL models can not um has uh competitive u uh strength to the uh best SFT model. Uh we're just curious to see that if we just use IO um if we can outperform the current best-in-class um uh SFT model. And in this work we demonstrate that yes we can do that with proper IO training recipe and uh carefully created IO data.

[2:32](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=152s) So our training algorithms uh still lies in uh the standard JP algorithms uh with some tricks from the uh double paper. Uh we adopt the on policy uh parameter update and remove the kale divergence term uh and the entropy loss term uh to stabilize the RL training process. And regarding for the um data creation uh we use the uh uh data from the modern uh competitive programming platform including the ad coder lit coder lit code and

[~3:04](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=184s) asu. Um beyond that we set a very strict uh data filtering rules. Uh first we need to make sure that uh there's no data contamination and duplication across the data sources we use. Um so here is very important because in the current open source data set um there are a lot of overlaps for example there are a lot of overlaps between the tackle and the uh apps also for the deep code data set there contains a

[~3:37](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=217s) lot of overlaps duplications in that um and we need to care about you need to be careful about the data contamination and the possible data leakage. Uh also we tried to um make sure we our test cases to each coding instance is strong and correct.

[3:57](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=237s) This is verified by our golden solutions. Uh also um because if we need to do the code IO we need to make sure that our reward uh the verifiable reward is robust and accurate. So we develop our own uh code verification tools uh beyond the lab code bench uh default ones to make sure that uh the uh evaluation results is accurate.

[~4:24](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=264s) And we also uh exclude the uh exclude some u code instances uh with multiple answer or interactive that is hard to verify the correctness and we assign the difficulty to our RL training instances from 0 to 8 from a frontier uh large scale uh large language model.

[4:46](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=286s) Uh in our training we set the hyperparameters uh with uh uh appropriate uh learning rate uh and also we do the uh curriculum training uh from the small maximum succulence to the uh large uh maximum succulence with different difficulty level. uh and we just adopt the binary uh reward uh and uh just a binary reward to so the generated code will receive the positive uh reward if and only if it can pass all the test cases.

[~5:21](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=321s) So to help with the community we also uh open source our uh training data and the evaluation toolkit uh in our hockey repo. So I plan to share some insights um in uh s reason emotron uh about how we managed to do this um code uh improvements. So first insights we have is we find that the mass IO benefits the code.

[5:49](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=349s) So um specifically we find that instead of start from the uh original distilled model if we use mass as a warm up uh the the model uh will be more stabilized in our training. Uh so if we look at this curve uh here the uh green curve refers to start with the um deepse R1's distilled distilled model and the purple curve refers to start with the mass warm up model.

[~6:15](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=375s) So if we look at the green curve the model is very sensitive to hyp parameters and training noises and at the end it will just collapse. Uh and also we find that if we start from the distal model uh it will lack of some basic math knowledges which are important to uh solving some hard competitive programming problems.

[6:38](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=398s) If we check the red figure here, the red curve means we start from the uh deep cigar one's distilled model and the green curve refers to start from the uh mass uh warm up. So um the red curve the the best the best score achieved by the red curve is uh obviously uh uh worse than the green curve.

[~7:03](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=423s) And to further dig into this um we checked how the mass actually improve um the whole uh the whole RL model training. So we find that uh doing the mass actually it can uh enhance some mass related topics. So if we look at the u upper figure uh here the green the green bars refers to the models uh improvements after the mass aisle and the uh blue bars refers to the improvements um introduced from the code.

[7:37](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=457s) So all the math related topics like the number theory, the counting and combinatorics are largely improved after mass.io and the code will help more on some uh computer science implementation uh the data structure related concept uh the topic problems and I also checked some uh instances from the live codebench testing set. Um we find that there are some hard problems on at coder platforms actually requires heavy mass related knowledge.

[~8:11](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=491s) Uh without this knowledge without the mass IO actually the model cannot solve this. Um yeah and another interesting thing is that we find that the force positive and the negative rewards really hard.

[8:28](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=508s) So here the force negative rewards refers that uh the reward verification will the reward uh verification will judge the correct generation as incorrect and there could be a lot of reason uh of having this false negatives. So first if your um verification tools is bug content uh then uh you may have this uh false negatives.

[~8:52](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=532s) Also um it's possible that uh if your um if your uh coding instances has some incorrect test cases or you do not exclude some multisolution coding problems. Uh here I will uh show some uh specific examples. So first example is the uh well- known lead code problems the two sum. So it's like uh you are given an array and you need to find uh two element of this array that they added add them up to be the target number.

[9:28](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=568s) So if uh so for some open source data sets for example the code R1 training set uh there are some test cases they are generated through the LM actually is invalid. uh that means there's no two elements in this array the sum can be this target number but this test cases is still added in their training data set if we we do not do uh any verification and filtering also um if we check the open R1's

[~9:56](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=596s) code forces I training set there is a problem that um it's basically you need to construct a solution and if there are multiple solutions you can print any of them but if we um add this into our training Means that without the special judges um this will introduce some false negatives. That means in your local judge um given a correct solution your generated uh code uh solution will be judged as incorrect. But actually if we submit this into the official code forces platform actually it's correct.

[10:29](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=629s) And for the uh force positive reward um is just to the opposite that if your verification tool is bug contained or you are code instances with weak test cases it will introduce the false positives. Here I will do another specific example uh in the tackle verified data set. So in this problem in this coding problems in this tack of verify data set uh the input limitation uh the input is um string of digit and the length

[~10:57](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=657s) of the string should be um at most one e to uh uh 10 10 to 5 but actually all their test cases contains this input string the length is within 20 or 40. So that means it will let some brute force solutions to pass or some incorrect solution to pass which is not what we want.

[11:19](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=679s) We did some interesting uh results on um identifying how the false positive and negative rewards would hard. As we can see uh in the in this curve, this green curve refers to our training set without any force positive and negatives and this red one is uh with force positive and this blue one is with the force negative.

[~11:41](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=701s) We find that if we train with the false negative reward u the model will discard some correct reasoning traces during the training and once during on the testing set if we if they encounter some testing problems that share the similar reason trace could help it to solve the problems they will just discard it and cannot identify the correct solution.

[~12:05](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=725s) So the upper bound of our uh IO uh our code IO score will be uh will be decreased also. Similarly if we train with this false positive rewards uh the model will just take the shortcut um model in training will think that okay I can pass this with a brute force solution or with some incorrect solution and finally they will get punished during the test set when the testing set has some strong test cases.

[12:35](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=755s) So here's the main question. How to mitigate such force negative and such force positive reward. So first of all definitely we need the bug free um reward verification tools as we just released. Also we need to do the careful checking and aggressive filtering. We need to know what's the quality of our training instance and what's the what's the verification results is the verification results matches the correctness of our generated code.

[~13:06](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=786s) Um yeah we need to put many efforts on that and also we are heavily relied on the high quality data from with the high quality test cases. So currently the open source data sets suffers from such false positive and false negative rewards. So we may need some community efforts to create a good environment um uh continuously providing this high quality code IO training instances.

[13:35](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=815s) Also we find that the collio can improve the pass at K over the SFT model. So we can see that uh if we check the u bottom right figure uh we evaluate the model performance from pass one to pass at 1000. Uh that's a really large number. Uh we can see there's a consistent gap between the RL model and the um base distilled model uh with a consistent 10% uh gap.

[~14:05](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=845s) So this means that the RL not only enhances models reasoning capabilities uh but it can also push the limits of the model's reasonabilities. Um also um if we can see the instances um uh that can be solved uh using RIO compared to the base model. Uh this green uh this green bars all shows the accuracy improvements uh of the model um uh against the base model. So we can see that the uh IO actually unlocks a long tail of hard coding problems that the base detail model fails to solve within 64 attempts.

[14:45](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=885s) And after uh uh after applying this aggressive uh filtering and um a good IO training recipe, we can see we achieved the best results uh compared to all open source code models. And here are some interesting future directions. The first is uh the high quality open source data for the code.io.

[~15:06](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=906s) So as I mentioned before the current open source data suffers from the large overlap the duplication between the open source data sets also in this open sourced code data sets um this suffers from the low quality test cases and this will result in the high force negative and force positive rewards. uh some for some some possible future directions are so first um is the can we use the large language model to generate some high quality test cases or generate some high quality test cases generator.

[15:42](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=942s) Uh I think there are u some following works are already doing that and um they are generated test cases are proved to be strong also um is there is is it possible to have some community based data collection with humans uh feedback also another thing is that um we may want to have some deeper analysis on this transferable reasoning ability.

[~16:08](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=968s) So in our paper uh we already show uh there is some transferable reasonability between a mass and a code and there are some other works showing uh this reasoning general reasoning also can apply to the puzzle solving. Um the question is do we have more and how do this affect each other and finally we also want to have some real world code agents beyond the competitive programming. Yeah I think that's it.

[16:39](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=999s) \[Applause\]

[16:57](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1017s) Hey. Um so you mentioned uh in curating this high-quality data set uh you know filtering based on overlaps and filtering lowquality cases. Um have you all developed any uh ways of measuring the quality of a data set other than just running the RL training and seeing how it goes? Uh

[17:17](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1037s) » yes uh thanks for your question. Um so so basically there these are all quite engineer work right and there's no automatic tools to measure the quality um I would just say if we have a golden solution I mean the official solution it can help a lot uh like if you have 10 correct official solution and 10 incorrect solution you can identify the test case like if you the set of test cases can fail or incorrect solution

[~17:45](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1065s) uh then it must be the u it must be in good quality, right? And if there are some test cases that can fail even the official golden solution, then there must be some false positives. Um that's that's what we currently we're currently uh doing. Um but yeah, I think um if there's some automatic way to evaluate the quality of the test case or eval or evaluate the quality of the um coding instances, it will be really great. Um maybe some uh strong reward model may maybe can do that but I'm not sure. Yeah.

[18:21](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1101s) » Cool. Thank you.

[18:35](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1115s) Very interesting. Um very curious about one thing. You mentioned how the first doing RL training on math helped you to initiate initialize to do RL training on code.

[18:45](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1125s) » Yeah.

[18:46](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1126s) » Have you tried doing code training on code and and math together throughout instead of doing one and then the other?

[18:55](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1135s) » Thanks for the question. um uh in our work we haven't tried that but there are some prior work already shown that if we mix the code and mass RL training u so there are there are uh there are se several shortage uh on doing this so first the verification time of code is much longer than verification time of the mass aisle so if we mix them together as a mini batch um that means the mass IO

[~19:29](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1169s) instances always need to wait for the code IO instance verification. So this will slow down the whole IO training. Right? Another thing is that in some prior works they mentioned that uh response length of the mass and code is different. So if we mix them together it will confuse the model. It will make the model to be confusing and actually result um in some bad results. Yeah.

[~19:59](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1199s) And um actually beyond that um I think doing maybe it's not bad to mix some um math ma mass uh training instances with other general reasoning instances. I think this is it is meaningful but yeah but the current result shows that it's not that good to just mix the math and code.

[20:23](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1223s) » It seems to me that you were showing us a ground truth signal about whether there's bad data in the data set by the curves. So why can't you just use that to automatically figure out which ones are the bad data?

[20:36](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1236s) » Uh yeah, second question. So we didn't release we didn't release an automatic automatic tools to identify if this data is good or not. Uh instead we open sourced um verification tools uh to test if this generated code can pass all the tests or not. I think with this tools you can build your own automatic tools. I think we maybe have time for one more.

[21:17](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1277s) » This is fantastic. Um can this be reproduced with the existing uh Nemo skills kit? Uh uh I think we are trying to we have the plan to do this but uh since are not fully settled down. Yeah.

[21:40](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1300s) » I'm just curious if you've come up with any best practices for um mitigating this problem with open source training data. Is there any any quick and dirty solution to improve

[21:53](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1313s) » um outcome?

[21:54](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1314s) » You mean improve the uh crown open source training data?

[21:57](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1317s) » Well, give you know without fixing the data you know if you've got um you know maybe given quality data is there a way to get better outcomes in your training

[22:08](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1328s) » like uh uh peer training or or see like high quality data first and then the open source data. I is there like a strategy?

[22:22](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1342s) » I think we haven't done I mean we haven't done this uh strategy yet. Um you know actually actually current open source data set I mean to to clean this or to blend this into it um it's a pain. It's a pain you know. Uh sometimes you need to uh to do this dduplication or do this data cleaning.

[~22:46](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1366s) It's mainly based on your um background knowledge um or things because like you know which this pro where this problem originated from or you know how the strength of the test case um then you can have an intuition on uh this data quality is good or not and if we need to do some additional efforts I feel like there's no really there's no automatic way to solve this there's or there's no a good way to address

[~23:18](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1398s) these issues and solve it. Um yeah, I would be really glad to see if later there are some researchers um work on solving that. Yeah,

[23:29](https://www.youtube.com/watch?v=L3UpbpbE3jA&t=1409s) » thanks Roling for sharing those insights.
