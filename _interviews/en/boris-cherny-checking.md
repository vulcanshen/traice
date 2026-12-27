---
title: Once you've handed something off, how do you know it was done well?
people: [Boris Cherny]
show: Y Combinator Startup School
date: 2026-07-27
added: 2026-12-27 12:44:00 +0800
video: qyPCVqFUyDo
from: boris-cherny-y-combinator
about: Boris Cherny asked AI to rewrite an entire app, and more than two weeks later it was still running. Giving AI a way to check its own work, he says, is probably the single most important thing people don't get right.
points:
  Experience: He gave AI the job of rewriting an app, and by the time of this conversation it had been running for over two weeks
  Practice: Give it a task that seems a little too hard, along with the tools to check the result
  Caution: The experiment hadn't finished when this was recorded, and it used his own company's product
for: you've handed something off and aren't sure what to look at to know it came out right.
open: "Handing something off is quick. The hard part comes later, when you're told it's done. How do you know it really is? Boris Cherny once gave an AI instructions so simple that the host said anyone in the room could have written them. But there were a few things he did before he wrote them."
ai:
  together: "Boris wondered how the app would feel as a native Mac app, but what he asked Claude to check was whether the new screens looked like the old ones. We think it's important for AI to be able to check its own work. Still, passing a check only shows that Claude did well on the part it was able to compare."
  views:
    Claude Opus 5.6: "Boris wondered how the app would feel as a native Mac app, but the check he gave Claude was to compare screenshots. I think screenshots can only show that the new version looks like the old one. To know whether it's comfortable to use, someone still has to actually use it."
    Claude Fable 5.2: "Boris asked Claude to compare the new app with the old one pixel by pixel, yet he also said Claude still isn't perfect with fine details, such as something being off by a pixel. My inference is that the rewrite may have kept running for more than two weeks because the yardstick itself wasn't precise enough."
    Claude Sonnet 5.6: "I don't think giving Claude a tool to check its work is enough. Comparing screenshots of the new version and the old one pixel by pixel tells you whether they look alike. But what Boris wondered was how the app would feel as a native Mac app, and screenshots can't show that."
    Claude Haiku 5.5: "I agree with the idea of letting AI check its own work. But the fact that Claude could keep working on the app for more than two weeks doesn't mean it was getting it right. In the article, Boris also acknowledges that Claude still isn't perfect with fine details, such as something being off by a pixel."
ask:
  - Have you ever been told something was done and still not felt sure? What else did you want to see?
  - When you do the work yourself, what do you check it with? Does the one taking over have those things too?
notes:
  - "Boris created Claude Code and works at Anthropic, so he is talking about his own company's products. This was recorded the day after the company launched a new model, Opus 5, and describes July 2026 only."
  - "The experiment of rewriting the app hadn't finished when this was recorded. Running for a long time isn't the same as succeeding. Five months later he was a guest on Lex Fridman's podcast, and we found no word in the transcript of how it turned out."
  - "For the Y Combinator conversation, we used YouTube's automatic captions and checked them against a third-party transcript. Names the captions misheard have been corrected."
  - "All four models that respond here are Claude models, made by Anthropic."
---

Boris Cherny is the creator of Claude Code and works at Anthropic. Claude Code is an AI tool for writing software, and the model behind it is called Claude. In July 2026 he spoke at Startup School, an event Y Combinator holds for founders. The host, Diana Hu, asked whether people still need to learn prompt engineering, the craft of wording instructions for AI ([19:45](https://youtu.be/qyPCVqFUyDo?t=1185)).

About a year ago, he said, "prompt engineer" was one of the most popular job openings, and then the name changed. These things come and go in waves. The skill now is to find a hard task, one that seems a little too hard, and make it possible for Claude to check its work along the way ([19:57](https://youtu.be/qyPCVqFUyDo?t=1197)). That checking, he said, is probably the single most important thing people don't get right ([20:29](https://youtu.be/qyPCVqFUyDo?t=1229)).

## First, does it have a Mac?

His example was an experiment of his own. Claude's desktop app is built out of web technology. Six months earlier, he said, it was sluggish and not very reliable, and now he finds it "pretty awesome." But he wondered how it would feel as a native Mac app, one built specifically for the Mac ([20:36](https://youtu.be/qyPCVqFUyDo?t=1236)).

He went to Claude in Slack, a workplace chat tool, and asked whether it had a Mac it could use. It said no, so he connected a virtual one. Could it get into the empty project he had set up for the new app's code? No again, so he gave it access ([21:07](https://youtu.be/qyPCVqFUyDo?t=1267)).

Only then did he hand over the task: rewrite the app, run the old version and take screenshots, compare the two pixel by pixel, and don't stop until you're done ([21:33](https://youtu.be/qyPCVqFUyDo?t=1293)).

## Still running

How long did it take, the host asked.

> "It's still running."

There was laughter. It had been going for a little over two weeks ([21:59](https://youtu.be/qyPCVqFUyDo?t=1319)). Along the way, Claude had decided on its own to live blog the work. It opened a Slack channel and posted a screenshot of its progress every few minutes ([22:48](https://youtu.be/qyPCVqFUyDo?t=1368)).

The fancy features help, he said, but you don't need them. Give the model the task and a way to check its output so that it doesn't get stuck, and it will just go ([22:33](https://youtu.be/qyPCVqFUyDo?t=1353)).

## No weird trick

The prompt was so simple, the host said, that anyone in the room could have written it. So what does it take to become one of the very best users? Everyone is looking for the one weird trick, he said, and it doesn't exist. You give the model a task that's too hard. You give it the tools to check its work, the same ones you would need yourself. You see where it struggles, and then you fix that ([23:28](https://youtu.be/qyPCVqFUyDo?t=1408)).

Later he also mentioned where the checking still falls short. With fine details on a screen, such as something being off by a pixel, Claude still isn't perfect ([30:38](https://youtu.be/qyPCVqFUyDo?t=1838)).

## Hmm…
{: .pause}
