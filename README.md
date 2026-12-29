# Ask OpenAGI

Ask a question. Get the moment someone answered it on stage, in their own words, with a link to that second of the video.

<!-- stats -->
**212 videos · 109 hours · 214 named speakers · 10 events · 2024 to 2026**
<!-- /stats -->

```console
$ python3 ask.py "humanoid robots by 2030" -n 1

  “...Elon and Tesla retooling the entire Factory to be able to mass-produce humanoids like
  by 2030 we'll probably have thousands to millions of humanoids um if we can grab on to you
  know like a good enough problem that they can solve this”
  Conversation: Juan Benet, Matt Stephenson. Speaker not identified
  Building Trust in AI: The Role of Decentralized Data Storage, around 18:40
  https://www.youtube.com/watch?v=BO31YoJyZS0&t=1117s
```

This repo holds every talk, panel and interview on the [Open AGI YouTube channel](https://www.youtube.com/@openagixyz), as a command you can run, a skill your AI agent can use and a wiki you can read here on GitHub.

**Jump to:** [How it works](#how-it-works) · [Topics](#topics) · [Terms](#terms) · [Speakers](#speakers) · [Predictions](wiki/predictions.md) · [All videos](wiki/videos.md) · [Start asking](#start-asking)

## How it works

![Workflow: ask a question, find the moment, answer with proof](docs/workflow.png)

## Topics

Each page shows which talks cover the topic most and the best lines from them. A "moment" is about 30 seconds of speech.

<!-- topics -->
| Topic | What it covers | Moments |
|---|---|---|
| [Open vs closed AI](wiki/topics/open-vs-closed-ai.md) | Who should own the models: open weights and communities, or a few closed labs. | 497 |
| [AI agents](wiki/topics/ai-agents.md) | What agents can do today, what holds them back and how they work together. | 493 |
| [Agent payments](wiki/topics/agent-payments.md) | Agents that hold wallets, pay for services and trade. | 198 |
| [Agent security](wiki/topics/agent-security.md) | How agents get attacked, and the limits that contain the damage. | 133 |
| [Privacy and confidential computing](wiki/topics/privacy-and-confidential-computing.md) | Keeping data private while AI uses it, with TEEs, MPC and encryption. | 298 |
| [Verification and trust](wiki/topics/verification-and-trust.md) | Proving which model ran, what it returned and whether content is real. | 393 |
| [Fingerprinting and model ownership](wiki/topics/fingerprinting-and-model-ownership.md) | Marking a model so its owner can prove where it came from, and get paid. | 104 |
| [Loyal AI and alignment](wiki/topics/loyal-ai-and-alignment.md) | Whose values a model follows, and who gets to decide. | 188 |
| [Decentralized training and compute](wiki/topics/decentralized-training-and-compute.md) | Training and running models across many machines and owners. | 256 |
| [Data](wiki/topics/data.md) | Who supplies training data, who owns it and what it is worth. | 196 |
| [Benchmarks and reasoning](wiki/topics/benchmarks-and-reasoning.md) | How builders test whether a model reasons or an agent got better. | 429 |
| [Self-improving AI](wiki/topics/self-improving-ai.md) | Systems that write their own skills, train on their own output or improve themselves. | 54 |
| [AGI and the future of work](wiki/topics/agi-and-the-future-of-work.md) | When AGI might arrive, and what it does to jobs and people. | 193 |
| [Crypto x AI](wiki/topics/crypto-x-ai.md) | What each technology does for the other, and the case that most of it is hype. | 93 |
| [Investing](wiki/topics/investing.md) | What venture investors fund, avoid and got wrong. | 138 |
| [Startups and open source growth](wiki/topics/startups-and-open-source-growth.md) | Building products, finding users and growing a community in public. | 316 |
| [Robotics](wiki/topics/robotics.md) | Humanoids, physical AI and the data they need. | 155 |
| [Consumer AI](wiki/topics/consumer-ai.md) | Assistants, companions and interfaces people use every day. | 107 |
<!-- /topics -->

## Terms

The definitions are ours, not the speakers'. The last column counts the videos where the term comes up.

<!-- terms -->
| Term | Meaning | Videos |
|---|---|---|
| **A2A** | Agent2Agent, an open protocol started by Google that lets agents from different makers talk to each other. | 2 |
| **AGI** | Artificial general intelligence: AI that can do most intellectual work a person can. Speakers use it loosely and often disagree on the definition. | 102 |
| **Arena** | Sentient's hackathon program, where builders compete to make better reasoning agents. | 14 |
| **DAO** | Decentralized autonomous organization: a group that makes decisions and holds money through smart contracts. | 9 |
| **Decentralized training** | Training one model across machines in many places and with many owners, not in one data center. | 19 |
| **DePIN** | Decentralized physical infrastructure network: people earn tokens for supplying hardware such as GPUs or storage. | 1 |
| **Distillation** | Training a model on another model's outputs so it copies the original's abilities. | 17 |
| **Dobby** | Sentient's community-shaped model, presented as an example of loyal AI. | 3 |
| **EigenLayer** | A protocol that lets staked ETH also secure other services, which some speakers use for AI verification. | 7 |
| **Enshittification** | Cory Doctorow's term for platforms getting worse for users once they are locked in. | 3 |
| **ERC-8004** | An Ethereum standard for giving agents an identity, a reputation and a way to be validated. | 4 |
| **EvoSkill** | Sentient's open-source toolkit that improves a coding agent by turning its failures into reusable skills. | 2 |
| **FHE** | Fully homomorphic encryption: computing on data while it stays encrypted. | 11 |
| **Fine-tuning** | Extra training that adapts an existing model to a task or style. | 49 |
| **Fingerprinting** | Planting secret question-and-answer pairs in a model so its owner can later prove where it came from. | 14 |
| **Hallucination** | A confident answer from a model that is made up. | 15 |
| **Inference** | Running a trained model to get an answer, as opposed to training it. | 60 |
| **LiveCodeBench Pro** | A benchmark of competitive programming problems for language models. | 1 |
| **Loyal AI** | Sentient's term for AI that is owned by, aligned with and controlled by its community. | 17 |
| **MCP** | Model Context Protocol, an open standard started by Anthropic for connecting AI apps to tools and data. | 11 |
| **Memory injection** | Planting false memories in an agent so it acts on them later. | 1 |
| **MPC** | Multi-party computation: several parties compute a result together without showing each other their data. | 9 |
| **OfficeQA** | A benchmark of questions over long, dense office documents, used in Arena challenges. | 9 |
| **OML** | Open, Monetizable, Loyal: Sentient's idea for releasing open models that owners can still earn from and control. | 9 |
| **Open weights** | A model whose trained parameters anyone can download, even if its data and code stay private. | 2 |
| **Prompt injection** | Hiding instructions in text an AI reads so that it obeys the attacker. | 5 |
| **Reinforcement learning** | Training by trial and reward. | 24 |
| **RLHF** | Reinforcement learning from human feedback: tuning a model on people's preferences. | 5 |
| **ROMA** | Recursive Open Meta-Agents, Sentient's framework that splits a big task into smaller ones for several agents. | 7 |
| **SealQA** | A benchmark of hard questions where web search returns conflicting or unhelpful results. | 1 |
| **SERA-Crypto** | Sentient's open-source agent for crypto research. | 1 |
| **Smart account** | A crypto wallet with programmable rules, such as spending limits for an agent. | 7 |
| **Sovereign AI** | AI that a country, community or person controls without depending on a big provider. | 3 |
| **Synthetic data** | Training data made by a model instead of collected from people. | 9 |
| **SWE-bench** | A benchmark that asks AI to fix real issues in GitHub projects. | 3 |
| **TEE** | Trusted execution environment: a sealed part of a chip where code and data are hidden, even from the machine's owner. | 22 |
| **Terminal-Bench** | A benchmark for agents that work in a command-line terminal. | 1 |
| **x402** | An open payment standard started by Coinbase that uses the web's old "402 Payment Required" code so software can pay for things. | 12 |
| **Zero-knowledge proof** | A way to prove something is true without revealing the data behind it. Often shortened to ZK. | 27 |
<!-- /terms -->

## Speakers

Everyone named in a video title or description. Companies are as listed at each event, so some will be out of date.

<!-- speakers -->
| | |
|---|---|
| **A** | [Abhishek Saxena](wiki/speakers/abhishek-saxena.md) (Sentient) · [Adrien Delaroche](wiki/speakers/adrien-delaroche.md) (Google) · [Ahmad Beirami](wiki/speakers/ahmad-beirami.md) (Google Research) · [Ahmed Rashad](wiki/speakers/ahmed-rashad.md) (Perle Labs) · [Aiko](wiki/speakers/aiko.md) (MyShell) · [Alex Rusnak](wiki/speakers/alex-rusnak.md) (Maru) · [Alexander Hicks](wiki/speakers/alexander-hicks.md) (Ethereum Foundation) · [Alexander Long](wiki/speakers/alexander-long.md) (Pluralis) · [Alfie Dodridge](wiki/speakers/alfie-dodridge.md) (Arena builder) · [Anand Iyer](wiki/speakers/anand-iyer.md) (Canonical Crypto) · [Andrew Miller](wiki/speakers/andrew-miller.md) (University of Illinois) · [Andy](wiki/speakers/andy.md) (The Rollup) · [Aniket Jindal](wiki/speakers/aniket-jindal.md) (Biconomy) · [Anjali George](wiki/speakers/anjali-george.md) (Theoriq) · [Anna Bertha](wiki/speakers/anna-bertha.md) (DCG) · [Anna Kazlauskas](wiki/speakers/anna-kazlauskas.md) (Vana) · [Antoni Boruszak](wiki/speakers/antoni-boruszak.md) (Cookie3) · [Antonio](wiki/speakers/antonio.md) (Arena builder) · [Antonio Knez](wiki/speakers/antonio-knez.md) (Sentient) · [Arman Aurobindo](wiki/speakers/arman-aurobindo.md) (Horizen Labs) · [Arthur Ding](wiki/speakers/arthur-ding.md) (Perle Labs) · [Aryan Sheikhalian](wiki/speakers/aryan-sheikhalian.md) (CMT Digital) · [Ash](wiki/speakers/ash.md) (Chainlink Labs) · [Ash Datsiuk](wiki/speakers/ash-datsiuk.md) (Theoriq) · [Atefeh Sohrabizadeh](wiki/speakers/atefeh-sohrabizadeh.md) (Nvidia) · [Atlas Wang](wiki/speakers/atlas-wang.md) (UT Austin) · [Austin Griffin](wiki/speakers/austin-griffin.md) (Ethereum Foundation) |
| **B** | [Balaji Srinivasan](wiki/speakers/balaji-srinivasan.md) (Network School) · [Banghua Zhu](wiki/speakers/banghua-zhu.md) (Nexusflow) · [Bayley Wang](wiki/speakers/bayley-wang.md) (PrismaX) · [Ben Fielding](wiki/speakers/ben-fielding.md) (Gensyn) · [Ben Finch](wiki/speakers/ben-finch.md) (Sentient hackathon host) · [Ben Frigon](wiki/speakers/ben-frigon.md) (Talus Network) · [Bidhan Roy](wiki/speakers/bidhan-roy.md) (Bagel) · [Brad Feinstein](wiki/speakers/brad-feinstein.md) (AWS) · [Brandon Potts](wiki/speakers/brandon-potts.md) (Framework Ventures) · [Brandon Slack](wiki/speakers/brandon-slack.md) (Messari) · [Brian Novell](wiki/speakers/brian-novell.md) (Lagrange) · [Bridget Harris](wiki/speakers/bridget-harris.md) (Founders Fund) · [Bridget Hearst](wiki/speakers/bridget-hearst.md) (Moonsong Labs) |
| **C** | [Calanthia Mei](wiki/speakers/calanthia-mei.md) (Masa) · [Carlos E. Jimenez](wiki/speakers/carlos-e-jimenez.md) (Princeton University) · [Casey Caruso](wiki/speakers/casey-caruso.md) (Topology Ventures) · [Cat Varnell](wiki/speakers/cat-varnell.md) (Arena builder) · [Cheryl Chan](wiki/speakers/cheryl-chan.md) (Dragonfly) · [Chi Jin](wiki/speakers/chi-jin.md) (Princeton University) · [Chi Zhang](wiki/speakers/chi-zhang.md) (Kite AI) · [Choly](wiki/speakers/choly.md) (REP) · [Chris Johnson](wiki/speakers/chris-johnson.md) (Virtuals) · [Christoph Niemann](wiki/speakers/christoph-niemann.md) (AWS) · [Colin Ruffel](wiki/speakers/colin-ruffel.md) |
| **D** | [Danny Sursock](wiki/speakers/danny-sursock.md) (Archetype) · [Daryl Hok](wiki/speakers/daryl-hok.md) (Parry) · [David Minarsch](wiki/speakers/david-minarsch.md) (Valory, Olas) · [Davide Crapis](wiki/speakers/davide-crapis.md) (Ethereum Foundation) · [DC Builder](wiki/speakers/dc-builder.md) (Worldcoin Foundation) · [DeFiTeddy](wiki/speakers/defiteddy.md) (AI builder) · [Devansh Mehta](wiki/speakers/devansh-mehta.md) (Ethereum Foundation) · [Don Johnson](wiki/speakers/don-johnson.md) (Virtuals) · [Douwe Faasen](wiki/speakers/douwe-faasen.md) (Hyve) · [Dovey Wan](wiki/speakers/dovey-wan.md) (Primitive Ventures) |
| **E** | [Ed Felten](wiki/speakers/ed-felten.md) (Offchain Labs) · [Eelco Duijnstee](wiki/speakers/eelco-duijnstee.md) (Compass Labs) · [Ejaaz](wiki/speakers/ejaaz.md) (26 Crypto Capital) · [Emile Baizel](wiki/speakers/emile-baizel.md) (AWS) · [Era Qian](wiki/speakers/era-qian.md) (Edge AI) · [Erik Reppel](wiki/speakers/erik-reppel.md) (Coinbase) · [Esli](wiki/speakers/esli.md) (Marlin Foundation) · [Ethan Sun](wiki/speakers/ethan-sun.md) (MyShell) · [EtherMage](wiki/speakers/ethermage.md) (Virtuals) · [Eunice Giarta](wiki/speakers/eunice-giarta.md) (Monad) · [Evin McMullen](wiki/speakers/evin-mcmullen.md) (Billions) |
| **F** | [Federico Ulfo](wiki/speakers/federico-ulfo.md) (Flow AI) · [Firat Sertgoz](wiki/speakers/firat-sertgoz.md) (Nuffle Labs) · [Francesco Andreoli](wiki/speakers/francesco-andreoli.md) (Consensys) · [FroZi](wiki/speakers/frozi.md) (Arena builder) |
| **G** | [Gabriel P. Andrade](wiki/speakers/gabriel-p-andrade.md) (Gensyn) · [Gemma Welsh](wiki/speakers/gemma-welsh.md) (Olas) · [Greg Osuri](wiki/speakers/greg-osuri.md) (Akash Network) · [Greg Scanlon](wiki/speakers/greg-scanlon.md) (Franklin Templeton) · [Grigore Rosu](wiki/speakers/grigore-rosu.md) (Pi Squared) |
| **H** | [Haizi Yu](wiki/speakers/haizi-yu.md) (Kocree) · [Hang Yin](wiki/speakers/hang-yin.md) (Phala Network) · [Harrison Dahme](wiki/speakers/harrison-dahme.md) (Hack VC) · [Harry Grieve](wiki/speakers/harry-grieve.md) (Gensyn) · [Himanshu Tyagi](wiki/speakers/himanshu-tyagi.md) (Sentient) · [Hoansoo](wiki/speakers/hoansoo.md) (Exabits) · [Huajiao Pepper](wiki/speakers/huajiao-pepper.md) (AI builder) |
| **I** | [Ian Yeung](wiki/speakers/ian-yeung.md) (Animoca Brands) · [Illia Polosukhin](wiki/speakers/illia-polosukhin.md) (NEAR Protocol) · [Ismael Hishon-Rezaizadeh](wiki/speakers/ismael-hishon-rezaizadeh.md) (Lagrange) · [Itai Elizur](wiki/speakers/itai-elizur.md) (MarketAcross) |
| **J** | [Jake Brukhman](wiki/speakers/jake-brukhman.md) (CoinFund) · [Jake Salerno](wiki/speakers/jake-salerno.md) (0G Labs) · [Jake Vartanian](wiki/speakers/jake-vartanian.md) (Mentat Group) · [James Ed](wiki/speakers/james-ed.md) (Eigen Labs) · [Jason Morton](wiki/speakers/jason-morton.md) (EZKL) · [Jasper](wiki/speakers/jasper.md) (Hyperbolic) · [Jeet Raut](wiki/speakers/jeet-raut.md) (Pi Squared) · [Jeremy Hazan](wiki/speakers/jeremy-hazan.md) (Hyperbolic) · [Jessup Jong](wiki/speakers/jessup-jong.md) (Arena builder) · [Jialin Song](wiki/speakers/jialin-song.md) (Nvidia) · [Joey Krug](wiki/speakers/joey-krug.md) (Founders Fund) · [John Peterson](wiki/speakers/john-peterson.md) (Base) · [John Yang](wiki/speakers/john-yang.md) (Stanford University) · [Jonathan King](wiki/speakers/jonathan-king.md) (Coinbase Ventures) · [Jonathan Rotbard](wiki/speakers/jonathan-rotbard.md) (CoinFund) · [Jorge António](wiki/speakers/jorge-antonio.md) (Atoma Network) · [Jorge Arce-Garro](wiki/speakers/jorge-arce-garro.md) (Nethermind) · [Joshua Meng](wiki/speakers/joshua-meng.md) (Web is Open) · [Juan Benet](wiki/speakers/juan-benet.md) (Protocol Labs) · [Jwalin Shah](wiki/speakers/jwalin-shah.md) (Arena builder) |
| **K** | [Karthik Narasimhan](wiki/speakers/karthik-narasimhan.md) (Princeton University) · [Kartin Wong](wiki/speakers/kartin-wong.md) (ORA) · [Kenzi Wang](wiki/speakers/kenzi-wang.md) (Symbolic Capital) · [Kuleen Nimkar](wiki/speakers/kuleen-nimkar.md) (Solana Foundation) |
| **L** | [Leon Liu](wiki/speakers/leon-liu.md) (Arena builder) · [Lincoln Murr](wiki/speakers/lincoln-murr.md) (Coinbase) · [Louis Mohn](wiki/speakers/louis-mohn.md) (Franklin Templeton) · [Ludwig Schmidt](wiki/speakers/ludwig-schmidt.md) (University of Washington) · [Luki Song](wiki/speakers/luki-song.md) (Chainbase) |
| **M** | [Manveer](wiki/speakers/manveer.md) (OpenGradient) · [Manveer Basra](wiki/speakers/manveer-basra.md) (Prime Intellect) · [Marco De Rossi](wiki/speakers/marco-de-rossi.md) (MetaMask) · [Mark Rydon](wiki/speakers/mark-rydon.md) (Aethir) · [Marko Stokić](wiki/speakers/marko-stokic.md) (Oasis) · [Matt Murray](wiki/speakers/matt-murray.md) (EigenLayer) · [Matt Stephenson](wiki/speakers/matt-stephenson.md) (Pantera Capital) · [Matthew Wang](wiki/speakers/matthew-wang.md) (Vanna Labs, OpenGradient) · [Mayank Mahaur](wiki/speakers/mayank-mahaur.md) (Arena builder) · [Melody He](wiki/speakers/melody-he.md) (The Spartan Group) · [Micah Casella](wiki/speakers/micah-casella.md) (Hypersphere) · [Michael Heinrich](wiki/speakers/michael-heinrich.md) (0G Labs) · [Miguel de Vega](wiki/speakers/miguel-de-vega.md) (Nillion) · [Mike Hanono](wiki/speakers/mike-hanono.md) (Talus Network) · [Mike Merrill](wiki/speakers/mike-merrill.md) (Stanford University) · [Mikhail Avady](wiki/speakers/mikhail-avady.md) (Prodia) · [Milena](wiki/speakers/milena.md) (Sentient) · [Ming Wu](wiki/speakers/ming-wu.md) (0G Labs) · [Minjae Lee](wiki/speakers/minjae-lee.md) (Arena builder) · [Mohamed Baioumy](wiki/speakers/mohamed-baioumy.md) (EXO Labs) · [Muskan Kalra](wiki/speakers/muskan-kalra.md) (Vana) |
| **N** | [Nader Dabit](wiki/speakers/nader-dabit.md) (EigenLayer) · [Negin Raoof](wiki/speakers/negin-raoof.md) (UC Berkeley) · [Net Chanakarn](wiki/speakers/net-chanakarn.md) (SCB 10X) · [Nick Cosby](wiki/speakers/nick-cosby.md) (Modulus Labs) · [Nick Emmons](wiki/speakers/nick-emmons.md) (Allora) · [Nick Havryliak](wiki/speakers/nick-havryliak.md) (Assisterr) · [Nihal Maunder](wiki/speakers/nihal-maunder.md) (Pantera Capital) · [Niraj Pant](wiki/speakers/niraj-pant.md) (Ritual) · [Nisita](wiki/speakers/nisita.md) (elizaOS) · [Niusha Moshrefi](wiki/speakers/niusha-moshrefi.md) (Sentient) |
| **O** | [Oleg Golev](wiki/speakers/oleg-golev.md) (Sentient) |
| **P** | [Paige](wiki/speakers/paige.md) (OpenMind) · [Paul Gebheim](wiki/speakers/paul-gebheim.md) (Sei Labs) · [Paul Veradittakit](wiki/speakers/paul-veradittakit.md) (Pantera Capital) · [Paulina](wiki/speakers/paulina.md) (Arena builder) · [Peiyao Sheng](wiki/speakers/peiyao-sheng.md) (Sentient) · [Pete Sady](wiki/speakers/pete-sady.md) (Nansen) · [Peter Cotton](wiki/speakers/peter-cotton.md) (CrunchDAO) · [Pramod Viswanath](wiki/speakers/pramod-viswanath.md) (Sentient) · [Praneeth](wiki/speakers/praneeth.md) (Ethereal Ventures) · [Prashant Maurya](wiki/speakers/prashant-maurya.md) (Spheron) |
| **Q** | [Quynh Ho](wiki/speakers/quynh-ho.md) (GSR) |
| **R** | [Rakshak Talwar](wiki/speakers/rakshak-talwar.md) (Morpheus Labs) · [Ram Kumar](wiki/speakers/ram-kumar.md) (OpenLedger) · [Ranvir Ran](wiki/speakers/ranvir-ran.md) (Witness Chain) · [Regan Peng](wiki/speakers/regan-peng.md) (PinAI) · [Renç Korzay](wiki/speakers/renc-korzay.md) (Giza) · [Richard Muirhead](wiki/speakers/richard-muirhead.md) (Fabric Ventures) · [Rishin Sharma](wiki/speakers/rishin-sharma.md) (CoinFund) · [Rob Sarrow](wiki/speakers/rob-sarrow.md) (Volt Capital) · [Robbie Klages](wiki/speakers/robbie-klages.md) (The Rollup) · [Robert Drost](wiki/speakers/robert-drost.md) (EigenLayer) · [Robert Myers](wiki/speakers/robert-myers.md) (Manifold) · [Ron Bodkin](wiki/speakers/ron-bodkin.md) (Theoriq) · [Ryan McPeck](wiki/speakers/ryan-mcpeck.md) (MetaMask) |
| **S** | [Salah Alzubi](wiki/speakers/salah-alzubi.md) (Sentient) · [Salman Avestimehr](wiki/speakers/salman-avestimehr.md) (FedML, ChainOpera AI) · [Sam Lehman](wiki/speakers/sam-lehman.md) (Symbolic Capital) · [Sandeep Nailwal](wiki/speakers/sandeep-nailwal.md) (Polygon, Sentient) · [Saneel Sreeni](wiki/speakers/saneel-sreeni.md) (Ritual) · [Sanjay](wiki/speakers/sanjay.md) (Arena builder) · [Scott Trowbridge](wiki/speakers/scott-trowbridge.md) (Stability AI) · [Sean Ren](wiki/speakers/sean-ren.md) (Sahara Labs) · [Seg](wiki/speakers/seg.md) (Sonic Labs) · [Sewoong Oh](wiki/speakers/sewoong-oh.md) (University of Washington, Sentient) · [Shashank Yadav](wiki/speakers/shashank-yadav.md) (Fraction AI) · [Shu Dong](wiki/speakers/shu-dong.md) (Mizu) · [Shubham Agrawal](wiki/speakers/shubham-agrawal.md) (Arena builder) · [Sishir](wiki/speakers/sishir.md) (Spectral) · [Solange Gueiros](wiki/speakers/solange-gueiros.md) (Chainlink) · [Spencer Farrar](wiki/speakers/spencer-farrar.md) (Theory Ventures) · [Sreeram Kannan](wiki/speakers/sreeram-kannan.md) (EigenLayer) · [Stella](wiki/speakers/stella.md) (HashKey Capital) · [Stepan Gershuni](wiki/speakers/stepan-gershuni.md) (cyber.Fund) · [Stephen Hilton](wiki/speakers/stephen-hilton.md) (Space and Time) · [Stone Gettings](wiki/speakers/stone-gettings.md) (Mira Network) |
| **T** | [Tachi](wiki/speakers/tachi.md) (Playgrounds) · [Tarun](wiki/speakers/tarun.md) (Arena builder) · [Tarun Chitra](wiki/speakers/tarun-chitra.md) (Robot Ventures) · [Teana Baker-Taylor](wiki/speakers/teana-baker-taylor.md) (Venice AI) · [Thanapong](wiki/speakers/thanapong.md) (SCB 10X) · [Tharun](wiki/speakers/tharun.md) (Arena builder) · [Tim Khoury](wiki/speakers/tim-khoury.md) (Lightspeed Faction) · [Tommy](wiki/speakers/tommy.md) (Delphi Ventures) · [Tu Vu](wiki/speakers/tu-vu.md) (Virginia Tech and Google) |
| **V** | [Vitalik Buterin](wiki/speakers/vitalik-buterin.md) (Ethereum) |
| **W** | [Will Healy](wiki/speakers/will-healy.md) (Humm Protocol) · [Will Villanueva](wiki/speakers/will-villanueva.md) (BonkBot) |
| **Y** | [Yangsibo Huang](wiki/speakers/yangsibo-huang.md) (Princeton and Google) |
| **Z** | [Zerui Cheng](wiki/speakers/zerui-cheng.md) (Princeton University) · [Zhuolin Yang](wiki/speakers/zhuolin-yang.md) (Nvidia) · [Zoe Meckbach](wiki/speakers/zoe-meckbach.md) (Phala Network) |
<!-- /speakers -->

## Start asking

### From the terminal

You need Python 3.8 or newer. There is nothing to install and no API key.

```bash
git clone https://github.com/dmitrianthon/ask-openagi
cd ask-openagi
python3 ask.py "how do you stop an agent from draining a wallet"
```

| To do this | Run this |
|---|---|
| Hear one person on a subject | `python3 ask.py "prediction markets" --speaker vitalik` |
| Stay inside one topic | `python3 ask.py "who gets paid" --topic data` |
| Pick a year | `python3 ask.py "agent payments" --year 2025` |
| Read what came before and after | `python3 ask.py --read=BO31YoJyZS0:50` |
| See who and what is in here | `python3 ask.py --list speakers` (or `topics`, `talks`) |
| Feed another program | `python3 ask.py "open weights" --json` |

### From an AI agent

Open this folder in Claude Code and ask in plain words, such as "What did investors say about agents in 2025?" The skill in [`.claude/skills/ask-openagi`](.claude/skills/ask-openagi/SKILL.md) tells the agent how to search, read around a result and cite it.

To use it from any folder, copy the skill to `~/.claude/skills/` and change the path in it to where you cloned this repo. Cursor, Codex and other agents that read [`AGENTS.md`](AGENTS.md) get the same instructions.

### By reading

Start with [predictions](wiki/predictions.md), pick a topic above or browse [all videos](wiki/videos.md).

## Before you quote someone

- **Panels don't say who is talking.** The captions have no names, so a panel result lists everyone on stage and says "Speaker not identified". Open the video before you credit a person.
- **Solo talks can include other voices.** A host or an audience member may be speaking in the introduction or Q&A.
- **Captions mishear things.** Names and technical terms suffer most.
- **Some times are estimates.** Captions give a time about once a minute. Results marked "around" are worked out from the word count, and can be off by some seconds.
- **Search matches words, not meaning.** If nothing fits, try the word a speaker would have used.

## Fix or add something

Edit the files in `curated/`, then rebuild:

```bash
python3 scripts/build.py
python3 -m unittest discover tests
```

| File | What it holds |
|---|---|
| `curated/lineups.txt` | Who was in each video |
| `curated/topics.json` | Topics, and the words that count towards them |
| `curated/glossary.json` | Terms and their other spellings |
| `curated/highlights.jsonl` | Quotable lines, lightly cleaned up |
| `curated/predictions.json` | Predictions with a due date |
| `curated/fixes.json` | Caption mistakes to correct everywhere |

To add a video, put its transcript in `transcripts/` in the same format as the others. `data/`, `wiki/` and the tables above are generated, so don't edit them by hand.

The talks belong to the people who gave them. If you're a speaker and want something corrected or removed, open an issue.
