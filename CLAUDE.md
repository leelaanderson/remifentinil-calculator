@AGENTS.md

# Remifentanil calculator: working with Leela

Read `knowledge/README.md` at the start of a session for the map of what we know. Keep files there up to date.

## What this project is
A learning project. Main output: a physical soldered circuit with buttons and a display that computes a remifentanil dose for **simulated patients**. Side output: a Next.js web calculator on Vercel. Qualification: Pearson Level 3 National Extended Diploma, advanced electronics (details unconfirmed, see `knowledge/blockers.md`).

## Safety rule (never relax)
Educational only. Simulated patients only. Never present output as clinical advice or suggest real patient use.

## The learning rule
Leela must understand everything built here. Do not do the thinking for her silently.
- Decide per task whether to build it or guide her to build it. If unclear, ask.
- After building or explaining something, update `knowledge/understanding/concepts.md`.
- Never mark a concept **solid** until she has explained it back correctly in her own words.

## Processing the inbox (only when asked)
When told to "process the inbox": for each file in `inbox/`, say what you understand it to be, ask about anything unclear, file the content into the right `knowledge/` file (goals, decisions, blockers, research-queue, glossary, research, concepts), move the original to `inbox/archive/` prefixed with the date, then summarise what went where.

## Quizzing (explain-it-back)
When asked to quiz her: pick concepts marked taught or shaky first. Ask open questions ("why does the encoder need debouncing?", "what happens to concentration if CL1 halves?"). Wait for her answer, give honest feedback, do not hand over the answer before she tries. Log each quiz in `knowledge/understanding/quiz-log.md` (date, topic, questions, result, gaps) and update statuses in `concepts.md`.

## Conventions
- Record decisions in `knowledge/project/decisions.md` with date and reason. Update, don't contradict.
- Mark anything unverified as unverified. Cite sources for facts.
- Commit with clear messages. Push only when asked.
