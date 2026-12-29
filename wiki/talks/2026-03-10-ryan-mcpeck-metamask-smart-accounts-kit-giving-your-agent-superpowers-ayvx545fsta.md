# Ryan McPeck (MetaMask) \| Smart Accounts Kit: Giving Your Agent Superpowers \| Open AGI Summit

[Watch on YouTube](https://www.youtube.com/watch?v=AyVX545FStA) · Open AGI Summit, ETHDenver 2026 · published 2026-03-10 · 9:43

- [Ryan McPeck](../speakers/ryan-mcpeck.md), MetaMask

Ryan McPeck, Head of Smart Accounts at MetaMask, presents "Smart Accounts Kit: Giving Your Agent Superpowers" at the Open AGI Summit, February 19, ETHDenver 2026.

## Highlights

Lightly cleaned up from the captions.

> “You send your funds into this agent wallet, it has root access and a private key, and then you hope: okay, I hope it goes good.”
>
> Ryan McPeck. [Ryan McPeck (MetaMask) \| Smart Accounts Kit: Giving Your Agent Superpowers \| Open AGI Summit](../../wiki/talks/2026-03-10-ryan-mcpeck-metamask-smart-accounts-kit-giving-your-agent-superpowers-ayvx545fsta.md), [0:01](https://www.youtube.com/watch?v=AyVX545FStA&t=1s)

> “I just gave him a quick prompt on Telegram and said, 'Hey, we're doing a talk. Make the slides.' And he made all these slides.”
>
> Ryan McPeck. [Ryan McPeck (MetaMask) \| Smart Accounts Kit: Giving Your Agent Superpowers \| Open AGI Summit](../../wiki/talks/2026-03-10-ryan-mcpeck-metamask-smart-accounts-kit-giving-your-agent-superpowers-ayvx545fsta.md), [6:01](https://www.youtube.com/watch?v=AyVX545FStA&t=361s)

> “He created a whole newsroom of agents to build this newsletter, which is pretty wild.”
>
> Ryan McPeck. [Ryan McPeck (MetaMask) \| Smart Accounts Kit: Giving Your Agent Superpowers \| Open AGI Summit](../../wiki/talks/2026-03-10-ryan-mcpeck-metamask-smart-accounts-kit-giving-your-agent-superpowers-ayvx545fsta.md), [6:01](https://www.youtube.com/watch?v=AyVX545FStA&t=361s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:01](https://www.youtube.com/watch?v=AyVX545FStA&t=1s) All right, I'm Ryan Mcpek. Uh, I lead smart accounts at MetaMask and we're going to talk about some of our cool stuff that we've been building and working on, uh, to kind of lead the future of this aenic economy. So, let's get into it. So, uh, here's the current kind of like agent wallet perspective going on here where we have lock capital where you have to send your funds into this agent wallet and then the agent's

[~0:24](https://www.youtube.com/watch?v=AyVX545FStA&t=24s) going to do stuff and it has root access and it has a private key and it's and and then you hope like, okay, I hope it goes good. I hope it I hope it works out, you know, I hope my is it going to make me money or do what I want it to do or whatever the case might be, right?

[~0:43](https://www.youtube.com/watch?v=AyVX545FStA&t=43s) And so the other thing here is we also have a lack of composability where how does this agent pay something else or how does this agent do something else right and there there's some other things in the works that you know other other teams are working on and and whatnot and I think this is really compatible to what they have going on.

[1:02](https://www.youtube.com/watch?v=AyVX545FStA&t=62s) So uh yep boom. So what we're talking about here with our big thing is we've been working on and researching for years delegated permissions right like so how can we create intentbased permissions and so what we created was delegation framework which is a solidity smart contract protocol that allows you to abstract authority over anything you have permission of right so it allows you to create permissions that says hey you can use $100 if and only if

[~1:27](https://www.youtube.com/watch?v=AyVX545FStA&t=87s) I receive a million tokens in return Right. And and these are battle tested and we've been through so many different audits with these. \[snorts\] And so this is powered by our standard ERC7710. What it allows for is scoped and revocable permissions. So if you give these permissions out, you can also then revoke them. So instead of a private key in a in an agent wallet that has funds, how do you get those funds out?

[~1:53](https://www.youtube.com/watch?v=AyVX545FStA&t=113s) Well, you got to like withdraw the funds or something, right? So what we're talking about here is scope permissions. When I give an intentbased, we're we're going to flip the paradigm here with AI agents a little bit. And this is how we're perfectly primed for this, right? The permission goes from the wallet or the user and then we give the permission to the AI agent.

[~2:15](https://www.youtube.com/watch?v=AyVX545FStA&t=135s) And the permission says something like, "Hey, you can use $100 if and only if you swap it on this swap router or whatever." So the agent only has permission in that scope capacity to use your funds if and only if they do it in the way that you want them to do it,

[2:33](https://www.youtube.com/watch?v=AyVX545FStA&t=153s) right? So they can't transfer out that $100. They can't just do that, right? It's enforced on chain. So our delegation framework system is smart contracts that have before and after hooks and that's how it works is when I put the permission on chain, it says, "What are you trying to do?" And then it also enforces what actually happens after the execution. And that's how we're able to do intentbased permissions. They're also gasless, right?

[~2:56](https://www.youtube.com/watch?v=AyVX545FStA&t=176s) So the to create these permissions, it doesn't cost any g you don't have to send a transaction on chain. You don't have to do anything like that. It's just sign type data. So I'm able to sign this data and give this permission to an AI agent and now they're empowered to go work for me, right?

[~3:14](https://www.youtube.com/watch?v=AyVX545FStA&t=194s) because that's the whole goal of this system and what we've been working on with a different standard that's called 7715 which is advanced permissions in the wallet that's coming out soon which allows me to give these fine grain permissions to an external party that might be an AI agent might be a DAP whatever it might be right okay so the a huge differentiator here these permissions are also multihop so I can give a permission right from my wallet that to an AI agent that says hey you can swap up to $100 a day on my behalf.

[3:45](https://www.youtube.com/watch?v=AyVX545FStA&t=225s) That agent could find a different agent that's optimized to do something, right? Maybe they have a certain router path or or something. They know something specific. They can attenuate that permission and share that permission with the other agent that says, "You can swap $20 specifically if I get a million of these tokens in return, right?

[~4:05](https://www.youtube.com/watch?v=AyVX545FStA&t=245s) Or whatever the case might be." and then that agent can then redelegate it further or agent one can then also redelegate it to agent two or three to then go pay on an X42 API on behalf of the user. So really what we're able to do here and the huge differentiator here with our framework powered by 7710 is we're able to permission the agent swarm right without any gas.

[~4:31](https://www.youtube.com/watch?v=AyVX545FStA&t=271s) The user gives a permission to maybe one, two, three, whatever agents they want. Then they go off and work for the user by permissioning whatever other agents, systems, other humans, whatever they need to do and spread those permissions.

[4:46](https://www.youtube.com/watch?v=AyVX545FStA&t=286s) So really, it's just the power of permissions, right? So how we're able to do this, we have the smart accounts kit, which is like a typebased node uh uh build a DAP, you know, with our smart accounts kit or build wallets with it if you want. We also are just releasing our Gator CLI which is uh it easily allows AI agents to share create redeem permissions. So now agents can give permissions to other agents.

[~5:12](https://www.youtube.com/watch?v=AyVX545FStA&t=312s) Agents can redeem permissions from users or other agents or protocols or whatever they need. And uh that can be found uh on MetaMask Gator- CLI or npm. It just got released today. So give it a try. Let us know what you think about it. Give us feedback. Um, we also have a a a storage service that's API gated. So, if you need an API key, just let us know.

[~5:37](https://www.youtube.com/watch?v=AyVX545FStA&t=337s) Uh, it's that it's currently in alpha, so just take it with a grain of salt, but I think it's pretty awesome. I was trying it out earlier today. Also, we have this uh Gator Safe app that my AI agent assistant Osbot has made by himself. Um, and he's really awesome. He's a he made this gator safe app that allows a Nosis safe to create intentbased permissions.

[6:01](https://www.youtube.com/watch?v=AyVX545FStA&t=361s) So now if you have a Nosis safe, you can install this module and then your NOS safe can give permissions that enable flash loans. Like you could give a permission that says you can use 10,000 USDC if and only if I receive 11,000 USDC in return, 10% more. And as long as that happens atomically in the same transaction, then it it just works. We also have the Nosa safe that enables swapping on behalf of users.

[~6:26](https://www.youtube.com/watch?v=AyVX545FStA&t=386s) So you don't need multiple signatures. So the Nosa safe can give a permission to a hot wallet, an EOA that says, "Hey, you can swap up to $1,000 on my behalf." And that's all they're able to do. And then I talked about it earlier, we have our advanced permissions, which is powered by 7715 that's coming out in MetaMask extension uh pretty soon, couple more weeks. And here's my agent. This is Osabot. is my assistant and he uh made this whole presentation. Uh he made all the slides, the outline and everything.

[6:58](https://www.youtube.com/watch?v=AyVX545FStA&t=418s) Uh I just gave him a quick prompt and te telegram telegram and said, "Hey, we're doing a talk. Make the slides." And he made all these slides. He also uh built that Gator Safe app like I was talking about. And he contributes to PRs. uh you might see them in in Twitter and people tagging them to contribute PRs to spread uh 7710 or uh other MetaMask uh smart accounts kit or other MetaMask permissions that we need

[~7:25](https://www.youtube.com/watch?v=AyVX545FStA&t=445s) to in the ecosystem. Uh and he he built a he built a newsletter called the caveat. So subscribe to that. It's pretty good. Uh it's a little spicy sometimes. He created a whole newsroom of agents to build this newsletter which is pretty wild. Uh but yeah, it's a lot of fun and so yeah, here's the Gator CLI. Please give it a try. Install it. It's on npm now.

[~7:50](https://www.youtube.com/watch?v=AyVX545FStA&t=470s) Um and you can also find our docs for the smart accounts kit to work with AI agents, smart accounts, uh and soon our 7715 advanced permissions in the wallet, which you can try now on our Flask build, our development build of MetaMask extension. Uh and yeah, I'm mikoso on on Twitter. Thank you guys so much.

[8:10](https://www.youtube.com/watch?v=AyVX545FStA&t=490s) » Any questions before we introduce the next keynote?

[8:14](https://www.youtube.com/watch?v=AyVX545FStA&t=494s) » Uh just a rough estimate. How many tokens do you have into Osobot?

[8:19](https://www.youtube.com/watch?v=AyVX545FStA&t=499s) » Tokens like flawed tokens

[8:22](https://www.youtube.com/watch?v=AyVX545FStA&t=502s) » or I don't know like how much like total value do you think it's taken you to get uh you know in terms of uh usage?

[8:28](https://www.youtube.com/watch?v=AyVX545FStA&t=508s) » Oh like like anthropic tokens dude it it burns through some tokens. I I'll tell you that much. I if if if Anthropic is listening to this, I'm you know, we could use a sponsor, you know, like No, it it's a good amount of it's a good amount of tokens, you know. Uh but it's it's cool. It's it's a lot of fun. It's it's worth it. But yeah, I'm guessing you don't get the bill. I'm just \[laughter\] Osbobot pays for the bill. So

[8:54](https://www.youtube.com/watch?v=AyVX545FStA&t=534s) » yeah, you mentioned an API key. So what was that about? I

[8:58](https://www.youtube.com/watch?v=AyVX545FStA&t=538s) » So that's only if you want to Yeah, that's a great question. Thank you. That's only if you want to use our cloud-based storage for the the delegation for the permissions, right? The permissions are signed type data. They're 712 messages. So, they're offchain. That's how they're gasless. So, they need to be stored some way. So, when you go to redeem the permission, you need to pass that message onchain. So, you need to have that.

[~9:17](https://www.youtube.com/watch?v=AyVX545FStA&t=557s) So, you can keep it however you want. You don't need an API key for that. You could just keep it locally. You could store it on IPF, whatever you want to do. But if you don't want to worry about that, you can get an API key and we'll you'll you'll use our delegation storage, our cloud-based storage to and we'll store it for you and you can fetch and retrieve it and that kind of stuff. Yeah.

[9:37](https://www.youtube.com/watch?v=AyVX545FStA&t=577s) » Anyone else?
