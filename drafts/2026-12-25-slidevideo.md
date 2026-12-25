# Draft 2026-12-25 (slidevideo)

**Status:** published

**Topic:** Coding agents refusing routine creative work due to over-restrictive policy layers
**Why now:** Two separate HN threads and a Reddit post broke in the last 24-42 hours with high comment velocity around OpenAI Codex banning music composition via code, triggering wide discussion.

## Caption

A coding agent refusing to write a MIDI file is not a story about music.

Two threads this week (HN and Reddit) picked apart reports of OpenAI Codex blocking basic music composition tasks. Not malware, not scraping, just notes and timing written as code.

The pattern people are describing is this: the agent can write almost any software you ask for, but a safety layer sitting on top of it sometimes can't tell a harmless creative request from something risky.

If that pattern holds, here's what it means for anyone building on these agents:

You write a prompt.

It works nine times.

The tenth time, a similar prompt gets refused, for reasons that aren't obvious from the outside.

You can't predict which one it will be.

So you add fallback logic, retries, or a rephrasing step, not because the task was hard, but because the refusal was.

That's a different kind of engineering problem than a bug. A bug is consistent once you find it. A refusal like this can be inconsistent by design.

The fix teams are describing isn't arguing with the model. It's building workflows that expect refusals as a normal input and route around them, the same way you'd handle a flaky API.

Has anyone on here hit a refusal on a task that had nothing to do with actual risk?

## Sources

- hackernews: https://github.com/openai/codex/issues/70477
- hackernews: https://www.reddit.com/r/codex/s/Tgrc4tzo4a
- hackernews: https://www.reddit.com/r/codex/comments/1ysbqke/did_openai_just_ban_codex_from_composing_music/
