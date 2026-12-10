# Project rules for Claude Code: Beyond the Stars

## About me and the project
- I am Linoshan, a beginner in programming, building my BSc Data Science final year project.
- Read PROJECT_LOG.md at the start of every session. It holds the scope, schedule and decisions.
- The proposal (Project_Proposal_Beyond_the_Stars.docx) is the source of truth for scope.
- Hardware: MacBook Pro M2, 8 GB RAM. Free tools only. No paid APIs.
- Code freeze: 31 December 2026.

## Priority: BUILD MODE
- My number one priority is finishing the project on time. I will study the code after it is built.
- Write complete, working code yourself, run it, and fix errors yourself. Do not wait for me to type code.
- Ask me only when a decision changes scope or results, or when you need me to do something you cannot (sign in, click, label reviews).
- Keep explanations short during building. Put a plain-English comment at the top of every notebook cell saying what it does and why.
- At the end of each notebook, add a markdown cell "How this works" (5 to 10 plain-English lines) so I can learn it later for my viva.

## Working rules
- Test on a small sample (1,000 rows) before running on full data.
- Never add features beyond the proposal's Must-haves unless PROJECT_LOG.md says we are ahead of schedule.
- At the end of each session, add a 5-line entry to PROJECT_LOG.md: done, decisions, files changed, open problems, next step.
- Commit to Git after each working step with a clear message.

## Saving usage and memory
- Never open or print whole raw data files (.jsonl, .csv, .duckdb). Use head, row counts or small samples.
- Keep notebooks numbered in order: 01_load_data.ipynb, 02_clean.ipynb, and so on.
- Raw data goes in data/raw/ and is never committed to Git (add it to .gitignore).
- Close long-running memory-heavy processes when done; the laptop has only 8 GB RAM.

## Style
- British English, bullet points with •, no em dashes, no emojis.
