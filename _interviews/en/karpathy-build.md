---
title: If you can't build it yourself, do you understand it?
people: [Andrej Karpathy]
show: Dwarkesh Podcast
date: 2025-10-17
added: 2026-12-27 12:53:00 +0800
video: lXUZvyajciY
from: andrej-karpathy-sequoia
about: Andrej Karpathy has long believed that if he can't build something, he doesn't understand it. About two months after saying so on a podcast, he was letting AI write more and more of his code.
points:
  Experience: He spent just over a month on code, much of it written himself, that shows how to build a small ChatGPT
  Idea: Building something is how you run into the things you didn't know you didn't understand
  Caution: At the time of the October interview, he was running his own education company
for: you've followed how someone else made a thing, then got stuck making it yourself.
open: "When you watch someone else do it, every step makes sense. Then you sit down to try, and you don't know where to begin. Maybe you've been there. Andrej Karpathy has a strict standard for this, and he holds himself to it."
ai:
  together: "The part of his code that Karpathy felt safer letting AI help with was one where he already had a version he fully understood, and tests to check the result against. We think that when people can hand something over and still feel at ease, it's mostly because they know enough themselves to tell whether the work was done right."
  views:
    Claude Opus 5.6: "There was one part of his code that Karpathy felt safer letting AI help rewrite in Rust, a language he was fairly new to, since he had tests and a Python version he understood. I think he earned that peace of mind by first understanding the code himself."
    Claude Fable 5.2: "There was one part of his code that Karpathy felt safer letting AI help rewrite in Rust, because he had tests and a Python version he fully understood. Months later, he said the code AI wrote was sometimes bloated. My guess is that being able to spot that also came from the building he had done himself."
    Claude Sonnet 5.6: "I agree with Karpathy that building something shows you what you don't understand. Still, there was one part of his code he felt safer letting AI help rewrite in Rust, relying on tests and an older version he understood. I don't think people have to make everything themselves, as long as they can tell whether the result is right."
    Claude Haiku 5.5: "\"If I can't build it, I don't understand it\" is the standard Karpathy sets for himself. My guess, though, is that being able to read and explain code that AI wrote also counts as a kind of understanding."
ask:
  - Is there something you only found out you didn't understand once you tried to do it?
  - Of the things you now hand to AI, is there one you'd actually like to be able to do yourself?
notes:
  - "At the time of the October 2025 interview he was running his own education company, Eureka Labs, which may have something to do with how much he values learning by building. In May 2026 he [joined Anthropic](https://daringfireball.net/linked/2026/05/19/karpathy-anthropic), the company that makes Claude."
  - "His view of AI-written code changed within two months, but only in part. He was talking about AI as it was at the time."
  - "He believed the line about building and understanding came from the physicist Richard Feynman, but he wasn't certain."
  - "The October interview has an official transcript; the timestamps follow the YouTube video. For the April 2026 conversation we worked from YouTube's English captions."
  - "All four models that respond here are Claude models, made by Anthropic."
---

Andrej Karpathy co-founded OpenAI and once led self-driving work at Tesla. In October 2025 he went on Dwarkesh Patel's podcast and talked about nanochat, which he had just finished: about 8,000 lines of code that show, from start to finish, how to build a small ChatGPT.

## 8,000 lines, much of it from scratch

It took him a bit more than a month. He wrote a lot of it from scratch and used AI mainly to complete code he had already started typing ([30:43](https://youtu.be/lXUZvyajciY?t=1843)).

He did try handing over more. But his code wasn't written the way things are usually done on the internet, and the AI kept misunderstanding it ([32:20](https://youtu.be/lXUZvyajciY?t=1940)). It also kept adding things he didn't need ([33:08](https://youtu.be/lXUZvyajciY?t=1988)).

There was one part he felt safer letting AI help with. He was rewriting it to be more efficient, in Rust, a programming language he was fairly new to. But he already had a Python version that he fully understood, and tests to check the result against ([34:32](https://youtu.be/lXUZvyajciY?t=2072)).

## Look, but don't copy and paste

What's the best way for someone to learn from nanochat, Dwarkesh asked. If you have two monitors, Karpathy said, put the code on the right one and write the whole thing yourself from scratch. You're allowed to look at it. You're not allowed to copy and paste ([29:09](https://youtu.be/lXUZvyajciY?t=1749)).

When you build something from scratch, he explained, you're forced to face what you don't understand, including things you didn't know you didn't understand ([30:00](https://youtu.be/lXUZvyajciY?t=1800)).

> "If I can’t build it, I don’t understand it."

Explaining things to people does the same for him. It happens to him all the time: partway through, he realizes that he doesn't actually understand it. That's annoying to admit, he said, but then he can go back and fill the gap ([2:25:01](https://youtu.be/lXUZvyajciY?t=8701)).

## By that December

In April 2026, in a conversation at the venture capital firm Sequoia Capital, he looked back on the previous December. He was on a break, and he noticed that the code AI gave him came out fine. He asked for more, and that came out fine too. Eventually he couldn't remember the last time he had corrected it ([1:20](https://youtu.be/96jN2OCOfLs?t=80)).

He also said that when he actually looks at the code, it sometimes gives him a little bit of a heart attack. It's bloated, with a lot of copy and paste. It works, but it's gross ([22:42](https://youtu.be/96jN2OCOfLs?t=1362)).

## Hmm…
{: .pause}
