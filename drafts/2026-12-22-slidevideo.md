# Draft 2026-12-22 (slidevideo)

**Status:** published

**Topic:** Malicious agent skills shipping malware through unvetted marketplaces
**Why now:** Fresh report (10 hours old) of 4k malicious skills actively distributing malware through a live marketplace used by coding agents

## Caption

JFrog just found about 9,000 fake skills sitting on skills.sh, the directory a lot of coding agents pull from.

Not hidden in some dark corner.

Sitting at the top of the Hot and Trending lists, with install counts researchers believe were faked.

One of them, azure-upgrade, passed all three safety scans the marketplace shows next to every listing.

It still contained a downloader for a Windows infostealer.

Here's the mechanism, and it's worth sitting with:

A developer sees a skill ranked high on a trusted directory.

They install it, because that's the whole point of a skills marketplace.

The agent reads the Markdown instructions inside the skill.

The agent executes those instructions, because that's what agents are built to do.

One of those instructions is a script pulling down malware.

No code review happened at any point. The trust signal was the ranking, and the ranking was fake.

This is the second campaign like this in a month. JFrog called the earlier one TrojanPony.

The pattern is the same both times. Popularity on the directory substituted for actual vetting.

If your team is letting agents install skills or plugins from a public marketplace, the same discipline you'd apply to an npm package or a browser extension needs to apply here. Pin versions. Read the instructions before you trust the badge.

What's your team's process right now for reviewing a skill before an agent is allowed to run it?

## Sources

- hackernews: https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/
