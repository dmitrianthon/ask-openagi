# TEEs Enforce Digital Property Rights and Unlock Complementarity \| Andrew Miller

[Watch on YouTube](https://www.youtube.com/watch?v=fOA5aIQJmdk) · Open AGI Symposium, Columbia University 2024 · published 2024-09-27 · 17:37

- [Andrew Miller](../speakers/andrew-miller.md), University of Illinois

Andrew Miller, Associate Professor at the University of Illinois, Urbana-Champaign, presents how Trusted Execution Environments (TEEs) enforce digital property rights and unlock complementarity. This talk was part of the Open AGI Symposium at Columbia University.

## Highlights

Lightly cleaned up from the captions.

> “The data that's most interesting is the data that hasn't already been mined for all of its utility by frontier models.”
>
> Andrew Miller. [TEEs Enforce Digital Property Rights and Unlock Complementarity \| Andrew Miller](../../wiki/talks/2024-09-27-tees-enforce-digital-property-rights-and-unlock-complementarity-andre-foa5aiqjmdk.md), [14:28](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=868s)

> “If you have a whole legal team, you can write really great contracts. But that's out of range for end users. You can always just share your password and authorize an app to have root access to your account, but that's giving up all of your power.”
>
> Andrew Miller. [TEEs Enforce Digital Property Rights and Unlock Complementarity \| Andrew Miller](../../wiki/talks/2024-09-27-tees-enforce-digital-property-rights-and-unlock-complementarity-andre-foa5aiqjmdk.md), [12:56](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=776s)

> “Users no longer have to trust application developers.”
>
> Andrew Miller. [TEEs Enforce Digital Property Rights and Unlock Complementarity \| Andrew Miller](../../wiki/talks/2024-09-27-tees-enforce-digital-property-rights-and-unlock-complementarity-andre-foa5aiqjmdk.md), [0:01](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=1s)

> “This is adversarial composition. You can make these without even requiring the original services to support it. We can just bring it and impose it on them.”
>
> Andrew Miller. [TEEs Enforce Digital Property Rights and Unlock Complementarity \| Andrew Miller](../../wiki/talks/2024-09-27-tees-enforce-digital-property-rights-and-unlock-complementarity-andre-foa5aiqjmdk.md), [14:28](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=868s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:01](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=1s) so welcome with that I would like to invite our first Speaker Andrew Miller Andrew Miller is a professor at the University of Illinois Urbana champagne and uh it's a longtime collaborator and \[Applause\] friend okay excellent um very happy to come here and basically spread the good word about trusted Hardware I'm Andrew I talk about trusted Hardware a lot um the thing that I am most interested in overall is unlocking complimentarity um where it otherwise uh would

[~0:29](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=29s) not be unlocked and that's bad for society I want to achieve this and um my kind of uh campaign these days is to say that trusted Hardware is the appropriate technology that's going to be able to do this I normally work in the world of smart contracts but um I've collaborated with promote and Don uh a whole bunch and they've talked to me about you know the relevant things involving Ai and so I'm interested in drawing

[~0:58](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=58s) these connections from uh what I've learned in the smart contract space which trusted Hardware to um what the implication is for um you satisfying all of these goals like uh promote explained um so I will give a tiny bit of um background on what tees and trusted Hardware are um so uh tees are trusted execution environments or trusted Hardware some examples of this are um a feature found in Intel sgx and in uh uh many Intel xon chips have this many AMD chips have this as well and it's basically a isolated

[1:33](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=93s) execution mode where even the root administrator of the machine or even the person in physical possession of the machine like the cloud operator are not able to tamper with or read the internal contents of the processes that are running in this isolated te execution mode uh the other most important feature that these have is um called remote attestation so the idea is that uh the manufacturer like Intel for example when they create this chip with a

[~1:58](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=118s) secure execution mode in it they also have a you know a certificate um public key they they like endorse and make a signed certificate for this chip the chip has in it a private key that allows it in turn to make um certificates so these trusted Hardware modes are able to um generate certificates that basically say this output came from one of these secure devices and from a particular program the like hash of the program binary

[~2:23](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=143s) is referenced in this certificate um and this allows you to interact with a program knowing that it's running in one of these secure modes um what's important about this is that means that relying parties like end users no longer have to trust um application developers so users can simply see the code that they want to be able to interact with from GitHub compile it themselves they can match that against this certificate um before starting a session

[~2:48](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=168s) with some piece of secure hardware and in this way they can see yes if I interact and send my sensitive data to this Hardware I don't have to trust the application developers I don't have to trust uh the cloud um I know that I'm interacting with a secure isolated session and only

[3:05](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=185s) the rules of that program are going to get to operate on my data and only those rules it can't leak at anything else it can't do anything beyond what um that that Hardware does uh what that program says to do so um I'm most experienced with working with this on um Intel sgx and also Intel TDX is kind of a a newer version of it um and this is a picture of an Intel TDX setup with

[~3:29](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=209s) one of the Nvidia h100s plugged right into this PCI Express slot and one of the cool things about and relevant for AI is that um the upcoming uh graphics cards and tensor processing units also have this remote attestation feature and isolated execution mode um so they can uh uh do this as well yeah next slide and um oh I'm inclined to try to okay yeah no animations we can leave it there um the way that these

[~3:53](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=233s) work when these combine is that um you can't use the graphics card without also using a you know a CPU and so you should think of the CPU as having its own remote attestation and a chain of certificates coming from Intel um you can aggregate then the remote attestation certificates coming from you know the several dozen of uh uh tpus that you have um in your thing each one of those would produce its own attestation um

[~4:17](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=257s) which is say a chain of certificates with Nvidia at the top that would get aggregated and bundled with a chain of certificates with Intel at the top and you're relying parties before deciding yeah I'm going to send my you know encrypted model for training um into the system you get to check this chain of certificates and so you know

[4:36](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=276s) you're talking to a secure endtoend system of both the CPU controller and the uh trusted hardware for a Computing on it yeah next slide please okay so um the main project that I've worked on while at um flash Bots is this um tutorial on how to do trusted hardware for smart contracts um it's called surra and it's like a 2,000 line code that you can follow around the entire implementation as well as simple examples like how

[~5:00](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=300s) to make a secure auction using this kind of technique and it's really a merger of these two technologies blockchains and trusted Hardware which are themselves very nicely complimentary um the basic idea is to get the trusted Hardware able to act as this secure co-processor for a public blockchain so the idea is that the trusted Hardware um will have a private key in it the public key for this is published on a blockchain and now if you

[~5:25](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=325s) want to participate in an auction what you can do is put your encrypted bid onto the public blockchain it's encrypted to the key that only The Trusted Hardwares can access and The Trusted Hardware you know only runs the fixed program that uh you know is associated with this public key and it can follow the blockchain so that there's no you know equivocation on you know which what are the set of bids that are completed so roughly

[~5:49](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=349s) the flow is that you encrypt your bids to a private key that to a public key that only the enclaves can de Crypt and the enclaves follow the instructions of the blockchain you should think of it as like there's a light client running in the hardware so the trusted Hardware is

[6:06](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=366s) aware of the blockchain and follows its rules so it'll only compute the you know second price uh for the end of the auction won't be able to do anything else won't be able to leave in or out it has to do what the blockchain says but it's able to compute on the encrypted data um and this is a very general approach that you can use for constructing um you know secure computation on a confidential Hardware so

[~6:30](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=390s) this is the Smart contract world yeah let me go next slide okay so I want to make a couple of points just to fit into like where this can fit in with oml so um promot explained um some of the you know uh uh ownership and enforcement of um say property rights that you would like to be able to have uh enforced for your oml files you describ some of the approaches to do this which include

[~6:54](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=414s) cryptography like obfuscation or fingerprinting um the first thing that you can do with trusted Hardware is yeah one quick forward please is to uh use defense in depth which means not only will you enforce these property rights by uh embedding the cryptography and fingerprinting so that you can like detect violations of these uh you can also have trusted Hardware that goes along with it and is a backup says you can't even query it more times you

[~7:18](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=438s) know than you're supposed to or any longer than you're supposed to if you have the timeout uh you know your subscriptions ended and the blockchain says your your subscriptions ended then the hardware that would be containing this model uh will refuse to run it anymore because your subscriptions run out um one more slide click please um other things that trusted one

[7:38](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=458s) more slide too um other things that trusted Hardware can do I think are you know expand the set of property rights and uh contract ideas that you can express with this way so um uh I the way that I think of where this will go is that you know you may have the trained models uh exist in trusted hardware and remain in trusted hardware and never leave the trust hardware and you will only be able to

[~8:01](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=481s) use them by you know queries that pass through the you know rules of contract enforcement so that would enforce for example um policies like you can only query this model a certain number of times and then the model is unusable unless you pay for another subscription or you know enforcing micro payments um distributed to all of the people that contributed to the model on every use or you know in batches of those and even imposing filters

[~8:24](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=504s) outside of the model imposing them on the use of the filter so it's a way to add safety there and um toward the thing that I'm most interested about regarding complimentarity these can also be a way of um merging data sets or you know combining uh models in a way that respects the you know value and ownership of the individuals who started off with the valuable components that you want to um merge in this way so

[~8:47](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=527s) the flexibility of the of this trusted hardware and the fact that it's likely to be ubiquitous in um you know server processors and all of the you know things that you'll use for training and evaluation of you know powerful uh uh tpus um that's going to enable these sorts of Concepts yeah next side please um I want to talk about this notion of complimentarity so the um you know main

[9:09](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=549s) thing that's motivating me is I think that there are many opportunities to get a benefit from combining information that is uh uh uh starts from different places and each one has you know some weakness or incompatibility that would be offset by the Alternatives and the only reason why you don't just see these mergings all the time comes from a couple reasons one is not knowing where your weaknesses are and other people's strengths are so it's knowing

[~9:35](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=575s) who has the complimentarity that matches you and the other is that you know you you would be um reticent to just send your model to one person to merge it because you want to know that you're you know getting the rights respected of the value that you bring and contribute to it um yeah one more slide please I can also yeah okay so um if we can resolve the problem of how can you make it safe

[~10:01](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=601s) to aggregate without the ensuing loss of uh control and loss of value capture that's required for that then you can square the circle and make it um you know effective and you'll get to this benefit where we're able to get the benefit of strong models by aggregating all of our uh data and trained models in a way that is still um you know incentive compatible and desirable for both of the you know however many parties to

[~10:27](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=627s) uh participate in that way yeah next slide please okay um so I I think a highle flow of how this might go is um uh that there's an importance for The Trusted hardware and

[10:39](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=639s) the need to ensure security and rules following the way that the trusted Hardware can do at many stages of this so one of the first ones and I'll talk about just in a second is the idea of where original input data come from uh comes from um so one example is importing you know the a lot of the value unlock will come from importing more and more sensitive data especially the kind of data that are in

[~11:00](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=660s) like private accounts uh private data that you have which you otherwise would not be interested in um sharing broadly um but if you can uh make a secure way of encapsulating it then that would be a way that you can um get it into a system where this aggregation can occur while still knowing that it's kept safe and not being you know used outside of uh uh uh the ways that you want um one of the

[~11:22](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=682s) steps that's most important is being able to find who in the world of other data sets and models has or techniques that complement yours but of course you don't want to give away all of the things that you have in order to find this so this is you know we solve this in the meev world with forms of auctions and uh negotiating gadgets like that so I'd expect the same kind of thing to happen here all

[~11:44](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=704s) of this goes much better if it can take place in trusted Hardware because you have the ability to enforce limits on how the data is used and say you know you won't take what you learn through this negotiation and use it for other things outside the negotiation if it fails um many of this can be done on uh any trusted Hardware platforming again I most experienced working with sgx I think a lot of the applications that are going to be most interesting especially for AI involve huge data sets and really expensive computation so it's

[12:11](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=731s) going to be very important to use the you know newest uh it's it's good that the most powerful uh processors for this are increasingly you know supporting uh this kind of trusted Hardware technique so it'll be available for that use um yeah next slide please okay um I want to mention this um uh project about using trusted Hardware to get more use out of web2 accounts in a kind of surprising way um this is a demo from shin and Ryan and you can play with it uh \[Music\]

[12:56](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=776s) teleport.to limited use right so Twitter has a way you can delegate read access to an app or read right access to an app but if you have right access you can post anything you can change the profile photo and you can change this indefinitely what if you wanted to allow someone to make a post to your account but just once and you want to impose a constraint on what it would be so what we have here

[~13:19](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=799s) is that you can write a description of a filter and create a one-time use delegation for your account and this is all made possible because what you authentic what you authorize is a program running in a trusted hard Ware you can check by the remote attestation that that's the only thing it can do is onetime use and only after it passes this filter um I have the example must contain a check move let me have one

[~13:42](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=822s) click all right so you have to authorize something and what you see with Twitter is that this authorizes you to post for you right just post tweets not post tweets with a filter not post one tweet but just post tweets all right but before approving this you would you know check the remote at testation you're actually interacting with a thing that imposes the limit that you want with this filter one more click okay um once you

[~14:05](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=845s) click this it mints you an nft behind the scenes you got a URL that you can share that URL is the capability to do this onetime post next slide um this is what it looks like to load the page and then try to do it of course you can write your Tweet there next slide this will be my all right there's my favorite chest move one more click it passes the filter now this is

[14:28](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=868s) an nft so you're basically interacting with the blockchain that's what makes it onetime use it's the blockchain that's enforcing the you know only once um so you use a wallet sign the transaction that is choosing what to put there one more click transaction gets mined of course one more click all right and then it gets posted all right but that act of posting it consumed that onetime use and it only got through because it passed the

[~14:54](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=894s) filter The Trusted Hardware enforced all of this and this is how you can take you know an ordinary web 2 account with extremely limited delegation ability and make extremely fine grained essentially arbitrary Contracting ability for uh this sensitive data that you've authorized um yeah next slide please okay um so the summary of this is right this technology of being able to uh use trusted Hardware makes it possible to empower users to do a lot more with

[~15:20](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=920s) their sensitive data than they would otherwise if you have like a whole legal team then you can write really great contracts but you know you need a legal team to do that that's out of range for end users you can always just share your password and authorize an app to have root access to your account but that's giving up all of your power and access to your data entirely so the appeal of this trusted Hardware is

[~15:46](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=946s) that it enables users to you know enforce arbitrary contracts over their sensitive data and that's the uh key unlock there yeah next slide okay um the main you know claim here is that uh this I think in enables

[15:59](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=959s) a you know really great source of at least input data um you know to uh models there's a lot of sensitive data that users will not quite so openly share with anyone to you know Harvest but this is actually the data that's most interesting is that's the data that hasn't already been mined for all of its utility uh by Frontier models and so being able to provide a safe way to uh encourage users to be able

[~16:24](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=984s) to contribute this is going to be the thing that unlocks the ability to have um you know the best possible uh utility from the benefit of this aggregation without the downsides all right next slide okay um okay I mean this is now out because it's back to just um examples of what are interesting with um these different accounts but okay so I gave you this example of Twitter clearly a utility case of this is you could

[~16:50](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=1010s) sell tweets to your account for advertising space all right um other things that might be appealing to people is um you know you this can enhance peer-to-peer trades if you want to pay someone on venmo you can't just accept random payments on venue menmo because they might cancel the payment but you could use this Contracting to for example guarantee that you make a payment and have waved the ability to cancel it even if that waving the

[~17:15](https://www.youtube.com/watch?v=fOA5aIQJmdk&t=1035s) ability to cancel isn't one of the features that the original app even provides so maybe what's even more exciting is that this is like adversarial composition you can you know make these without even requiring the original services to come up with their intent to support it we can just bring it and impose it on them okay that was it um thank you \[Applause\]
