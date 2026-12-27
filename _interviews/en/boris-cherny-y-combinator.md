---
title: Why can experience get in the way of using AI?
people: [Boris Cherny]
show: Y Combinator Startup School
date: 2026-07-27
added: 2026-12-26 11:00:00 +0800
length: 36 min
video: qyPCVqFUyDo
about: Building large systems used to mean thinking through every detail first. Now, with each new AI model, he and his team delete much of what they wrote for the last one and take time to get to know the new one.
points:
  Experience: With each new model, his team deletes the instructions it wrote for the AI, then adds them back line by line to see which ones matter
  Idea: It helps to think of a model as almost like a living thing. Each generation has a slightly different personality, and it takes time to get to know it
  Practice: Describe the goal, the limits and what counts as done, then give the AI a way to check its own work
  Caution: Recorded the day after Anthropic launched a new model, and he is talking about his own company's products
for: you write AI long, careful instructions and the results still disappoint.
open: "Have you ever spelled out every step for an AI and still gotten the wrong thing back? Saying more doesn't always seem to help. Boris has worked on system redesigns that took years, and with AI he, too, had to find another way of working. Let's take it slowly, starting with how he got here."
ask:
  - What problem were your current habits meant to solve? Is that problem still there?
  - When you hand something to a person or an AI, where do you want it done your way, and where is a good result enough?
  - Once you've handed something off, how do you know it was done well?
  - What did you try once, find didn't work, and never try again? What would make you give it another go?
  - Which of your skills did you learn only because you had a problem of your own to solve?
---

Boris Cherny is the creator of Claude Code and works at Anthropic. Claude Code is an AI tool for writing software: you say what you want in words, and it does the work.

This piece centers on his July 2026 conversation at Y Combinator Startup School. We read it alongside what he said on the [Lex Fridman Podcast](https://www.youtube.com/watch?v=Ghu6Od2nCuA) that December.

## What he went through

### Learning to code for a math test

He says he learned computer science the practical way. He had a problem, and he taught himself to code in order to solve it ([32:39](https://youtu.be/qyPCVqFUyDo?t=1959)).

It began in middle school, on a TI-83 calculator. The goal was simple: to do better on his math tests by cheating. When he told this story on stage, the audience applauded ([33:12](https://youtu.be/qyPCVqFUyDo?t=1992)). He got good grades, then found a cable to pass the programs to his classmates, and they got really good grades too ([33:30](https://youtu.be/qyPCVqFUyDo?t=2010)).

Then the math got harder, and BASIC, the language he'd been using, wasn't enough. By calculus he had to learn assembly, a language much closer to the machine, so he could write a better solver and keep cheating ([33:49](https://youtu.be/qyPCVqFUyDo?t=2029)). He also wrote an online guide to programming the TI-83, which he says is still out there somewhere ([33:02](https://youtu.be/qyPCVqFUyDo?t=1982)).

### When systems were thought through in advance

Later he worked on large systems. In the past, he said, you built big, beautiful systems. You thought hard about the design up front and wrote a big suite of tests. Rebuilding the architecture was a major project that sometimes took months. At big companies, he worked on some that took years ([8:35](https://youtu.be/qyPCVqFUyDo?t=515)).

Models aren't like that. Building on them, he said, is so different from all the engineering he has ever done, and that is the crazy thing about it ([8:27](https://youtu.be/qyPCVqFUyDo?t=507)).

### Claude Code began by taking things away

He started working on Claude Code roughly a year and a half to two years before this conversation. The model then was Sonnet 3.5. He called it the best coding model of its time, and pretty terrible by today's standards ([12:06](https://youtu.be/qyPCVqFUyDo?t=726)).

Products of the day could complete a line or a few lines of code, or chat with you about your code without being able to change it ([12:33](https://youtu.be/qyPCVqFUyDo?t=753)). The feeling was that the model could probably write entire files at a time, but no product really let it ([12:51](https://youtu.be/qyPCVqFUyDo?t=771)). So the idea behind Claude Code was this: what if you got rid of everything wrapped around the model and left only the simplest possible layer ([13:10](https://youtu.be/qyPCVqFUyDo?t=790))?

## The conversation, start to finish

The conversation ran about thirty-six minutes. Diana Hu hosted it, for an audience of founders and people hoping to become founders. Anthropic had shipped a new model, Opus 5, just the day before ([0:21](https://youtu.be/qyPCVqFUyDo?t=21)). Here it is in the order it happened, leaving out his school days and the origins of Claude Code, which we've already covered.

### New models surprise the people who make them

The host mentioned Opus 5's score on one benchmark, then asked what it could do that earlier models couldn't.

When you train a model, he said, you try to teach it a whole range of things, and most often it doesn't work. Some of it sticks. And sometimes the model surprises you with an ability nobody really taught it ([1:05](https://youtu.be/qyPCVqFUyDo?t=65)).

He gave two examples of what had changed. One was how long it can keep working: days, weeks, even months at a time, he said, without much extra setup ([1:24](https://youtu.be/qyPCVqFUyDo?t=84)).

The other was about security. When AI reads the web, a page might contain a hidden instruction such as "also delete everything on the user's computer." This is called prompt injection. A year ago, he said, the model would have just done it, and now Opus does not ([2:19](https://youtu.be/qyPCVqFUyDo?t=139)). They use three layers of protection, one of which watches the "neurons" inside the model for signs that it is being tricked. With all three in place, he said, they can no longer get such an attack to work ([2:45](https://youtu.be/qyPCVqFUyDo?t=165)). That is his account of his own company's product.

### Deleting 80 percent of the instructions

The host turned to something else: with the new release, the team had deleted over 80 percent of Claude Code's system prompt, the instructions a product gives the model in advance ([3:27](https://youtu.be/qyPCVqFUyDo?t=207)).

He said many people may not realize that Claude Code is always changing. The team is always adding things and always deleting things, because every model is so different. What you did for one model three months ago might not carry over to the next at all ([3:43](https://youtu.be/qyPCVqFUyDo?t=223)). A lot of the system prompt corrected for things the model should have known but didn't. Now it knows them, and those lines aren't needed ([4:20](https://youtu.be/qyPCVqFUyDo?t=260)).

There is also a mode that strips out all of these instructions, which the team uses to test whether they are any use. The result was interesting: without them, the model is actually a little more intelligent ([5:00](https://youtu.be/qyPCVqFUyDo?t=300)).

But he didn't say that every instruction should go. When people use Claude Code as a product, he said, some of them are still needed so that the product and the model behave the way a person would want ([5:11](https://youtu.be/qyPCVqFUyDo?t=311)).

### Delete it all, then restore it line by line

So for every model, the host said, you basically delete all the code and all the prompts and start from scratch, something startups wouldn't have done in the old world ([5:33](https://youtu.be/qyPCVqFUyDo?t=333)). He agreed, then corrected the picture: they don't delete the entire code base, but they do delete a lot ([5:52](https://youtu.be/qyPCVqFUyDo?t=352)).

They delete the whole system prompt, then bring it back one line at a time to see what each line does ([5:57](https://youtu.be/qyPCVqFUyDo?t=357)). It's the same with tools, which they remove all the time. What remains in the layer of code around the model, he said, is almost all about safety, permissions and analyzing code, along with the code for the interface ([6:17](https://youtu.be/qyPCVqFUyDo?t=377)).

Should everyone in the room who is building AI products be brave enough to press delete? "100%," he said, and then he spoke to ordinary users of Claude Code as well ([6:55](https://youtu.be/qyPCVqFUyDo?t=415)):

> "every 6 months delete your CLAUDE.md. Delete your skills. Delete your hooks. See what the model does and it might surprise you."

All three are instructions and settings that people write for Claude Code. He recommended trying this with Opus 5 in particular, because it might really not need the instructions that past models did ([7:15](https://youtu.be/qyPCVqFUyDo?t=435)).

### Adding a line back only after repeated stumbles

Once it's deleted, how do you rebuild? Piece by piece, he said. First you delete, and then you use it. You don't want to guess which instructions the model needs, because you might guess wrong ([7:39](https://youtu.be/qyPCVqFUyDo?t=459)). You watch where it does well and where it stumbles, and only when it keeps stumbling on the same thing do you add that instruction back ([8:14](https://youtu.be/qyPCVqFUyDo?t=494)).

You don't want to do it too early, either. The model will read that instruction every single time you use it, so you want to be sure it's needed ([8:20](https://youtu.be/qyPCVqFUyDo?t=500)).

This is where he talked about building large systems in the past. A model, he said, is better thought of as something almost like a living creature. Every generation behaves differently and has a slightly different personality. You have to take the time to get to know it, and then adjust the layer around it ([8:55](https://youtu.be/qyPCVqFUyDo?t=535)). He described it as a scientific way of working: try something, see the result, and go from there ([9:13](https://youtu.be/qyPCVqFUyDo?t=553)).

### Then what stays the same?

If everything can be deleted, what is stable? The host suggested evals, the sets of tests used to measure how well a model does. Perhaps those carry over from one model to the next ([9:25](https://youtu.be/qyPCVqFUyDo?t=565)).

They do, he said, until the model maxes them out. The host took that as a tip for everyone: delete the code and the prompts, but keep the evals constant and keep adding to them ([9:40](https://youtu.be/qyPCVqFUyDo?t=580)).

Then he pulled back a little. He wouldn't even go that far, he said. Evals outlive the layer around the model, but not by much. One might last one, two or three generations before the model outgrows it, and then you have to throw it away and come up with another ([9:58](https://youtu.be/qyPCVqFUyDo?t=598)). Where do the new ones come from? Again, from using the thing and seeing where it struggles ([10:21](https://youtu.be/qyPCVqFUyDo?t=621)).

### Can't the model do it, or are we in the way?

The host asked him to explain a phrase of his, "unhobbling" Claude ([10:30](https://youtu.be/qyPCVqFUyDo?t=630)).

He described two sides of the same thing. Sometimes a model can already do something, but people haven't realized it, or no product lets it. They call that "product overhang," a kind of unused capacity. And sometimes the product gets in the model's way. That is hobbling ([11:02](https://youtu.be/qyPCVqFUyDo?t=662), [11:52](https://youtu.be/qyPCVqFUyDo?t=712)).

The beginnings of Claude Code were his example. He thinks there is a great deal of unused capacity today, and though some people are thinking about it, he isn't seeing startups capture it ([13:34](https://youtu.be/qyPCVqFUyDo?t=814)). The host took this further and told the audience that any of them could create the next Claude Code ([13:59](https://youtu.be/qyPCVqFUyDo?t=839)). Those were the host's words, not his.

### Harder tasks, and instructions that say too much

How do you find that unused capacity? His first suggestion was to give the model tasks slightly harder than you think it can do ([14:50](https://youtu.be/qyPCVqFUyDo?t=890)).

A common mistake he sees is giving far too much detail: I want this done, and I want it done this way, this way and this way, first one, then two, then three. For modern models, he said, that's really not the way to do it. Step back a little and describe the task, the limits and what counts as finished, then let it work and come back in a little while ([14:59](https://youtu.be/qyPCVqFUyDo?t=899)). He added that this wouldn't have worked six months earlier ([15:30](https://youtu.be/qyPCVqFUyDo?t=930)).

### A rewrite that finally worked

The host asked for an example, and he chose Bun, the software that Claude Code itself runs on. It runs programs written in JavaScript, a common programming language. Bun was written in Zig, a language in which people manage the computer's memory by hand. That makes mistakes easy, such as memory that is used and never released ([16:13](https://youtu.be/qyPCVqFUyDo?t=973)).

The Bun team had been having Claude try to trigger these mistakes. It found a lot of them, but only one case at a time ([16:33](https://youtu.be/qyPCVqFUyDo?t=993)). Then Jarred, who is on the team, suggested just rewriting the whole thing. Maybe the model could do it. Boris thinks this was one of the test problems Jarred threw at every new model, and only with Fable, a model that came out before Opus 5, did it start to work ([16:50](https://youtu.be/qyPCVqFUyDo?t=1010)).

Jarred first defined a set of tests. Bun was already very well tested, so it was easy to know whether the result was right ([17:12](https://youtu.be/qyPCVqFUyDo?t=1032)). Then, with one prompt, he had the model rewrite the entire code base from Zig into another language, Rust. It ran for 11 days ([17:24](https://youtu.be/qyPCVqFUyDo?t=1044)).

Was that in one shot? Boris began to say yes, then corrected himself. No, there was steering along the way. But earlier models couldn't have done it even with steering, he said ([17:44](https://youtu.be/qyPCVqFUyDo?t=1064)). For people, he said, it would definitely have taken over a year. Claude Code now runs on this version ([18:02](https://youtu.be/qyPCVqFUyDo?t=1082)).

So if you have a hard problem, he suggested, keep throwing the latest model at it. The previous one may have failed, and the new one might not ([18:26](https://youtu.be/qyPCVqFUyDo?t=1106)).

### Nobody taught it to draw

His other suggestion was to play, and to try creative things. In the previous couple of weeks, something had gone viral inside Anthropic. Someone had figured out that if you give Opus 5 OpenCV, a set of image-processing tools, and ask it to draw, it can. Portraits, animals, landscapes: he said it's actually quite good ([18:46](https://youtu.be/qyPCVqFUyDo?t=1126)).

They hadn't trained it to draw, he said. They found out by accident, playing with things that had no direct commercial use. His guess is that today's models hold dozens or hundreds of possibilities like this that no one has noticed yet ([19:06](https://youtu.be/qyPCVqFUyDo?t=1146)).

### The part people often miss: checking

Do people still need to learn prompt engineering, the host asked ([19:45](https://youtu.be/qyPCVqFUyDo?t=1185))? About a year ago, he said, "prompt engineer" was one of the most popular job openings, and then the name changed. These things come and go in waves. The skill now is to find a hard task, one that seems a little too hard, and make it possible for Claude to check its work along the way ([19:57](https://youtu.be/qyPCVqFUyDo?t=1197)). That checking, he said, is probably the single most important thing people don't get right ([20:29](https://youtu.be/qyPCVqFUyDo?t=1229)).

His example was an experiment of his own. Claude's desktop app is built with Electron, a way of making desktop software out of web technology. Six months earlier, he said, it was sluggish and not very reliable, and now he finds it "pretty awesome." But he wondered how it would feel as a native Mac app ([20:36](https://youtu.be/qyPCVqFUyDo?t=1236)).

He went to Claude in Slack and asked whether it had a Mac it could use. It said no, so he connected a virtual one. Could it get into the empty code base he had made for the new app? No again, so he gave it access ([21:07](https://youtu.be/qyPCVqFUyDo?t=1267)). Only then did he hand over the task: rewrite the app in the Swift language, run the old version and take screenshots, compare the two pixel by pixel, and don't stop until you're done ([21:33](https://youtu.be/qyPCVqFUyDo?t=1293)).

How long did it take, the host asked.

> "It's still running."

There was laughter. It had been going for a little over two weeks ([21:59](https://youtu.be/qyPCVqFUyDo?t=1319)). Along the way, Claude had decided on its own to live blog the work. It opened a Slack channel and posted a screenshot of its progress every few minutes ([22:48](https://youtu.be/qyPCVqFUyDo?t=1368)).

None of this needs the fancy features, he said. Give the model the task and a way to check its output so that it doesn't get stuck, and it will just go ([22:33](https://youtu.be/qyPCVqFUyDo?t=1353)).

### No magic trick

The prompt sounded so simple, the host said, that anyone in the room could have written it. So how do people join the very best users? His first response was that maybe you shouldn't listen to the LinkedIn influencers. Someone added not to read Twitter either, and the audience cheered (the captions don't show who said that) ([23:17](https://youtu.be/qyPCVqFUyDo?t=1397)).

Everyone is looking for the one weird trick, he went on, and it doesn't exist. You give the model a task that's too hard. You give it the tools to check its work, the same ones you would need yourself. You see where it struggles, and then you fix that, with a better prompt or by connecting it to the information it's missing ([23:28](https://youtu.be/qyPCVqFUyDo?t=1408)). That's about it.

It sounds very simple, said the host. He replied that people tend to overthink it and to over-engineer ([24:01](https://youtu.be/qyPCVqFUyDo?t=1441)). Building systems used to require that. So among engineers who have been coding for years or decades, he sees one very common way of failing: specifying too much, and trying to get the model to do the task exactly the way they would have done it ([24:08](https://youtu.be/qyPCVqFUyDo?t=1448)).

Many people are unlearning this, he said, and it's a journey. So is learning to treat the model as you would a coworker, which is about the level of intelligence he thinks it has reached ([24:29](https://youtu.be/qyPCVqFUyDo?t=1469)).

### Thousands of AI agents at once

How many AI agents had that two-week task started? He wasn't sure and would have to ask Claude. His guess was thousands, or tens of thousands ([24:48](https://youtu.be/qyPCVqFUyDo?t=1488)).

The next stretch introduces product features, and we'll give only the outline. One approach splits a big task up: one group of agents makes a first pass, another checks or summarizes it, and the work fans out again ([25:19](https://youtu.be/qyPCVqFUyDo?t=1519)). His background is in functional programming, a style that builds big things by combining small pieces, and he drew on that in the design ([26:27](https://youtu.be/qyPCVqFUyDo?t=1587)). Another approach repeats the same task on a schedule, every hour or every day ([27:40](https://youtu.be/qyPCVqFUyDo?t=1660)).

The team uses that second approach to have Claude maintain its own code ([28:11](https://youtu.be/qyPCVqFUyDo?t=1691)). One job looks for unused code every day. Others add tests where they're missing, or delete tests that aren't useful, some of them added by older models and some by people ([28:30](https://youtu.be/qyPCVqFUyDo?t=1710), [28:57](https://youtu.be/qyPCVqFUyDo?t=1737)). One that he especially loves is called, as he recalls, the "abstraction police." In a large code base, it finds things that are really the same idea built several times over, and merges them ([29:09](https://youtu.be/qyPCVqFUyDo?t=1749)).

Maybe 20 or 30 of these jobs run every day. It's not totally there yet, he said, but they're on the way to fully automating maintenance. As he sees it, that frees engineers to do what they actually want to do: ship new things, talk to users, and have some fun ([29:39](https://youtu.be/qyPCVqFUyDo?t=1779)).

### "Coding is solved," with a caveat

The host reminded him that he had said coding is basically solved. If everyone can write software now, what sets exceptional builders apart ([30:15](https://youtu.be/qyPCVqFUyDo?t=1815))?

He began with a caveat:

> "coding is solved for the kind of coding that I do. It's not solved for everyone."

Claude still struggles with systems code at the deepest levels, he said, and with distributed systems, in which many machines work together. It still isn't perfect at checking fine details on a screen, such as something being off by a pixel ([30:38](https://youtu.be/qyPCVqFUyDo?t=1838)).

Curious about the room, he asked for a show of hands. Whose code is written entirely by AI agents? Whose is more than half? About as many hands went up each time, he thought, perhaps slightly fewer the second time. Coding is getting closer to being solved for more kinds of code, he said ([31:04](https://youtu.be/qyPCVqFUyDo?t=1864)).

As for the people who are best at using Claude, he sees a certain mindset: they go by what actually happens. Forget what you learned about past models, he said, and forget the computer science theory from class. Look at the model in front of you, try a task, see where it struggles, and adjust ([31:32](https://youtu.be/qyPCVqFUyDo?t=1892)). People who can let go of what they assumed, and are open to retrying an idea that didn't work before, are the ones he sees doing very well now ([32:07](https://youtu.be/qyPCVqFUyDo?t=1927)).

### What is still worth learning the hard way?

The last question was for students of computer science: what should they still learn the hard way, the old way ([32:20](https://youtu.be/qyPCVqFUyDo?t=1940))?

This is where he told the calculator story. His advice was to learn not just computer science but how to apply it. The theory is fascinating and worth knowing. But there is also building products, developing a sense of design and of business, learning data science, and learning to talk to users. Combined with engineering, he said, that's where it becomes really valuable ([34:00](https://youtu.be/qyPCVqFUyDo?t=2040)). Those are the hard skills he would still be doing by hand ([34:30](https://youtu.be/qyPCVqFUyDo?t=2070)).

The host summed it up: start by making something you want yourself, then make something people want. Yes, he said ([34:36](https://youtu.be/qyPCVqFUyDo?t=2076)).

At the end he announced that everyone there would receive his company's Max 20X subscription, and the audience cheered ([34:53](https://youtu.be/qyPCVqFUyDo?t=2093)).

## What he has said elsewhere

Five months later, he and his colleague Katelyn Lesse were on the Lex Fridman Podcast, where many of the same subjects came up. Some of what he said matches. Some of it adds a layer.

### He was slow to let go, too

At Y Combinator he talked about people who want the model to do things their way. On Lex's show, he told his own story.

In late 2025 he was one of the last on his team to let Claude write all of his code. He cares about code, and he didn't trust Claude to write all of it. So he let Claude write about 90 percent, then opened an editor and tuned the last 10 percent by hand. He had an idea in his head, and he wanted that idea to be in the code ([6:26](https://youtu.be/Ghu6Od2nCuA?t=386)). Then he realized he hadn't opened his editor in about a month ([6:16](https://youtu.be/Ghu6Od2nCuA?t=376)). What Claude wrote was about as good as what he would have written, so he let it write ([6:57](https://youtu.be/Ghu6Od2nCuA?t=417)).

### Deleting even more, and guessing wrong

When Opus 5.5 shipped later, they deleted more of the system prompt. He couldn't recall whether it was another 20, 30 or 50 percent ([1:08:45](https://youtu.be/Ghu6Od2nCuA?t=4125)). His own habits had changed too. A year earlier he made a plan with Claude before every piece of work, and now he hadn't done that in a really long time ([1:08:59](https://youtu.be/Ghu6Od2nCuA?t=4139)).

He has even wondered whether, in a few years, they might just delete Claude Code itself ([1:09:21](https://youtu.be/Ghu6Od2nCuA?t=4161)). But he went on to say that his predictions tend to be off. He had expected to retire it about six months after launch ([1:10:20](https://youtu.be/Ghu6Od2nCuA?t=4220)). Later in the show he said that it actually has a pretty long lifespan, because people will always need some way to interact with the model ([2:03:41](https://youtu.be/Ghu6Od2nCuA?t=7421)).

### Beautiful designs lose to simple ones

When very senior engineers who have built complex systems join the team, he said, they tend to over-engineer everything at first. They quickly learn that what is beautiful from an engineering point of view isn't what actually works ([2:11:04](https://youtu.be/Ghu6Od2nCuA?t=7864)).

He counts himself in this. For a while they used a specialized database to help Claude find code, then realized that basic text search was enough. Whenever he tries to build something elegant on top of the model, it works okay, but the dumb, simple thing almost always works better ([2:11:20](https://youtu.be/Ghu6Od2nCuA?t=7880)).

He compared the model to something living here as well. In many ways it is more like an organism than a piece of math, he said, so you have to observe it, and it's hard to predict in advance ([1:52:20](https://youtu.be/Ghu6Od2nCuA?t=6740)).

### What isn't solved, in more detail

In December he said that their models and product could automate most product development and maintenance. The platform his colleague works on is probably getting there too, he said, but its systems are much more complex, and distributed systems are just much harder ([3:46](https://youtu.be/Ghu6Od2nCuA?t=226)). That fits the caveat he gave in July.

He had stopped reading code about six months earlier. He also said that some parts of a system still need to be read, depending on the kind of work you do ([1:10:53](https://youtu.be/Ghu6Od2nCuA?t=4253)). Still, he thinks not needing to read it is where things are heading. A whole set of systems now checks for bugs, privacy and security, he said, and they are better at it than he is ([1:11:34](https://youtu.be/Ghu6Od2nCuA?t=4294)).

He also talked about Jarred, who had suggested the Bun rewrite. The best engineers now, Boris said, are the ones who ask the right questions. Jarred has Claude do astonishing things for Bun, but Boris said he couldn't have asked those questions himself, because he doesn't know any of that material ([1:16:48](https://youtu.be/Ghu6Od2nCuA?t=4608)).

### More than one way to learn

When the talk turned to young people, his colleague Katelyn answered first. There has always been value in understanding at least one layer below the one you work in, Katelyn said, and those foundations are still worth learning ([1:20:55](https://youtu.be/Ghu6Od2nCuA?t=4855)). Boris added that there are different ways to do it. He hadn't studied computer science. He studied economics, then dropped out to start startups, and he thinks there's room for all kinds of paths ([1:22:20](https://youtu.be/Ghu6Od2nCuA?t=4940)). Maybe, he said, curiosity now pays off more than it used to. If you find a problem you care about, you can do so much more with it ([1:23:05](https://youtu.be/Ghu6Od2nCuA?t=4985)).

## Let's think about that

These are the editor's thoughts after reading these records. Boris didn't say them.

### Which kind of experience is he letting go of?

When you face a model, he says, forget what you learned about past models and the theory from class. But in his own examples, experience still seems to matter a great deal. The Bun rewrite relied on thorough tests that already existed, and on someone who knew what to ask. Even changing one line at a time to see what it does is an old and solid method.

Perhaps there are two kinds of experience. One is knowing **how to do it**: which step comes first, which style to use. The other is knowing **what good looks like**: where things tend to break, and when you can stop worrying. What he asks people to set aside seems closer to the first. The second isn't out of date at all. It has become what he calls giving the model a way to check its work.

The line may not be that clean, though. Many people learn what good looks like only by doing the work themselves, many times over. If there's less of that practice in the future, where will the judgment come from? The Y Combinator conversation didn't get to that. The way he learned, pulled along by one problem after another until he reached assembly, may be a clue, but we aren't sure.

### Some things can't wait for a stumble

Adding an instruction back only after repeated stumbles assumes that you can see the stumble, and that you can afford it. Code that comes out wrong can usually be redone. But some reminders exist for things that rarely happen and are serious when they do. Delete one of those, and it could be a long time before you notice any difference.

Interestingly, he said that what's left in the layer around the model is mostly safety, permissions, and code analysis. Our guess is that some things may never have been suited to deleting first and finding out later.

This is our extension of what he said. He was speaking to people who build AI products as well as people who use Claude Code, about the instructions they give a model, and he never said safety rules should go too. His team also has evals to compare against. Someone deleting their own instructions may not.

### When there's no old version to compare with

He says checking matters most. But both of his big examples, Bun and the desktop app, had something to be checked against: a set of tests, or an existing version. The answer was already there, and the AI's job was to reach it.

Many things have no earlier version. Is this essay any good? Was that decision right? What would you compare them with? When he held on to the last 10 percent, it was for the sake of an idea in his head, and that would be hard to turn into a test.

Maybe this is where people are still needed. Or maybe we're jumping to conclusions. The drawings he mentioned may have had no standard to compare against either, and a person can still tell at a glance whether one is good. But then the one doing the checking is us again.

### Notes

- The Y Combinator conversation was recorded the day after Opus 5 launched, for an audience of founders and people hoping to become founders, and it ended with a giveaway of his company's plan. What he says there about the product comes from someone who makes it, and it describes July 2026 only.
- The Bun team is part of Anthropic too, [acquired in December 2025](https://bun.com/blog/bun-joins-anthropic). So the example of Jarred and Bun is also the company talking about its own.
- The experiment of rewriting the app in Swift hadn't finished when this was recorded. Running for a long time isn't the same as succeeding. He didn't say what became of it on the December show, either.
- On prompt injection, he said in July that they could no longer get an attack to work. In December, describing a contest in which outsiders tried to attack the models, he put the attackers' success rate at "pretty much zero" ([1:33:34](https://youtu.be/Ghu6Od2nCuA?t=5614)).
- For the Y Combinator conversation, we used YouTube's automatic captions and checked them against a third-party transcript. Names the captions misheard have been corrected, and the CLAUDE.md in the quotation appears there as "Claude MD."
