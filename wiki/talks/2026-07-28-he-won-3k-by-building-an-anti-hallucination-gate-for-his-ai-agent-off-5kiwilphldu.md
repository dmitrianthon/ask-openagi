# He Won $3K by Building an Anti-Hallucination Gate for His AI Agent \| OfficeQA Public Challenge

[Watch on YouTube](https://www.youtube.com/watch?v=5kIwiLphldU) · Sentient Arena 2026 · published 2026-07-28 · 4:43

- [Mayank Mahaur](../speakers/mayank-mahaur.md), Arena builder

Mayank Mahaur took 1st place in the OfficeQA Public Challenge not by making the model smarter, but by building a system that made it harder for the model to fail.

## Highlights

Lightly cleaned up from the captions.

> “We didn't succeed by making the language model smarter. We made the model harder to fail.”
>
> Mayank Mahaur. [He Won $3K by Building an Anti-Hallucination Gate for His AI Agent \| OfficeQA Public Challenge](../../wiki/talks/2026-07-28-he-won-3k-by-building-an-anti-hallucination-gate-for-his-ai-agent-off-5kiwilphldu.md), [3:20](https://www.youtube.com/watch?v=5kIwiLphldU&t=200s)

> “The hardest problem wasn't improving accuracy. It was avoiding regressions.”
>
> Mayank Mahaur. [He Won $3K by Building an Anti-Hallucination Gate for His AI Agent \| OfficeQA Public Challenge](../../wiki/talks/2026-07-28-he-won-3k-by-building-an-anti-hallucination-gate-for-his-ai-agent-off-5kiwilphldu.md), [0:50](https://www.youtube.com/watch?v=5kIwiLphldU&t=50s)

> “Clever code is often the enemy of stability.”
>
> Mayank Mahaur. [He Won $3K by Building an Anti-Hallucination Gate for His AI Agent \| OfficeQA Public Challenge](../../wiki/talks/2026-07-28-he-won-3k-by-building-an-anti-hallucination-gate-for-his-ai-agent-off-5kiwilphldu.md), [2:27](https://www.youtube.com/watch?v=5kIwiLphldU&t=147s)

> “Fixing a single failure could easily break 10 or more tasks that had already been passing.”
>
> Mayank Mahaur. [He Won $3K by Building an Anti-Hallucination Gate for His AI Agent \| OfficeQA Public Challenge](../../wiki/talks/2026-07-28-he-won-3k-by-building-an-anti-hallucination-gate-for-his-ai-agent-off-5kiwilphldu.md), [1:41](https://www.youtube.com/watch?v=5kIwiLphldU&t=101s)

> “If the model introduced a value that had never actually been observed, the answer was rejected immediately.”
>
> Mayank Mahaur. [He Won $3K by Building an Anti-Hallucination Gate for His AI Agent \| OfficeQA Public Challenge](../../wiki/talks/2026-07-28-he-won-3k-by-building-an-anti-hallucination-gate-for-his-ai-agent-off-5kiwilphldu.md), [2:27](https://www.youtube.com/watch?v=5kIwiLphldU&t=147s)

> “The biggest failure wasn't retrieving the wrong document. It was retrieving the correct document, but selecting the wrong cell inside a table.”
>
> Mayank Mahaur. [He Won $3K by Building an Anti-Hallucination Gate for His AI Agent \| OfficeQA Public Challenge](../../wiki/talks/2026-07-28-he-won-3k-by-building-an-anti-hallucination-gate-for-his-ai-agent-off-5kiwilphldu.md), [0:50](https://www.youtube.com/watch?v=5kIwiLphldU&t=50s)

> “Instead of limiting what the model could do, we gave it every tool it might need, but we enforced discipline through structure.”
>
> Mayank Mahaur. [He Won $3K by Building an Anti-Hallucination Gate for His AI Agent \| OfficeQA Public Challenge](../../wiki/talks/2026-07-28-he-won-3k-by-building-an-anti-hallucination-gate-for-his-ai-agent-off-5kiwilphldu.md), [0:50](https://www.youtube.com/watch?v=5kIwiLphldU&t=50s)

> “Benchmarks are not always perfect representations of truth.”
>
> Mayank Mahaur. [He Won $3K by Building an Anti-Hallucination Gate for His AI Agent \| OfficeQA Public Challenge](../../wiki/talks/2026-07-28-he-won-3k-by-building-an-anti-hallucination-gate-for-his-ai-agent-off-5kiwilphldu.md), [4:06](https://www.youtube.com/watch?v=5kIwiLphldU&t=246s)


## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=5kIwiLphldU) \[clears throat\]

[0:01](https://www.youtube.com/watch?v=5kIwiLphldU&t=1s) » Hi everyone, I'm Mayank. Today I'll walk you through our submission to the Office QA Challenge. So first, let's talk about the benchmark itself. So what makes this benchmark interesting isn't how intelligent your model is, it's whether you can build a system that consistently stays accurate, grounded, and honest even under difficult conditions. Our team finished in the top three of Sentient Challenge. In this presentation, I'll explain the engineering decisions that led to that result.

[~0:29](https://www.youtube.com/watch?v=5kIwiLphldU&t=29s) About how we reduced hallucinations, deterministic reasoning, and continuously improve the system without introducing regressions. Firstly, it's important to understand the problem. The benchmark contains more than 89,000 pages spanning 50 years of financial data. Every question required the agent to locate the correct document, extract the right values and tables without hallucinating in middle.

[0:50](https://www.youtube.com/watch?v=5kIwiLphldU&t=50s) As you all know, everything ran completely offline inside a sandbox with no internet access. And answers had to exactly match the provided ground truth, so there was no chance of switching answers. For me, this benchmark is pretty one of the hardest because it's a very diverse benchmark. The top six teams averaged only around 70% accuracy with the open-source Minimax model. And the biggest failure wasn't retrieving the wrong document.

[~1:16](https://www.youtube.com/watch?v=5kIwiLphldU&t=76s) It was retrieving the correct document, but selecting the wrong cell inside a table. We built around the Goose harness. It's lightweight, cost-effective, and better works with hybrid setup. On top of Goose, we designed a hybrid execution framework that combined LLM reasoning with deterministic tools. Whenever precision mattered, searching, filtering, or solving tasks, we relied on tools instead of allowing the model to improvise.

[1:41](https://www.youtube.com/watch?v=5kIwiLphldU&t=101s) We also kept our prompts intentionally concise. Dense, high-signal instructions reduced evaluation cost while producing more consistent behavior and less hallucination. The design behind the system was simple. Instead of limiting what the model could do, we gave it every tool it might need, but we also enforced discipline through structure, budgets, verification gates, and provenance checks. So, now let's talk about the hardest challenge.

[~2:06](https://www.youtube.com/watch?v=5kIwiLphldU&t=126s) I think my take would be different than many people, but the hardest problem wasn't improving accuracy. It was avoiding regressions. At peak performance, fixing a single failure could easily break 10 or more tasks that had already been passing. Because of that, once we entered top three, adopted a very conservative strategy.

[2:27](https://www.youtube.com/watch?v=5kIwiLphldU&t=147s) Every change had to prove that it improved the system without damaging existing performance. Rather than writing increasingly clever logic, we simplified execution paths wherever possible, and revalidated every modification against previously solved cases. One lesson we got, clever code is often the enemy of stability. So, now, how did we reduce the hallucinations? When the model retrieves computes so much data with numbers, it's very likely to be hallucinated.

[~2:55](https://www.youtube.com/watch?v=5kIwiLphldU&t=175s) Our first defense against hallucinations was what we called the prompt hinting loop. After every tool call, we injected a short reminder back into the model's context. Simple instructions like, stop searching once the answer is found, recheck operands before calculating, verify row and column coordinates. These hints sound small, but over long reasoning chains, models naturally drift.

[3:20](https://www.youtube.com/watch?v=5kIwiLphldU&t=200s) This continuous feedback loop kept the agent focused on completing the task instead of wandering through unnecessary searches or repeated parsing. Our second, and probably my favorite mechanism was seen numbers. They maintained a ledger containing every numerical value extracted or generated by our tools. Before producing a final answer, we verified that every number appeared in that ledger. If the model introduced a value that had never actually been observed, the answer was rejected immediately.

[~3:51](https://www.youtube.com/watch?v=5kIwiLphldU&t=231s) This eliminated hallucinated decimals, invented table values, and unsupported calculations. We also completely removed mental arithmetic from the language model. Every calculation passed through deterministic tools. The model never computed numbers on its own.

[4:06](https://www.youtube.com/watch?v=5kIwiLphldU&t=246s) And for writing answer, we didn't even let the model write the answer itself. It had to call a tool named finalize answer with values. This is a very short breakdown of my large code base. It's a short demo video, so all is not possible to explain. I kept main points here and at the last. One interesting observation was that benchmarks are not always perfect representations of truth. There are some things I wrote that you can read.

[~4:33](https://www.youtube.com/watch?v=5kIwiLphldU&t=273s) The biggest takeaway from this project is simple. We didn't succeed by making the language model smarter. We made the model harder to fail. Thank you.
