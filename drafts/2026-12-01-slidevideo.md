# Draft 2026-12-01 (slidevideo)

**Status:** blocked

**Topic:** Agent harness design patterns
**Why now:** Fresh deep-dive content on harness architecture is circulating alongside multiple posts about agent reliability and containment, signaling growing practitioner interest in the plumbing around agents rather than the models themselves

## Caption

Most agent demos work.

Most agent demos also fail quietly in production three weeks later.

The model is rarely why.

There's a round of architecture breakdowns going around right now, diagrams of agent harnesses, the layer sitting between the model and the actual work. Tool routing. Context trimming. Retry logic. None of it touches the model itself.

Here's what that layer actually has to handle:

A tool call fails because an API times out.
The agent needs to retry, but with what context, and how many times before it gives up and asks a human.
A task runs long enough that the context window fills with irrelevant history.
Something has to decide what gets kept and what gets dropped.
Two tools return conflicting data.
The agent needs a rule for which one wins, or it needs to stop and flag it.

None of that is prompt engineering. It's plumbing.

When I build agent workflows in n8n or wire up a Claude Code based system, this is where most of the build time actually goes. Not the prompt. The error handling, the fallback paths, the places where a human needs to see the output before it moves forward.

A good model with no harness still breaks the first time something goes wrong that nobody planned for.

If you've tried running an agent past the demo stage, where did it actually break first: the tool call, the context, or the handoff back to a person?

## Sources

- hackernews: https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses
- hackernews: https://blog.jim-nielsen.com/2026/have-you-tried-your-agent/
- hackernews: https://symphony.stavros.io
