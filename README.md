# Charles Murillon's AI skills

Skills I use every day with AI agents. One for now.

## anti-midwit

AI builds dashboards, reports and pages fast, so it puts EVERYTHING in them. A human has 2 eyes, a mouse and a few seconds. This skill cuts the page down to the answer the reader came for.

How it works:

1. It writes down who reads the page and the one question they need answered.
2. It builds 3 rough layouts and keeps the one a stranger reads fastest.
3. It runs 6 more passes (unit, answer, coherence, reading, order, finish), each one checked by a fresh AI agent with zero context that has to find the answer.
4. It deletes anything that can go without losing the answer, and checks the layout on phone, tablet and desktop.

It changes how the answer looks, never the answer itself. When the source data looks wrong, it tells you instead of fixing it quietly.

## Install

Claude Code:

```
/plugin marketplace add funkycharlie69/charlesmurillon-skills
/plugin install charlesmurillon-skills@charlesmurillon-skills
```

The skill then shows up as `charlesmurillon-skills:anti-midwit`. It triggers on its own when your agent builds or reviews something a person will read, or call it by name.

Any other agent that reads `SKILL.md` files: copy the `skills/anti-midwit` folder into that agent's skills folder.

## License

MIT, see [LICENSE](LICENSE). Made by Charles Murillon.
