# ai-project-starter

A tiny, tool-agnostic starter for coding projects that are worked on with AI
assistants — Claude Code, Codex, Cursor, and anything that reads the
[AGENTS.md](https://agents.md) standard.

It makes a project answer two questions from day one:

1. **What are the house rules?** — so an AI assistant (or a new teammate) knows
   how to build, test, and work in the project without guessing.
2. **Did I break anything?** — one command that runs your checks and prints
   `PASS` or `FAIL`.

## What's inside

| File | What it's for |
|------|---------------|
| `AGENTS.md` | The project's house rules: overview, setup/build/run commands, testing, code style, security, commits. The open [AGENTS.md](https://agents.md) standard, read by most AI coding tools. |
| `CLAUDE.md` | A 2-line bridge so Claude Code (which looks for `CLAUDE.md`) reads the same house rules — no second copy to maintain. |
| `check.py` | Your acceptance gate: `python check.py` runs your configured checks and exits `0` (pass) or `1` (fail). Standard library only, no dependencies. |
| `LICENSE` | MIT. |

## Use it

**Starting a new project** — click **“Use this template”** on GitHub to create a
fresh repo pre-loaded with these files. (Or clone this repo and delete its
`.git/` folder.)

**An existing project** — copy `AGENTS.md`, `CLAUDE.md`, and `check.py` into the
repo root.

Then, either way:

1. Open `AGENTS.md` and fill in the `<...>` blanks (project name, build/test
   commands, style notes).
2. Open `check.py` and uncomment/edit the `CHECKS` list for your stack (tests,
   lint, build).
3. Run `python check.py` — you should get a `PASS`.

That's it. Add more only when you actually need it (a `.claude/` rule, a skill, a
git hook) — start minimal and grow on real need.

## Why this shape

- **One source of house rules.** `AGENTS.md` is the open standard; `CLAUDE.md`
  just points at it so Claude Code and Codex read the same file instead of two
  copies that drift apart.
- **A real pass/fail gate.** AI assistants tend to stop when work *looks* done;
  a single `check.py` gives an objective "did it work?" so you review evidence,
  not vibes.
- **Minimal on purpose.** Every extra instruction file is a tax on the
  assistant's attention. This ships the load-bearing basics and nothing else.

## License

MIT — see [LICENSE](LICENSE).
