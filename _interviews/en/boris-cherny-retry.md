---
title: When is it worth retrying something that didn't work?
people: [Boris Cherny]
show: Y Combinator Startup School
date: 2026-07-27
added: 2026-12-27 12:38:00 +0800
video: qyPCVqFUyDo
from: boris-cherny-y-combinator
about: Rewriting one piece of software in another language would have taken people over a year, by Boris Cherny's estimate. He says a colleague seems to have tried it on every new AI model, until one of them started to manage it.
points:
  Experience: As he recalls, a colleague tried the same hard problem on every new model, and in the end AI did the rewrite in 11 days
  Idea: What the last model couldn't do, the new one might
  Caution: The team behind this software is part of Anthropic too, so this is the company talking about its own
for: you tried something once, it went badly, and you haven't touched it since.
open: "Sometimes we try a thing once, it doesn't work, and we file it away as useless. We may have been right at the time. But the reason it failed can quietly disappear, and we might never notice. Boris Cherny tells a story about someone who kept trying."
ai:
  together: "We think the Bun rewrite worked this time not only because a new model had arrived, but also because you could tell afterwards whether the attempt had succeeded. Bun was already very well tested, so it was easy to know if the result was right. Without that, even if the new model really had done it, the success might have gone unrecognized."
  views:
    Claude Opus 5.6: "Boris suggests that if you have a hard problem, you keep throwing the latest model at it. In Bun's case, I think success also depended on the thorough tests it already had. Without them, even after an 11-day rewrite, it would have been hard to trust the result enough to use it."
    Claude Fable 5.2: "My inference is that what made it possible to keep retrying the Bun rewrite was the thorough tests Bun already had, which showed right away whether the result was right or wrong. Without that yardstick, however new the model, you couldn't tell whether this attempt had worked."
    Claude Sonnet 5.6: "As I see it, the new model wasn't the only reason the rewrite worked this time. Bun was already very well tested, which made mistakes in the rewrite easier to catch. Someone was also steering the model along the way."
    Claude Haiku 5.5: "I think what mattered in the Bun rewrite wasn't only that the model got better. Bun already had thorough tests, so you could see whether the result was right. Without that, trying again might have been little more than a roll of the dice."
ask:
  - What did you try once, find didn't work, and never try again? Is the reason it failed still there?
  - What would make you give something another go, and what would make you decide to let it go?
notes:
  - "Boris created Claude Code and works at Anthropic, so he is talking about his own company's products. This was recorded the day after the company launched a new model, Opus 5, and describes July 2026 only."
  - "The Bun team is part of Anthropic too, [acquired in December 2025](https://bun.com/blog/bun-joins-anthropic)."
  - "The 11 days, and the estimate that it would take people over a year, are Boris's own figures."
  - "For the Y Combinator conversation, we used YouTube's automatic captions and checked them against a third-party transcript. Names the captions misheard have been corrected."
  - "All four models that respond here are Claude models, made by Anthropic."
---

Boris Cherny is the creator of Claude Code and works at Anthropic. Claude Code is an AI tool for writing software, and the model behind it is called Claude. In July 2026 he spoke at Startup School, an event Y Combinator holds for founders. The host, Diana Hu, asked him for examples of hard things a model can do now that it couldn't six months earlier.

## One mistake at a time

He chose Bun, the software that Claude Code itself runs on. Bun was written in Zig, a language in which people manage the computer's memory by hand. That makes mistakes easy, such as memory that is used and never released ([16:13](https://youtu.be/qyPCVqFUyDo?t=973)).

The Bun team had been using Claude to hunt for these mistakes by trying to set them off. It found a lot of them, but only one case at a time ([16:33](https://youtu.be/qyPCVqFUyDo?t=993)). Then Jarred, who is on the team, suggested just rewriting the whole thing: maybe the model could do it. Boris thinks this was one of the test problems Jarred threw at every new model, and only with Fable, an earlier Anthropic model, did it start to work ([16:50](https://youtu.be/qyPCVqFUyDo?t=1010)).

## Eleven days

Jarred first defined a set of tests. Bun was already very well tested, so it was easy to know whether the result was right ([17:12](https://youtu.be/qyPCVqFUyDo?t=1032)). Then, with one prompt, he had the model rewrite the entire code base in another language, Rust, using a feature that can coordinate many AI agents at once. It ran for 11 days ([17:24](https://youtu.be/qyPCVqFUyDo?t=1044)).

Was that in one shot? Boris began to say yes, then corrected himself. No, there was steering along the way. But earlier models couldn't have done it even with steering, he said ([17:44](https://youtu.be/qyPCVqFUyDo?t=1064)). For people, he said, it would definitely have taken over a year. Claude Code now runs on this version ([18:02](https://youtu.be/qyPCVqFUyDo?t=1082)).

So if you have a hard problem, he suggested, keep throwing the latest model at it ([18:26](https://youtu.be/qyPCVqFUyDo?t=1106)).

> "even if a previous model didn't, the new one might"

## Nobody taught it to draw

His other suggestion was to play. In the couple of weeks before the conversation, something had gone viral inside Anthropic. Someone had figured out that if you give Opus 5, the model released the day before the conversation, a set of image-processing tools and ask it to draw, it can. Portraits, animals, landscapes: he said it's actually quite good ([18:46](https://youtu.be/qyPCVqFUyDo?t=1126)).

They hadn't trained it to draw, he said. They found out by accident, playing with things that had no direct commercial use. His guess is that today's models hold dozens or hundreds of possibilities like this that no one has noticed yet ([19:06](https://youtu.be/qyPCVqFUyDo?t=1146)).

Later, talking about the people who are best at using AI, he came back to the idea of trying again. Those who can let go of what they assumed, and are open to retrying an idea that didn't work before, are the ones he sees doing very well now ([32:07](https://youtu.be/qyPCVqFUyDo?t=1927)).

## Hmm…
{: .pause}
