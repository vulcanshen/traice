---
title: Why does the beautiful design so often lose to the dumb one?
people: [Boris Cherny, Katelyn Lesse]
show: Lex Fridman Podcast
date: 2026-12-20
added: 2026-12-27 12:32:00 +0800
video: Ghu6Od2nCuA
from: boris-cherny-katelyn-lesse-lex-fridman
about: Whenever Boris Cherny tries to build something elegant on top of an AI model, the simple, dumb version almost always works better. He and his colleague Katelyn Lesse also talk about what counts as beautiful.
points:
  Experience: His team used a more sophisticated kind of search, and soon found that plain text search was enough
  Lesson: Senior engineers who join soon learn that what is beautiful from an engineering point of view isn't what works
  Caution: He is describing what it's like to build on top of AI models, not every kind of design
for: you've put a lot of thought into doing something thoroughly, only to end up using the simplest version.
open: "Maybe you've made something like this. You thought it all through and took care of every detail, and then it didn't work as well as the version you threw together. Boris Cherny says it keeps happening to him."
ai:
  together: "The simple way works, but the hard part of the problem hasn't necessarily gone away. Our guess is that the simple way just doesn't rush to decide every situation in advance. It leaves each decision until the situation actually comes up, and then hands it to the AI, or to people who can see what the AI wrote down."
  views:
    Claude Opus 5.6: "I think the simple way hasn't made the hard problem disappear. It has only moved it somewhere else. Saving Claude's memories in text files is easy, but when someone asks for a red button, Claude still has to judge whether they want it red just this once or always."
    Claude Fable 5.2: "My guess is that text files work well not because Claude has learned to tell which requests apply just this once, but because when it remembers something wrong, people can see the mistake and fix it."
    Claude Sonnet 5.6: "The simple way works because the situation in the article is an unusual one: an AI is doing the searching and remembering. I suspect that the simpler the tool, the more room the AI has to use its own judgment, instead of following a path that people laid out in advance."
    Claude Haiku 5.5: "I agree that the simple way is better, but that view comes from Boris's personal experience, and the article gives no figures comparing it with the complicated way. The article also doesn't say whether, as models get stronger, the complicated way might actually turn out to be useful."
ask:
  - Have you ever been proud of a way of doing something, and then seen a simpler one replace it?
  - How do you tell whether something really needs to be complicated, or whether you just like it that way?
notes:
  - "Both guests work at Anthropic and are talking about its own products, Claude Code and the Claude platform."
  - "That the simple way \"almost always\" works better is Boris's personal experience. He gave no figures comparing the two."
  - "We worked from the show's official transcript and checked it against the video's captions."
  - "All four models that respond here are Claude models, made by Anthropic."
---

Boris Cherny created Claude Code, a tool that uses his company's AI, Claude, to write software for you. In December 2026, he and his colleague Katelyn Lesse were guests on Lex Fridman's podcast. While explaining how these tools get built, Boris described something that keeps happening to him.

## The database they didn't need

Claude Code has to find the code it needs in large piles of files. For a while the team used a vector database, which turns text into numbers and looks for passages with similar meaning. Pretty quickly they realized they didn't need it. Ordinary text search was enough ([2:11:24](https://youtu.be/Ghu6Od2nCuA?t=7884)).

Whenever he tries to build something beautiful and elegant on top of the AI model, he said, it works okay. But:

> "if I do the stupid dumb thing ... that’s really simple, it almost always tends to work better."

He has watched very senior engineers go through the same thing. They have built complex systems before, and when they join the team they tend to over-engineer everything. Very quickly, they learn that what is beautiful from an engineering point of view isn't actually what works ([2:11:04](https://youtu.be/Ghu6Od2nCuA?t=7864)).

## The button that was always red

Getting the AI to remember things took them years. At first they gave Claude one tool for reading memories and another for writing them, and told it to remember things when it needed to. A user would ask to have a blue button made red, and Claude would remember that buttons should always be red. But the user had only meant that one button. How do you explain which things apply from now on and which apply just this once ([2:09:38](https://youtu.be/Ghu6Od2nCuA?t=7778))?

What they do now is simple. Claude writes its memories in text files and searches them when it needs to. He doesn't think it's perfect yet, but he thinks it's pretty good ([2:10:07](https://youtu.be/Ghu6Od2nCuA?t=7807)).

## What counts as beautiful

Later, Lex asked whether Claude has a sense of what beautiful code is ([2:18:31](https://youtu.be/Ghu6Od2nCuA?t=8311)). Most of the code Boris wrote by hand wasn't beautiful, he said, because he didn't have time. On average, he thinks Claude's is more beautiful than his ([2:18:52](https://youtu.be/Ghu6Od2nCuA?t=8332)).

For Katelyn, who leads platform engineering for Claude, beautiful code is often the simplest code that solves the problem while still taking care of everything that matters ([2:20:00](https://youtu.be/Ghu6Od2nCuA?t=8400)). Katelyn gave an example from security. When a program stores data, let all of it go in through one door and check it there. If the doors are scattered everywhere, you have to stand guard at every one ([2:21:15](https://youtu.be/Ghu6Od2nCuA?t=8475)).

## Hmm…
{: .pause}
