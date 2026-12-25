---
title: "Bespoke tools I built for myself in 2026"
image: /images/2026/12/tools-fiti-card.png
---

> As C. S. Lewis said to me long ago, more or less – (I do not suppose my memory of his dicta is any more precisely accurate than his of mine: I often find strange things attributed to me in his works) – ‘if they won’t write the kind of books we want to read, we shall have to write them ourselves; but it is very laborious’.
>
> J.R.R. Tolkien

I've long thought this also applies to software development tools. Recently, the "very laborious" part has fallen away.

Tools perfectly tailored to your tastes are now within reach of every developer.

In 2026, I created over a dozen tools that scratch an itch I had. I'm not sure if anyone else has these same issues, but that wasn't the point. They were irritating to me, so I "fixed" them myself.

### montty

**With 6 tabs and 5 Claude Code instances running, I kept asking "Where the hell am I again?"**

[montty](https://github.com/tednaleid/montty) is a macOS [Ghostty](https://ghostty.org)-based terminal with vertical tabs, and a color for each repo, tab and surface that gives a sense of place. Montty's repo is a white-to-red gradient, limn is green-to-cyan, muto is blue-to-white. Colors are hashed from the repo and can be overridden.

![The montty window: a sidebar of large tab names, each tinted a different color, beside a terminal split into three panes](/images/2026/12/tools-montty.png)

### limn

**I wanted a keyboard-driven mind map that I could use inside Obsidian.**

[limn](https://github.com/tednaleid/limn) is a keyboard-first mind map editor. It is an [Obsidian plugin](https://community.obsidian.md/plugins/limn), a macOS app, and it [runs in the browser](https://tednaleid.github.io/limn/).

![A mind map being edited with the keyboard: moving between nodes, adding a child and a sibling, then jumping to a node by its label](/images/2026/12/tools-limn.gif)

### fiti

**When sharing my screen I wanted to be able to annotate it to highlight what I'm presenting.**

[fiti](https://github.com/tednaleid/fiti) creates a drawing layer on top of my apps. It has pen, arrow, and text controls and can optionally fade drawings out after a few seconds.

![The word fiti written by hand over a web page, then the page's title highlighted with three arrows drawn toward it](/images/2026/12/tools-fiti.gif)

### muto

**I wanted to make meme GIFs from YouTube clips, but the existing tool I used was no longer supported.**

[muto](https://github.com/tednaleid/muto) turns part of a video into a GIF, with trimming, cropping, zoom and captions. The two GIFs above for fiti and limn were made with it. It has a CLI that can be easily used by agents.

![The muto window with a video open: a preview with the settings panel over it, and below it the caption track, the zoom track and the timeline](/images/2026/12/tools-muto.png)

quick example meme made with Muto:

![A crate captioned "ANXIETY" is nailed shut, then wheeled into a vast warehouse, captioned "DEALING WITH MY FEELINGS"](https://github.com/user-attachments/assets/77d997d0-7635-441a-bacd-d9a6d48babcc)

### quoth

**I was tired of scrubbing through YouTube videos to find a specific section, and I wanted to follow along with transcripts.**

[quoth](https://github.com/tednaleid/quoth) is a browser extension for [Chrome](https://chromewebstore.google.com/detail/quoth/gmhblbmmgbhmbanacbdikjpephmdkeab) and [Firefox](https://addons.mozilla.org/en-US/firefox/addon/quoth/) that puts a clickable transcript beside the video.

![A YouTube video with the quoth side panel beside it, showing the transcript with the current sentence highlighted](/images/2026/12/tools-quoth.png)

### veer

**I was tired of reminding the agent to use my `just` recipes instead of reinventing the raw commands every time.**

[veer](https://github.com/tednaleid/veer) checks each command Claude Code wants to run against my rules, and rewrites or blocks it. The other Claude Code helpers I use are in [claude-plugins](https://github.com/tednaleid/claude-plugins).

### sumpig

**I didn't trust iCloud Drive to sync my files and I wanted proof of it being terrible.**

[sumpig](https://github.com/tednaleid/sumpig) fingerprints a directory tree and reports exactly what differs between two copies. It's very fast.

![A dew-covered spider web in a barn doorway with the words "SUM PIG" woven into it, after the web in Charlotte's Web](/images/2026/12/tools-sumpig.png)

### slarc

**I wanted to make specific Slack conversations available to an agent without giving it the keys to everything.**

[slarc](https://github.com/tednaleid/slarc) archives them to disk and lets me listen to specific channels and set retention rules.

## A few additional niche things I created that almost no one else would want

All of these are too small to be anything like a product, but they were painful for me, so I created them.

- An overnight car charge failed and I found out the next morning when I needed a full charge. [grounded](https://github.com/tednaleid/grounded) watches my ChargePoint charger from the menubar.
- I played a bunch of [Grim Dawn](https://www.grimdawn.com/), a decade-old ARPG that I love. It's like Diablo 4 or Path of Exile 2 and has really fun build crafting. There's a part of build crafting called "devotions" that is complex and not well explained in the game. I made [grimdawn-devotions](https://github.com/tednaleid/grimdawn-devotions), a [planner that runs in the browser](https://tednaleid.github.io/grimdawn-devotions/), to help me figure out my builds.
- Slack is built on top of Electron, but doesn't allow styling natively. Well, I can fix that up with [hackslack](https://github.com/tednaleid/hackslack). It applies my own CSS to the Slack desktop app.
- Elgato's own software for my key lights was flaky, and not something I trusted. [keylight](https://github.com/tednaleid/keylight) directly controls my lights from a menubar app or a global keybinding.

## Make your own perfect tools

These are all MIT-licensed open-source apps on my personal GitHub. Each is exactly what I wanted it to be.

You're welcome to use them, but if you ask me for significant changes, you're missing the point.

I'm going to tell you to fork the repo and make the tool that's perfect for you.