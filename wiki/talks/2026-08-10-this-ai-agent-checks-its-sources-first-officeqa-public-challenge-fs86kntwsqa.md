# This AI Agent Checks Its Sources First \| OfficeQA Public Challenge

[Watch on YouTube](https://www.youtube.com/watch?v=fs86kNtwsQA) · Sentient Arena 2026 · published 2026-08-10 · 3:24

- [Minjae Lee](../speakers/minjae-lee.md), Arena builder

Most AI agents don't just get the math wrong, they also get the number from the wrong place: outdated table, mismatched row, wrong year.

## Highlights

Lightly cleaned up from the captions.

> “Reliable answers require grounded sources. Reliable improvement requires measured changes. Ground every answer, gate every improvement.”
>
> Minjae Lee. [This AI Agent Checks Its Sources First \| OfficeQA Public Challenge](../../wiki/talks/2026-08-10-this-ai-agent-checks-its-sources-first-officeqa-public-challenge-fs86kntwsqa.md), [2:24](https://www.youtube.com/watch?v=fs86kNtwsQA&t=144s)

> “The research loop can collect evidence, but it cannot silently change the runtime.”
>
> Minjae Lee. [This AI Agent Checks Its Sources First \| OfficeQA Public Challenge](../../wiki/talks/2026-08-10-this-ai-agent-checks-its-sources-first-officeqa-public-challenge-fs86kntwsqa.md), [1:34](https://www.youtube.com/watch?v=fs86kNtwsQA&t=94s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=fs86kNtwsQA) Hello, this is Minje Li. I placed fifth in the 19th annual office QA challenge. I built this system around two principles: ground every answer and gate every improvement. In Treasury Bulletin QA, a correct automatic can still point to the wrong answer. The issue table row, column, unit, and vintage all matter. The agent has to find the right source coordinate before it calculates. Here's what that looks like in runtime. The model starts by routing the question.

[~0:27](https://www.youtube.com/watch?v=fs86kNtwsQA&t=27s) The agent then narrows the documents and pulls out supporting evidence and records a grounded answer. It tests the answer against the source ones. If a strict literal match exposes a specific mismatch, the agent can revise the answer and record it again. Then it stops. There is no open-ended retry loop here.

[0:46](https://www.youtube.com/watch?v=fs86kNtwsQA&t=46s) Here is one example about two-year Treasury notes due in July 1984. The agent finds the August 1982 Treasury Bulletin, opens the right section, and pulls the exact passages for total tenders and accepted exchanges. It converts the units, calculates the ratio, and receives a local verifier reward of one. The next two examples use different masks. On the left, the agent finds 14 fiscal year rows and fits in wireless line.

[~1:11](https://www.youtube.com/watch?v=fs86kNtwsQA&t=71s) On the right, it finds the correct FFO table and computes a box cost difference. In both cases, you can trace the answer back through the calculation to the exact source. These are four separate flow core runs replayed from recorded artifacts rather than one live run. The first run fits in wireless line. The second computes a box cost difference.

[1:34](https://www.youtube.com/watch?v=fs86kNtwsQA&t=94s) The third calculates a ratio from two coded passages. And the fourth calculates a geometric mean. All four answers receive a verifier reward of one. This final panel is separate. An offline Thompson sample picks a candidate arm, sees one reward, and updates the better posterior. That happens in the research harness outside the solver runtime. Now we move answering question to testing changes. The research loop can collect evidence, but it cannot silently change the run time.

[~2:06](https://www.youtube.com/watch?v=fs86kNtwsQA&t=126s) An operator documents each candidate before testing. T1 temporarily loads it, runs a sample task, records the score and posterior, and restores the original skills. A period gates then compares it with the canonical setup on the same panel and records prompt false.

[2:24](https://www.youtube.com/watch?v=fs86kNtwsQA&t=144s) The recovered system has no automatic procedure for permanently promoting a candidate. The evidence goes back to the operator, who decides what should change. These are reconstructed same panel summaries for three candidate configurations. Candidate C 35 gave us useful evidence, but its score was lower. Candidate C 91 had the strongest observed result, so the operator selected it. Candidate C 93 came later, but scored below C 91 and did not replace it.

[~2:54](https://www.youtube.com/watch?v=fs86kNtwsQA&t=174s) These numbers explain the choice between candidates. They are reconstructed summaries rather than T1 output or a castle score curve. The same idea applies to both parts of the system. Before answering a question, the agent grounds its source. Before changing the run time, the operator measures the candidate.

[3:14](https://www.youtube.com/watch?v=fs86kNtwsQA&t=194s) Reliable answers require grounded sources. Reliable improvement requires measured changes. Ground every answer, gate every improvement.
