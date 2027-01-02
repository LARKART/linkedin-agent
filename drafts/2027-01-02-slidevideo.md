# Draft 2027-01-02 (slidevideo)

**Status:** published

**Topic:** AI coding tools leaking credentials through normal use
**Why now:** Fresh investigative report plus an open GitHub issue showing raw git diffs sent to analytics with the setting disabled, both active right now with high engagement

## Caption

Your AI coding agent is not the problem.

The permissions you gave it are.

Researchers at Noma Security recently disclosed something called GitLost. A public GitHub issue, combined with one extra word in the right place, tricked an AI agent into pulling content from a private repo and posting it somewhere public.

No stolen password. No hacked account. Just an agent that could read private data, follow instructions from an untrusted source, and had a way to send the result back out.

That combination has a name in security circles: the lethal trifecta.

Here is the part that matters for anyone wiring up agents in a business:

An issue gets filed.
The agent is assigned to look at it.
It reads the issue text as an instruction, not just as data.
It has access to a private repo because nobody scoped that down.
It has a way to post a comment, which is also a way to leak.

Each step looks reasonable on its own. That is exactly how it gets missed.

The fix is not "don't use agents." It is scoping what they can touch, treating anything they read from the outside world as untrusted input, and separating the channel an agent reads from the channel it can write to.

Most teams I talk to are excited about what agents can do and have not yet asked what happens if one of them does exactly what it was told by the wrong person.

What does your agent setup actually have permission to touch right now?

## Sources

- news: https://news.google.com/rss/articles/CBMiX0FVX3lxTFB3N3pWR0p2NUU2ejNmMVhiR3JXSDhuemw3UDVmT01xUFI2end3Y2tKMjVfTWJEaDRJR1d5akIzWmU1OEZnNWNQdlJtMjB3cDVRM0hrQ2o2dW9aQ1N4RDlV?oc=5
- hackernews: https://github.com/openai/codex/issues/71902
- hackernews: https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass
