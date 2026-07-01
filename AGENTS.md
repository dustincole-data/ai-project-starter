# <PROJECT NAME>

<!--
This is the project's "house rules" file, read by AI coding assistants (Claude
Code, Codex, Cursor, ...) via the open AGENTS.md standard (https://agents.md).
Keep it flat, factual, and under ~200 lines — long files get skimmed and adhered
to less. Write concrete, verifiable lines ("run `npm test` before committing"),
not vague ones. Fill in every <...> and delete guidance comments like this one.
-->

## Overview

<One or two sentences: what this project is and what it does.>

## Setup

- Install dependencies: `<npm install | uv sync | pip install -e .>`
- Run locally: `<npm run dev | python -m app>`

## Build & test

- Build: `<npm run build | make>`
- Test: `<npm test | pytest>`
- **Acceptance gate — run before every commit:** `python check.py` (must print `PASS`).

## Code style & structure

- Stack: `<language / framework + version, e.g. "TypeScript, React 19, Node 20">`
- Layout: `<where things live, e.g. "API handlers in src/api/, UI in src/components/">`
- Formatting / linting: `<e.g. "Prettier + ESLint; run npm run lint">`
- Conventions worth stating once: `<naming, error handling, etc.>`

## Security & secrets

- Never commit secrets. Secrets live in `<.env (gitignored) | your secret manager>`.
- Off-limits: `<anything an assistant must not touch, e.g. "don't hand-edit migrations/">`

## Commits & pull requests

- Commit style: `<e.g. "Conventional Commits: feat:, fix:, chore:">`
- Don't commit unless `python check.py` passes.
- Pull requests: `<e.g. "small and focused; describe what changed and why">`

## How we write (optimal & concise)

Applies to code comments, docs, commit messages, and any notes an assistant
produces in this repo:

- Lead with the result. Cut filler, restating, hedging, and narration.
- Keep every load-bearing detail — concise means high signal, not just short.
- Prefer the simplest thing that works; add complexity only on a proven need.
- Structure over prose where it helps (bullets, tables); link instead of paste.

## Keeping this file healthy

- Add a rule only after the assistant gets something wrong twice — don't
  pre-stuff edge cases.
- If a rule turns into a multi-step procedure, move it into a skill/command.
- Review occasionally: for each line ask "would removing this cause a mistake?"
  If not, delete it.
