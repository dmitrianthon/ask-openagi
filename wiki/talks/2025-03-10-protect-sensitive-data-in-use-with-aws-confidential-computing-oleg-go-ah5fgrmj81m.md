# Protect Sensitive Data in Use with AWS Confidential Computing \| Oleg Golev \| Open AGI Summit

[Watch on YouTube](https://www.youtube.com/watch?v=Ah5FGrmj81M) · Open AGI Summit, ETHDenver 2025 · published 2025-03-10 · 9:41

- [Oleg Golev](../speakers/oleg-golev.md), Sentient

Oleg Golev from Sentient discusses TEEs and the Sentient Enclaves and Agent Frameworks at the Open AGI Summit at EthDenver 2025.

## Highlights

Lightly cleaned up from the captions.

> “AI agents that don't rug pull you, as many of us might have been.”
>
> Oleg Golev. [Protect Sensitive Data in Use with AWS Confidential Computing \| Oleg Golev \| Open AGI Summit](../../wiki/talks/2025-03-10-protect-sensitive-data-in-use-with-aws-confidential-computing-oleg-go-ah5fgrmj81m.md), [1:30](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=90s)

> “No one sees my input to the LLM. No one sees the output of the LLM besides me and the enclave.”
>
> Oleg Golev. [Protect Sensitive Data in Use with AWS Confidential Computing \| Oleg Golev \| Open AGI Summit](../../wiki/talks/2025-03-10-protect-sensitive-data-in-use-with-aws-confidential-computing-oleg-go-ah5fgrmj81m.md), [7:36](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=456s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=Ah5FGrmj81M) all right now that we're back from that Interruption hello good morning good afternoon whatever you prefer whenever you wake up uh we are today going to be talking about AWS Nitro and what that means for us at sentient uh first things first as I said thank you so much to Emil for his wonderful presentation on AWS Nitro um very thankful to have him here very thankful for him to have presented this um we at sentient uh

[~0:25](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=25s) you know after after this presentation uh many of you may have the context some of you may not um why am I up here right I'm up here because this was presented at Devcon uh last year by hansu who's sitting right there in the back of the room where we were talking about uh some te library that we were building and the truth is we've been building on AWS Nitra for quite some time because of these

[~0:50](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=50s) amazing guarantees of the system uh related to the enclaves in our vision right when we talk about sentient and we talk about loyal AI when we talk about models we talk about fingerprinting we talk about alignment we talk about making sure that the model works for you related to that we want to talk about trusted execution environments because those allow us to make sure that we build loyal applications that may be AI related may not be

[~1:16](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=76s) AI related it's a very strong guarantees provided that by The Trusted execution environments with the remote attestation guarantees and the way that the root of trust is set up and so on and so forth what that means is trusted execution environments can

[1:30](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=90s) work for secure inference secure fine-tuning AI agents that don't rug poool you as many of us might have been and so when we talk about tees we talk about something that could potentially be in the near future you know 5 years 10 years from now something that is in the Arsenal of any agent Builder any AI Builder out there to take their application and be able to securely run it on the cloud or locally and also

[~1:56](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=116s) guarantee to the end users to tell them hey this application is exactly what you'd expect this application has no tricks you know exactly what it's going to do and how it does it so why don't we see it you know all this talk about trusted execution environments but why don't we see it at a non-enterprise level why don't the usual Builders have it in their toolkit and the truth is tees and the te problem is that

[~2:23](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=143s) they're very hard to build with so let's chat very briefly about why trusted execution environments are hard to build with by Design they are a black box it is a small isolated pocket a microv VM in the in the case of AWS Nitro enclaves that the whole goal was to make sure that the host is not able to access what's inside not able to tamper with what what's inside to make sure that the Integrity of The

[~2:49](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=169s) Enclave is preserved similarly for security reasons enclaves usually have internet access turned off and that's something that you have to care about when you want to deploy any regular application uh on the cloud or locally and and give

[3:03](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=183s) capabilities to your users because if there's no internet access they would not be able to communicate with you in that application there is also by Design limited communication between the enclave and the host I think that's pretty self-explanatory and finally there's no persistent file storage also for for security reasons and so when we think about all of these limitations of tees but also all of the benefits how can we get rid of all this right that's

[~3:28](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=208s) the real question so let's imagine a framework that is so good that it lets you bypass all these limitations make up for them without actually compromising the integrity and security of The Enclave itself to make sure you get all the same security guarantees you were promised in the first place so let's imagine such a framework what kind of features should it have well for once in order to make sure it's available for non-enterprise users to make

[~3:54](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=234s) sure it's available for all of you or any other builders who are amateurs professional even or somebody at college to be able to take this and be able to deploy their on te applications there needs to be a very simple one-click deployment process to take it and ship it there needs to be a Ford proxy for you to be able to make sure your application can access the internet and a reverse proxy to make sure that

[~4:19](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=259s) your your application is a service the external parties are able to then talk to it more than a limited secure communication between the enclave and the host and all the fun stuff that follows the way for you to prove that exactly what's

[4:34](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=274s) running inside is what you expect to make sure that what the application is doing is what you expect also those are two different points right you want to make sure the app is correct and you want to make sure that what the app it does is correct as it's processing some requests if it's a service that harnesses and processes and filters a lot of data ability to use key storage for all of the amazing attestation guarantees

[~5:00](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=300s) right to sign certificates and provide uh provide the attestation service that's a lot of things so anyways we built it we built the sentient unclas framework for all of you and everybody in the world to try and use in beta test right now on our \[Applause\] GitHub now this is a beta okay this is an early access but it hits right at the point of those limitations we just discussed it hits at the limitation that it's

[~5:27](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=327s) very hard to get reproducible builds we have reproducible builds it means you give us a Docker file and bite by bite exactly what you get and The Enclave is exactly what you what anybody else will be able to deploy on their own machine on their own ec2 instance with that exact OS the second thing is we developed a secure local channel implementation with all the buffer level encryption guarantees and all the fun stuff such that you're

[~5:53](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=353s) able to actually control the environment of The Enclave without compromising enclave's integrity and finally for hosting all of your AI agents and any other services you want to provide securely that may or

[6:05](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=365s) may not be AI related we have put and developed a networking stack that that includes all of the forward transparent reverse transparent proxies all of the for port forwarding rules and everything in between to make sure that we support all of the high level protocols that enable your applications to communicate as if not inside an enclave while still being secure so one more time um one more time this library is an amazing effort to make sure

[~6:32](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=392s) that it's very clear what this is for we've also provided three example applications with it all on the same repo we've provided an example AI agent a fingerprinting server or a fine-tuning server and an inference server the AI agent is an agent that is able to do two things it's able to accept secrets from the host and post things on Twitter and also every time it posts things on Twitter it also signs a transaction on the

[~6:59](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=419s) blockchain with its own secret wallet talk about unrug agents the second example application is a fingerprinting service or in the general case a fine-tuning service where you want the data to be secure so anybody will be able to send out whatever data you want to be fine-tuned into the model to the enclave and that data will never be seen by neither AWS nor the host of the ec2 instance providing that as a very clear secure service

[~7:26](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=446s) and finally an inference server such that when you as a end user talk to an inference server that is hosted on AWS Nitro enclaves or some other

[7:36](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=456s) enclaves you're able to say no one sees my input to the llm no one sees the output of the llm besides me and the enclave and The Enclave is invisible to everybody else so one more time senent enay framework is available for all of you to build all of your Noni and AI uh AI things we would love for you all to go try it out please if you're here from you know startups who would be

[~8:02](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=482s) interested in this uh you know talk to your teams get it out we would love your feedback because that would be the difference between this being a Beta release and this being a production ready Powerhouse for all of us as a crypto Community to be able to use and also extend to all other different use use case cases um with that in mind uh if you wanted to build AI agents with this framework um Tada we

[~8:29](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=509s) also build another framework that is also accessible on GitHub so if you want to build your own Twitter agents telegram agents and well soon telegram agents Discord agents and other stuff stin is also developing an agent framework for you all to be able to easily deploy very minimalist um anything that you wish on on Cloud on te by combination of these two Frameworks again um as I will mention continuously throughout uh this this conference uh if

[~8:56](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=536s) you talk to me I want to make sure you understand that Cent is here to empower Builders no matter what background so it's very simple very straightforward and uh everything is

[9:07](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=547s) very easy to use and understandable so these are the two Frameworks that I wanted to chat about today huge props to our amazing te Engineers for making the sentient enclaves framework possible Andrew and chrage are watching from the camera over there if you you know if you're in frame you can say hi and wave to them and then huge props to uh Christopher our sentient fanatic for the development on the sentient agent framework thank you guys

[~9:30](https://www.youtube.com/watch?v=Ah5FGrmj81M&t=570s) these are the first two announcement for today and then uh there will be a big third one after lunch so I hope you all take a good break and I'll see you then
