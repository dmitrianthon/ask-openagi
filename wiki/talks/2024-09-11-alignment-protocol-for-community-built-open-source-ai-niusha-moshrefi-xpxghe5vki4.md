# Alignment Protocol For Community-Built Open Source AI \| Niusha Moshrefi

[Watch on YouTube](https://www.youtube.com/watch?v=XpXGhE5VkI4) · Open AGI Symposium, Columbia University 2024 · published 2024-09-11 · 10:41

- [Niusha Moshrefi](../speakers/niusha-moshrefi.md), Sentient

A key session on Community-Built Open Source AI, featuring speaker Niusha Moshrefi, held at Columbia University as part of the Open AGI Symposium on August 8th.

## Highlights

Lightly cleaned up from the captions.

> “We don't want to trust an entity to give access to AI artifacts, because they might at some point decide to close this access.”
>
> Niusha Moshrefi. [Alignment Protocol For Community-Built Open Source AI \| Niusha Moshrefi](../../wiki/talks/2024-09-11-alignment-protocol-for-community-built-open-source-ai-niusha-moshrefi-xpxghe5vki4.md), [0:00](https://www.youtube.com/watch?v=XpXGhE5VkI4)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=XpXGhE5VkI4) \[Applause\] uh so what himona just talked about was a particular solution thank you uh was a particular solution to how can we distribute some AI artifacts so that we can give open access to them everyone can take this model retrain it everyone can use it and meanwhile we want to be able to track the usage of these artifacts so that later we can incentivize all the contributors for it so we can see this as two different

[~0:30](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=30s) problems like a distribution method and uh an access layer method uh but this was a particular solution and this is a part of a um bigger picture uh that is that like where we want to achieve Community built open AGI what we want for this to achieve this is that like the questions that uh we want to answer is how do we store data so that it's open for contribution how can we distribute this AI artifacts

[~1:00](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=60s) for this Open Access and meanwhile we want to be able to track the usage and um with knowing the usage of this AR artifacts we want to fairly incentivize and reward all the contributors of each version of these AI artifacts um so these are the problems that still remain and for this we have some principles that uh we care about we want to we want it to be trust free we don't want to

[1:30](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=90s) trust an entity so that they come give access to this AI artifacts because they might like at some point decide to close this access or uh we don't want to um trust someone for um holding the data like to storing the data and providing it for others uh we want this design to be composable we want different solutions to be able to like be applied um for each problem actually we want to decouple all all these

[~1:58](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=118s) problems we want a layered architecture where each each layer solves a particular um problem and different solutions can be plugged in so you have different layers you choose a layer you don't like the assumptions there like take the solution out plug your own solution in with your assumptions with your guarantees um and this whole thing is still works um this is actually a feature of larg scale networks for example internet is built this way right like

[~2:27](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=147s) we have different layers each one does a particular like has a particular job to do and you can have different solutions for each layer this brings us to a more General protocol for sentient which is a four layer design starting from the bottom we have the storage layer that provides reliable and available uh storage for the AI artifacts on top of that we want to be able to distribute this AI artifacts among people so that they can like retrain it they can use it um and we want to enable Open Access here but

[3:02](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=182s) at the m at the same time you want to be able to track each usage each query that goes into this models into these AI artifacts that's where access layer comes in we want to um Grant this access one by one to the users and then track the usage that is happening through these AI artifacts why so that we finally can get some um like collect all the fees and distribute this rewards among all the contributors

[~3:29](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=209s) of those AI artifacts in a fair way we want to track the ownership of AI artifacts and then give the ability to the owners so that they can decide the future of their artifacts they can decide what access layer they want to use for it um they can vote for different parameters and um they get incentivized for that um when people use their artifact more more fees get collected for them and then they get more rewards

[~3:56](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=236s) so maybe I can walk you through a flow of what happens when um an AI artifact goes into sentient let's say it's a model we have a builder that has a model and it wants to bring it to sentient so that it will be open for collaboration and anyone can use it um but um on authorized users um don't have access and people cannot misuse the model so first the Builder puts the model on the storage

[~4:24](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=264s) layer and at the same time they have to create a profile for this model on the incentive layer on the incentive layer they initiate a

[4:33](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=273s) versioning tree for their AI artifact and in the owner's module they put their own names and Link it with with their own version and also they have a usage tracker there so that the usage of their specific version gets tracked and they can get rewards for that from now on Builder doesn't have to do anything else now the distribution knows from the distribution layer come and get the model this raw model and then process it into

[~5:02](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=302s) some M Prime this m Prime um goes through like it can get distributed among um all the users so that they can locally uh store it and they can locally call it but it is safe the feature here is that the ownership right is preserved in M Prime so it's kind of enabling this Open Access um and then the users can can come and get this m Prime store it locally but they can't still uh query

[~5:31](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=331s) this model for querying because we want to track all these queries right we don't want them to be able to um query without this query going on the incentive layer so we need another layer in between this is the access layers job that gets all the queries and gives back the response only if it ensures that the query goes on the incentive layer this query in itself has some fee and this fee um goes to the owners of the specific version that got

[6:04](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=364s) used here and this atomicity is very important the access layer is actually ensuring this Atomic City uh every query gets responded only if the query goes on the incentive layer so this brings everything to together the Builder is providing some AI artifact and it's directly getting connected to the user to the demand um and the fee is directly going to the owners of the uh AI artifacts I I want to actually zoom in here into this

[~6:34](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=394s) incentive layer and talk a little bit more about it uh in the incentive layer we have five main modules um the main thing that we talked about is the owners module so we want to track the owners of each AI artifact um so that we are able to reward them based on the usage that gets reported to the incentive layer the owner started um the profile with a with an initial version but any other contributor even

[~7:04](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=424s) if they don't know this Builder can come in and build a new version they don't need any um like they don't need to U know anyone from this uh Builders of this AI artifact they can just put their own version there it's an upgrade and then this upgrade will go through the evaluation module the evaluation module tells us how much this model has improved in in this new version and then based on that an Fair ownership

[7:34](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=454s) percentage gets rewarded to this new contributor so from now on everyone who uses even the upgraded version the new contributor as well as the previous owner gets rewarded for that so you put your model out there any new contributor that contributes on it and creates a better version and people use that you get a port uh a portion of the fees um for that um and finally we have the governance module here that enables owners to

[~8:03](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=483s) collectively make decisions on their artifacts and we want this all to be uh to happen in a trust free way we also want this to be transparent right we want to be able to track um the usage of different artifacts ourselves so right now people go um into the platforms and give star ratings to the project so that's how we can gge how good an a artifact is but um this is kind of a better way

[~8:32](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=512s) of doing the same thing here you can actually see how much usage goes through an AI artifact you can actually um if it's transparent if you can trust it um you can see which AI artifact um is being used more and people are actually paying fee to use it um so this all work together all these layers uh to build this sentient protocol the storage nodes make sure that you can have have the data you can securely store it the distribution method makes sure that you have a

[9:06](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=546s) traceable format of the artifact the access nodes make sure that you can track the usage and report it to the incentive layer so that we have Fair compensation for everyone and for incentive layer because of the guarantees that I mentioned we are using a blockchain so it naturally brings like uh gives us um trust free and transparency um so all those modules can be contracts implemented on the incentive layer also access layer and distribution layer U

[~9:34](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=574s) Can Have Solutions like what honu just presented so that's a particular solution for that the back doors also another way of doing access and distribution layer is TE that Andrew just um talked about so my point here is that all these layers are kind of plug and play you can you can choose your own requirements for each layer you can have a dictator to decide which know which users you want to give access with if you

[~10:03](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=603s) don't like it you can use the trust free version that himansu presented so this is the flexibility of the architecture that like all the layers work together when the interfaces um are met to wrap this up I want to show this that like this is how promo started with this is the main motivation that we had uh these are the problems that we have like all the things between AI developers and the AI Demand with this protocol we are directly connecting all the AI developers that work there to all the AI demand directly and that's it

[10:39](https://www.youtube.com/watch?v=XpXGhE5VkI4&t=639s) \[Applause\]
