---
title: "The tools I built for myself in 2026"
---

None of these is a product, and I'm not selling anything. Each one fixes something that annoyed me in my own work, and each was built with [Claude Code](https://claude.com/claude-code).

I think this is the best time there has been for a programmer to build tools that fit their own workflow exactly. A tool that would never have been worth a month of evenings is now worth an afternoon. This is my evidence from one year: thirteen tools, about 3,300 commits and 140 releases, in five languages.

**With a dozen terminals open, I couldn't tell which one was which.**
[montty](https://github.com/tednaleid/montty) is a macOS terminal with vertical tabs and a color for each repo.

![The montty window: a sidebar of large tab names, each tinted a different color, beside a terminal split into three panes](/images/2026/12/tools-montty.png)

**I wanted a mind map I could drive entirely from the keyboard, inside my notes.**
[limn](https://github.com/tednaleid/limn) is a keyboard-first mind map editor. It is an [Obsidian plugin](https://community.obsidian.md/plugins/limn), a macOS app, and it [runs in the browser](https://tednaleid.github.io/limn/).

![A mind map being edited with the keyboard: moving between nodes, adding a child and a sibling, then jumping to a node by its label](/images/2026/12/tools-limn.gif)

**On screen shares I wanted to circle the thing I was pointing at.**
[fiti](https://github.com/tednaleid/fiti) draws over any app when I press a hotkey, and the drawing fades after a few seconds.

![The word fiti written by hand over a web page, then the page's title highlighted with three arrows drawn toward it](/images/2026/12/tools-fiti.gif)

**Making a captioned GIF from a video took too many tools.**
[muto](https://github.com/tednaleid/muto) turns part of a video into a GIF, with trimming, cropping, zoom and captions. The two GIFs above were made with it.

![The muto window with a video open: a preview with the settings panel over it, and below it the caption track, the zoom track and the timeline](/images/2026/12/tools-muto.png)

**I wanted to read and search a YouTube video instead of scrubbing through it.**
[quoth](https://github.com/tednaleid/quoth) is a browser extension for [Chrome](https://chromewebstore.google.com/detail/quoth/gmhblbmmgbhmbanacbdikjpephmdkeab) and [Firefox](https://addons.mozilla.org/en-US/firefox/addon/quoth/) that puts a clickable transcript beside the video.

![A YouTube video with the quoth side panel beside it, showing the transcript with the current sentence highlighted](/images/2026/12/tools-quoth.png)

**I was tired of reminding the agent to use my `just` recipes instead of raw `pytest`.**
[veer](https://github.com/tednaleid/veer) checks each command Claude Code wants to run against my rules, and rewrites or blocks it. The other Claude Code helpers I use are in [claude-plugins](https://github.com/tednaleid/claude-plugins).

**I didn't trust that iCloud Drive had put the same files on both of my Macs.**
[sumpig](https://github.com/tednaleid/sumpig) fingerprints a directory tree and reports exactly what differs between two copies.

**I wanted the Slack conversations I can see as searchable files I own.**
[slarc](https://github.com/tednaleid/slarc) archives them to disk.

## Too specific to be anyone's product

These are the ones I like best as evidence. Nobody would build them to sell, and now they exist anyway.

- An overnight car charge failed and I found out in the morning. [grounded](https://github.com/tednaleid/grounded) watches my ChargePoint charger from the menubar.
- I wanted a devotion planner for a game I play, with no ads. [grimdawn-devotions](https://github.com/tednaleid/grimdawn-devotions) is a [Grim Dawn planner](https://tednaleid.github.io/grimdawn-devotions/) in the browser.
- Slack won't let me hide buttons I never use. [hackslack](https://github.com/tednaleid/hackslack) applies my own CSS to the Slack desktop app.
- Elgato's own software for my key lights was flaky, and the lights kept drifting out of step. [keylight](https://github.com/tednaleid/keylight) holds them all to one setting.
