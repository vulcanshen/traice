---
title: Why do experienced engineers so often get AI wrong?
people: [Boris Cherny]
show: Y Combinator Startup School
date: 2026-07-27
added: 2026-12-26 03:00:00
length: 36 min
video: qyPCVqFUyDo
about: Building software used to mean thinking through every detail first. With AI, that habit can get in the way.
points:
  Experience: With each new model, his team deletes its instructions and adds them back line by line to see which ones matter
  Idea: Study AI like a living thing instead of designing it like a machine
  Practice: Describe the goal and the limits, then give it a way to check its own work
  Caution: Recorded the day after a model launch; he also says AI still struggles with some kinds of code
for: you write AI long, careful instructions and the results still disappoint.
open: "Have you ever spelled out every step for an AI and still gotten the wrong thing back? Maybe the trouble isn't that you said too little. Boris has a slightly counterintuitive answer, so let's take it slowly."
ask: "Which of your habits solves a problem that no longer exists?"
---

Boris Cherny is the creator of Claude Code.

## What he went through

### Deleting his own work, again and again

With each new model, the team deletes the instructions it gives the model up front, then restores them line by line to measure what each one does ([5:36](https://youtu.be/qyPCVqFUyDo?t=336)). Many only existed to correct an older model's habits.

### Old experience stopped helping

He has worked on redesigns of large systems, some of which took years, where the design was settled up front. Models don't work like that. Each generation has a slightly different personality, and you have to spend time getting to know it ([8:47](https://youtu.be/qyPCVqFUyDo?t=527)).

## What he concluded

### Don't dictate the steps

The mistake he sees most in people who have coded for years is making the AI work exactly as they would. He suggests describing the task, the limits and what counts as done, then stepping back ([14:48](https://youtu.be/qyPCVqFUyDo?t=888), [23:53](https://youtu.be/qyPCVqFUyDo?t=1433)).

### Wait for it to stumble

Don't guess which reminders it needs. Use it, and add an instruction back only after it trips over the same thing repeatedly ([7:53](https://youtu.be/qyPCVqFUyDo?t=473)).

> "every 6 months delete your Claude MD. Delete your skills. Delete your hooks. See what the model does and it might surprise you."

These are the instructions and settings people write for Claude Code.

### Let it check itself

He thinks the thing people most often get wrong is verification. An AI that can check its own work doesn't get stuck ([20:11](https://youtu.be/qyPCVqFUyDo?t=1211)).

### There is no magic trick

Everyone is looking for the one weird trick, and he says it doesn't exist. Give the AI something a little too hard, watch where it struggles, and fix that ([23:24](https://youtu.be/qyPCVqFUyDo?t=1404)).

## Let's think about that

- This was recorded a day after his company launched a model, in front of an excited crowd of founders.
- He says coding is "solved," then limits that to the kind of coding he does. Deep systems code and distributed systems are still hard for AI ([30:43](https://youtu.be/qyPCVqFUyDo?t=1843)).
- Starting over makes sense for instructions that teach AI how to do a job. Think twice before deleting personal preferences or safety rules, which it has no way to guess.
