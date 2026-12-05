# Draft 2026-12-05 (slidevideo)

**Status:** published

**Topic:** AI coding agents writing software with no human in the loop
**Why now:** Fresh (under 7 hours old) with strong velocity (31.45) and real discussion (34 comments) on a niche but telling example of agentic coding capability.

## Caption

Someone had an AI agent write a full 3D game in assembly code for a computer from the 1980s.

Not pseudocode. Not a tutorial example. Working assembly for hardware most developers have never touched.

The usual argument against AI writing code is that someone still needs to check it. You need to know the language to catch the mistakes.

This breaks that assumption a bit.

Nobody on that build needed to read assembly fluently to get a working result. The checking happened differently: run it, see if it works, iterate.

That's closer to how I think about agent systems in general.

The value isn't that the agent is unsupervised. It's that the point of supervision moves.

Instead of reviewing every line of output, you're reviewing outcomes:
did the workflow run,
did the data land where it should,
did the automation fail silently or loudly.

That shift is the actual engineering problem in agentic systems right now. Not whether the model can write obscure code. Whether you've built the right checkpoints around it so a wrong output gets caught before it costs you something.

Where do you currently check your automations, at the input, the output, or only when something breaks?

## Sources

- hackernews: https://github.com/needlestack/lest-c64
