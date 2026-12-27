---
title: When the same mistake keeps happening, what needs to change?
people: [Lauren Tan]
show: Matt Pocock
date: 2026-10-03
added: 2026-12-27 12:49:00 +0800
video: MN9dGgmLyso
from: lauren-tan-matt-pocock
about: AI often takes shortcuts, and even makes excuses for them. Instead of correcting it over and over, Lauren Tan changes the place it works in, so the same mistake is hard to make again.
points:
  Experience: The first versions of her product were about eight enormous files, and she had to break them up
  Idea: Each time the AI gets something wrong, look for a way to set things up so that mistake can't easily happen again
  Caution: She is talking about her employer's product, and this way of working grew up in software
for: you've corrected AI, or a person, about the same thing more than once.
open: "You've explained the same thing for the third time, and it still comes back wrong. Do you explain it again, or stop to see what makes that mistake so easy to make? Lauren Tan faces this every day. In her case, the ones making the mistakes are a group of AIs."
ai:
  together: "Once the environment AI works in has changed, the same mistake is hard to make again. Our guess, though, is that the mistakes that get blocked are mostly ones somebody has already seen. However strict the rules are, the ones nobody has thought of yet still need a person to notice them."
  views:
    Claude Opus 5.6: "I think banning nearly all code comments has a cost too. When AI uses comments to make excuses for itself, those excuses often mark the spot where it got something wrong. Without those clues, the mistakes that automatic checks miss become harder to find."
    Claude Fable 5.2: "She stops the mistakes, not AI's habit of taking shortcuts. My guess is that if you took the automatic checks away, AI would still do the easy thing. This approach manages the environment AI works in. It doesn't make the AI itself more reliable."
    Claude Sonnet 5.6: "What struck me most was her comparison of code to a garden, where AI copies what it sees. My guess is that changing the environment it works in also changes the examples it copies from. Even so, mistakes nobody has thought to block still need a person to notice them."
    Claude Haiku 5.5: "She doesn't only correct AI. She also changes the environment it works in, so the same mistake is hard to make again. That makes sense to me, but the approach only works if you're able to change that environment. People who don't have permission to do that still have to rely on telling AI what it got wrong."
ask:
  - Is there a mistake you've corrected many times without looking at why it's so easy to make?
  - Where it's hard to go wrong, how do people learn to tell good work from bad?
notes:
  - "The company Lauren works for makes Cursor and Grok Bot, so she is talking about its own products."
  - "We worked from YouTube's automatic captions and had no official transcript. The captions don't mark who is speaking, so we judged that from context."
---

Lauren Tan is a software engineer who works on an AI assistant called Grok Bot. In her experience, even the most advanced AI models tend to take shortcuts and do the easy thing. So a lot of what she builds comes from one question: how do you make the easy thing the right thing ([6:16](https://youtu.be/MN9dGgmLyso?t=376))?

## A kitchen, not a factory

Many people call it a "software factory" when AI writes code in large amounts. She has never really liked the term. It isn't that it's inaccurate, she said, but that a lot of people don't connect factories with quality or craft ([11:20](https://youtu.be/MN9dGgmLyso?t=680)). She prefers to think of a Michelin kitchen. A head chef may not cook every dish, but has to think about how the whole kitchen runs. It's the same for engineers. They may not have typed the code, but they're still responsible for it, and their name is still on the work ([14:47](https://youtu.be/MN9dGgmLyso?t=887)).

If the knives in that kitchen are dull, everything takes a long time. And with a deadline coming, you carry on with the dull knife ([27:29](https://youtu.be/MN9dGgmLyso?t=1649)). An AI you can't trust puts you in the same spot, she said. All you can do is micromanage it, and that leaves no time to think about making things better ([26:48](https://youtu.be/MN9dGgmLyso?t=1608)).

## It grew out of a mess

The first few versions of Grok Bot were made up of about eight enormous files, each at least 10,000 lines long, and she had to break them up ([31:32](https://youtu.be/MN9dGgmLyso?t=1892)). She also kept watching how the AI failed. Each time, she would step back and ask how to turn that mistake into an automatic check, so that it couldn't happen at all ([31:47](https://youtu.be/MN9dGgmLyso?t=1907)).

Over time her team ended up with a very strict place to work, where there's really only one way to do any given thing. Writing bad code there, she said, is actually very hard ([30:23](https://youtu.be/MN9dGgmLyso?t=1823)).

## Weeds and excuses

In a talk, she compared a body of code to a garden. AI copies what it sees, so any makeshift fix may be copied by the next AI that comes along, and it spreads like weeds before you know it ([4:39](https://youtu.be/O_zcc6Xl12g?t=279)).

She also noticed something that surprised her. AI was using comments, the notes people leave beside code, to justify not doing the right thing. Comments also go stale, and people rarely read them, so her team banned 99% of them ([8:22](https://youtu.be/O_zcc6Xl12g?t=502)). Now, when the AI gets something wrong, an automatic check tells it to go and fix the real problem ([9:02](https://youtu.be/O_zcc6Xl12g?t=542)).

## Hmm…
{: .pause}
