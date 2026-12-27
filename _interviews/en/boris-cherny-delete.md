---
title: Do you still need the instructions that once helped?
people: [Boris Cherny]
show: Y Combinator Startup School
date: 2026-07-27
added: 2026-12-27 12:51:00 +0800
video: qyPCVqFUyDo
from: boris-cherny-y-combinator
rss: false
about: With each new model, Boris Cherny's team tries deleting all the instructions it wrote for the AI, then bringing them back one line at a time to see which ones still matter.
points:
  Experience: When they released a new model, Opus 5, they deleted over 80 percent of the instructions built into their product
  Practice: Delete first, then use it, and restore a line only after the AI keeps stumbling on the same thing
  Caution: He is talking about his own company's product, and he says some instructions are still needed when people use it
for: you have a set of instructions that keeps growing, and you're no longer sure which lines still help.
open: "Instructions tend to grow by one line each time something goes wrong, and people rarely go back to take any out. After a while, even the person who wrote them can't say which lines still matter. Each time there's a new model, Boris Cherny's team tries taking the whole thing away to see what happens."
ask:
  - Which of the rules you follow can you no longer remember the reason for?
  - If you took one away to see what happens, what would you need to see before putting it back?
notes:
  - "Boris created Claude Code and works at Anthropic, so he is talking about his own company's products. This was recorded the day after the company launched a new model, Opus 5, and describes July 2026 only."
  - "The CLAUDE.md in the quotation appears in the captions as \"Claude MD.\""
  - "For the Y Combinator conversation, we used YouTube's automatic captions and checked them against a third-party transcript. Names the captions misheard have been corrected."
---

Boris Cherny is the creator of Claude Code and works at Anthropic. Claude Code is an AI tool for writing software: you say what you want in words, and it does the work. In July 2026 he spoke with host Diana Hu at Startup School, an event Y Combinator holds for founders. His company had released a new model, Opus 5, just the day before.

## Eighty percent gone

The host brought up something the team had done for the release. They had deleted over 80 percent of Claude Code's system prompt, the instructions a product gives the model in advance ([3:27](https://youtu.be/qyPCVqFUyDo?t=207)).

A lot of those instructions, Boris said, corrected for things the model should have known but didn't. Now it knows them, so they aren't needed ([4:20](https://youtu.be/qyPCVqFUyDo?t=260)). Every model is very different, and what worked for a model three months ago might not carry over to the next one at all ([3:43](https://youtu.be/qyPCVqFUyDo?t=223)).

They have also tried removing all of the instructions, and the result was interesting: the model was actually a little more intelligent without them ([5:00](https://youtu.be/qyPCVqFUyDo?t=300)). He didn't say they should all go, though. When people use Claude Code as a product, some are still needed so that it behaves the way a person would want ([5:11](https://youtu.be/qyPCVqFUyDo?t=311)).

## Back, one line at a time

Every time there's a new model, they try deleting the whole system prompt, then bringing it back line by line to see what each line does ([5:57](https://youtu.be/qyPCVqFUyDo?t=357)). They do the same with tools, and they delete code from the layer around the model all the time. What's left there is almost all about safety, permissions and analyzing code, along with the interface ([6:17](https://youtu.be/qyPCVqFUyDo?t=377)).

Should everyone in the room who is building AI products be brave enough to press delete, the host asked? "100%," he said, and then he spoke to people who use Claude Code as well ([6:55](https://youtu.be/qyPCVqFUyDo?t=415)):

> "every 6 months delete your CLAUDE.md. Delete your skills. Delete your hooks. See what the model does and it might surprise you."

All three are instructions and settings that people write for Claude Code themselves.

And after deleting? You use it. You don't want to guess which instructions the model needs, he said, because you might guess wrong ([7:39](https://youtu.be/qyPCVqFUyDo?t=459)). Only when it keeps stumbling on the same thing do you add that line back ([8:14](https://youtu.be/qyPCVqFUyDo?t=494)). You don't want to do it too early, either, because the model will read that line every single time you use it ([8:20](https://youtu.be/qyPCVqFUyDo?t=500)).

## Even the tests don't last

Then what does stay the same? The host suggested evals, the sets of tests used to measure how well a model does. Maybe you keep those and just go on adding to them ([9:40](https://youtu.be/qyPCVqFUyDo?t=580)).

He pulled back a little. He wouldn't even go that far, he said. Evals live longer, but not by much. One might last one, two or three generations of models before you have to throw it away and come up with another ([9:58](https://youtu.be/qyPCVqFUyDo?t=598)).

Some things have lasted longer than he expected. Five months later, on Lex Fridman's podcast, he said he had thought Claude Code itself would be retired about six months after launch ([1:10:20](https://youtu.be/Ghu6Od2nCuA?t=4220)). It turns out to have a pretty long lifespan, he said, because people will always need some way to interact with the model ([2:03:41](https://youtu.be/Ghu6Od2nCuA?t=7421)). In the same conversation, though, he also said that maybe in a few years they will just delete it ([1:09:21](https://youtu.be/Ghu6Od2nCuA?t=4161)).

## Hmm…
{: .pause}

These are the editor's thoughts. Boris didn't say them.

Waiting for repeated stumbles assumes that you can see the stumble, and that you can afford it. Some reminders are there for things that rarely happen and are serious when they do. Delete one of those, and it could be a long time before you notice any difference. As for the safety and permissions code that remains, he didn't say whether each part had been deleted and tested the same way.
