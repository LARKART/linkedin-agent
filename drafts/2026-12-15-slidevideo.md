# Draft 2026-12-15 (slidevideo)

**Status:** published

**Topic:** MCP vs CLI benchmarking for coding agents
**Why now:** Fresh benchmark data published in the last hours directly measuring agent tool-access patterns, a topic directly relevant to orchestration decisions

## Caption

Your model choice is probably not the bottleneck.

How the agent calls its tools might be.

A HackerNoon writeup this week ran 70 Claude Code sessions comparing two setups: one where the agent used an MCP server to reach its tools, one where it just ran plain CLI commands.

Same model. Same tasks. Different wiring underneath.

The reported gap wasn't small. Reliability and cost moved more based on the access pattern than anything to do with which model was behind it.

That tracks with what I keep seeing in agent builds generally.

People spend weeks picking between Claude, GPT, whatever's newest.

Then they wire the tool-calling layer in an afternoon and wonder why the agent is flaky.

The pattern usually looks like this:

Agent needs to call a tool.

It goes through a server layer that adds a translation step.

That step adds latency.

Latency adds retries.

Retries add cost.

Multiply that across 70 runs and the gap compounds into something you can actually measure.

A direct CLI call skips that translation. Fewer moving parts between the agent's decision and the action happening.

None of this means MCP is wrong. It solves a real problem when you need a standard interface across many tools and many agents.

But if you're building one agent for one clear job, the standardized layer might be solving a problem you don't have yet.

When you're setting up tool access for an agent, are you choosing MCP because the job needs it, or because it's become the default?

## Sources

- news: https://news.google.com/rss/articles/CBMikgFBVV95cUxPZnJVMDFwWnNxNmRZemw4NExWR1o3UlZJdVREd3hSM1ZPQnVFV2tlMnJOdDQ4b25yRTFvcU4xMXEtOVowMWx2ZHFlTEs5VnhhbEhSSEJrNEVQNkR5UjhESS1QT0h0ZkFqVmtVZklKYU5IZVZhdjhLNmF5Ulc0VzlYUU04UnNyQWR0eTNxUkIwSzZzZw?oc=5
