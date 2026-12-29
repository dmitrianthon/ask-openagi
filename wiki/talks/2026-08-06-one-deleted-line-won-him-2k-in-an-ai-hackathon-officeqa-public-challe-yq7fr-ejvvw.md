# One Deleted Line Won Him $2K in an AI Hackathon \| OfficeQA Public Challenge

[Watch on YouTube](https://www.youtube.com/watch?v=yQ7FR-ejvVw) · Sentient Arena 2026 · published 2026-08-06 · 1:53

- [FroZi](../speakers/frozi.md), Arena builder

One of the best decisions FroZi made during the OfficeQA Public Challenge was to delete a single line: "You are a financial analyst."

## Transcript

From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.

[0:00](https://www.youtube.com/watch?v=yQ7FR-ejvVw) Hey, I'm Victor. You know me as a Frozy. And I took the second place in the Sentient Arena Challenge. And now I will show you how my agent worked. The whole thing is deliberately simple. The goose harness, a mini next model, one lean prompt of about 16 kilobytes, and seven domain skills. No MCP server. It works bash first straight from the shell. Here's a real question from the benchmark. Total US national defense expenditures for the calendar year 1940. 697 Treasury bulletin files, no lookup table, it has to find and compute the answer itself.

[0:47](https://www.youtube.com/watch?v=yQ7FR-ejvVw&t=47s) First, it finds the right bulletin. Then it reads the monthly column header. And this is where the domain skill earns its keep. The OCR mislabels the years, and there's an extra December 1939 column sitting in front. The agent anchors on the month sequence, drops that stray column, and keeps exactly the 12 calendar 1940 months. It pulls the national defense row, sums those 12 values with plain Python, no NumPy, no SciPy, and writes the answer. 2,602. That matches the official figure exactly. Derived live, no answer table, no web lookup.

[1:33](https://www.youtube.com/watch?v=yQ7FR-ejvVw&t=93s) What set it apart was the document structure skills, a contemporaneous default revision rule, a strict runtime-only design, and a variance-aware submission strategy. That's what carried it to second place. Thanks for a great competition, Sentient.
