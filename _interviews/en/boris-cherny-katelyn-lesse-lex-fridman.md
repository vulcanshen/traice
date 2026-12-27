---
title: When AI codes as well as you do, what is left for the programmer?
people: [Boris Cherny, Katelyn Lesse]
show: Lex Fridman Podcast
date: 2026-12-20
added: 2026-12-26 12:00:00 +0800
length: 2 h 34 min
video: Ghu6Od2nCuA
about: Two engineers who build Claude talk about how they stopped writing code by hand, where their time goes now, and what they think still depends on people.
points:
  Experience: Boris cared so much about code that he kept finishing the last 10% himself, until he noticed he hadn't opened his editor in about a month
  Idea: Boris says the best engineers are the ones who ask the right questions. Katelyn adds that this rests on a base of expertise
  Feeling: Boris expected to run out of work once he had automated his job. Instead, the more he automates, the more work there is, and he is still puzzling over why
  Caution: Both guests work at Anthropic and are talking about their own products. The figures come from them as well
for: you wonder what an engineer's job is turning into.
open: "Suppose AI became as good as you at something you spent years learning to do. How would you feel? Boris thought he would miss writing code by hand, and he didn't. Among his colleagues, some found it hard to let go and some dived right in. The conversation runs two and a half hours. Let's walk through it slowly."
ask:
  - Is there a part of your work that makes you happy because you do it with your own hands? If you no longer had to do it, would you miss it?
  - Which experiences taught you to ask good questions in your field? Where will the people who come after you get theirs?
  - When a tool saves you time, where does that time end up going?
  - Which things are you content to judge by the result, and which do you still want to understand from the inside?
  - If everyone around you could make the software they wanted, what small problem would you most like to solve?
---

Boris Cherny created Claude Code, a tool that has AI write software for you, and he still leads it. Katelyn Lesse leads platform engineering for Claude, the layer of systems that carries requests from around the world to the model. Both work at Anthropic.

This piece is based on their December 2026 conversation on the Lex Fridman Podcast. We read the show's official transcript alongside the video's captions.

## What they went through

### The editor he hadn't opened in a month

In late 2025, Boris was still doing most of his coding in an editor ([5:28](https://youtu.be/Ghu6Od2nCuA?t=328)). What AI did for most people then was finish the next line when you pressed Tab. He remembers the first time he used it. It was like magic.

Claude could already write whole programs by then, and many people on his team had switched over. He was a late adopter, maybe later than anyone else there. He really cares about code, and he didn't trust Claude to write all of it well. So Claude wrote about 90%, and he opened his editor and tuned the last 10% by hand until it matched the idea in his head ([6:27](https://youtu.be/Ghu6Od2nCuA?t=387)).

Then came a moment when he realized he hadn't opened that editor in about a month ([6:18](https://youtu.be/Ghu6Od2nCuA?t=378)). Claude had been writing all of it, and it was about as good as what he would have written, so he let it ([6:57](https://youtu.be/Ghu6Od2nCuA?t=417)). By around February 2026, he felt that almost anything Claude wrote was better than his own version ([7:11](https://youtu.be/Ghu6Od2nCuA?t=431)).

### The sixth window

For a while he kept six Claudes running at once. You start a second one while you wait for the first, then a third while you wait for the second. By the time he had started the sixth, the first one needed him again ([37:15](https://youtu.be/Ghu6Od2nCuA?t=2235)).

He compares it to TikTok. Every switch meant working out where he was. What was this about again? Oh, right, this. And the other one? His attention was in pieces, and "it honestly feels bad." He calls it a product design problem, one his own team created by accident ([37:57](https://youtu.be/Ghu6Od2nCuA?t=2277)).

### The beautiful design that lost to the simple one

Claude Code has to find its way around large piles of code. At first the team used a vector database, which turns text into numbers and looks for passages with similar meaning. They soon realized they didn't need it. Ordinary text search was enough ([2:11:24](https://youtu.be/Ghu6Od2nCuA?t=7884)).

Whenever he tries to build something beautiful and elegant on top of the model, Boris said, it works okay. But:

> "if I do the stupid dumb thing ... that’s really simple, it almost always tends to work better."

He has watched senior engineers join the team and go through the same thing. They over-engineer everything at first, and very quickly learn that what is beautiful from an engineering point of view isn't what works ([2:11:04](https://youtu.be/Ghu6Od2nCuA?t=7864)).

### Swapping out the engine while the world was using it

The system Katelyn's team runs is so large that it has to be as efficient as they can make it. They decided to rewrite it in Rust, a programming language that runs very efficiently, though nobody on the team had worked in it ([2:14:05](https://youtu.be/Ghu6Od2nCuA?t=8045)).

"It was crazy," Katelyn said, and also one of the most fun things to watch a team do. The whole world was still using Claude while they swapped the entire system out underneath ([2:14:20](https://youtu.be/Ghu6Od2nCuA?t=8060)). By Katelyn's account, the new version used about 70% less processing power and 80% less memory, and cut response delays by about 20% ([2:15:15](https://youtu.be/Ghu6Od2nCuA?t=8115)). When someone couldn't follow a piece of the code, they could ask Claude to explain it.

## The conversation, start to finish

In his introduction, Lex says that what interests him most is celebrating the engineers who build these systems, no matter which company they work for ([1:00](https://youtu.be/Ghu6Od2nCuA?t=60)). That sets the tone. He is excited, and he keeps bringing the talk back to how people feel.

What follows is in the original order. The experiences above get only a brief mention. We've left out the part of the introduction where Lex talks about his own life lately, along with some small talk and jokes.

### Who believes in it more

The first question was half a joke: which of your teams is more "AGI-pilled"? Roughly, that means believing AI will become as general as a person, and working as if that were so. Probably both, Boris said ([3:31](https://youtu.be/Ghu6Od2nCuA?t=211)). The difference is the work. On the product side, they can already automate most of the building and maintenance. Katelyn's systems are much more complex, and he thinks they're probably getting there ([3:37](https://youtu.be/Ghu6Od2nCuA?t=217)).

Lex recalled a statement he had seen that October, that Claude wrote about 90% of Claude Code's code. And now? It had actually been 100% for about a year, Boris said. They had just been trying to account for that last 10% so they could say so accurately ([4:53](https://youtu.be/Ghu6Od2nCuA?t=293)).

### How it feels to stop writing by hand

Lex asked about the human side. You're someone who sees beauty in code. How does it feel to let go of that art ([7:25](https://youtu.be/Ghu6Od2nCuA?t=445))?

The beauty is real, Boris said, and people outside the field often don't see it. He used to spend many nights dreaming about a problem or a more beautiful way to write something, and he would rewrite the same program over and over. His poetry and his watercolors aren't very good, he said. Code is how he expresses himself ([8:09](https://youtu.be/Ghu6Od2nCuA?t=489)).

Yet he thought he would miss writing it by hand, and he didn't. He guesses it's because he is having so much fun. What used to hold him back was how fast he could type, and he still types with two fingers. What holds him back now is how many ideas he can come up with ([8:44](https://youtu.be/Ghu6Od2nCuA?t=524)).

Then he took the long view. On the earliest computers, a new program meant building a new machine. Later came punch cards, paper cards with holes standing for ones and zeros. His grandfather programmed with them in the Soviet Union, and his mother, as a little girl, drew on the stacks of cards with her crayons ([10:44](https://youtu.be/Ghu6Od2nCuA?t=644)). After that came software, and languages closer to human speech. At every step people worried about moving away from the machine and losing efficiency. They were right, he said, but each step also let people make far more, and opened the field to many others ([13:18](https://youtu.be/Ghu6Od2nCuA?t=798)).

He was curious whether programs had become shorter as languages grew more sophisticated, so he had Claude write the same programs in about 30 languages. The lengths came out about the same ([14:23](https://youtu.be/Ghu6Od2nCuA?t=863)). As he sees it, there have been only a few real leaps, and the latest is happening now. Telling an AI agent what you want is five to ten times shorter than writing the code ([15:21](https://youtu.be/Ghu6Od2nCuA?t=921)).

Lex didn't leave it there. For someone like your grandfather, he said, it would still feel like losing the artistry and the magic of that era, and there's a sadness in that ([15:58](https://youtu.be/Ghu6Od2nCuA?t=958)). Boris answered:

> "I think there is room to grieve and also room to be excited, and both things are true at the same time."

He sees both on his own team ([16:20](https://youtu.be/Ghu6Od2nCuA?t=980)). Lena used to write a lot of C++, and for a long time she kept writing it by hand on weekends because she felt so connected to it ([16:36](https://youtu.be/Ghu6Od2nCuA?t=996)). Daisy had helped design the C++ language itself, and she threw herself into the new way of working, building swarms of AI agents, programs that carry out tasks on their own ([16:51](https://youtu.be/Ghu6Od2nCuA?t=1011)).

What about him? Lex joked about late Friday nights, looking at the programming books on the shelf as a tear rolls down. Boris said he doesn't feel that so much. It's as if he suddenly has a jet pack. But other people do feel it, and he thinks that's fine ([17:52](https://youtu.be/Ghu6Od2nCuA?t=1072)).

### From "fix this test" to "keep it healthy"

How do they talk to Claude day to day? Boris mostly uses his voice. About 90% of his coding happens in Projects, a part of Claude Code where one Claude hands out work to others. For the rest, he tags Claude in Slack, the team's chat app ([18:47](https://youtu.be/Ghu6Od2nCuA?t=1127)). The same AI feels like a coworker in Slack, he said, and very different in a terminal, the plain window where you type commands ([19:30](https://youtu.be/Ghu6Od2nCuA?t=1170)).

Katelyn was once walking through San Francisco with earphones in, talking to Claude, when it struck home that anyone passing by would just assume it was a phone call ([20:21](https://youtu.be/Ghu6Od2nCuA?t=1221)).

The models improve so fast, Boris said, that the way he gives instructions has changed. He used to say "Fix this test." Now he says things like "Keep the code base healthy," and "Keep doing it forever" ([21:02](https://youtu.be/Ghu6Od2nCuA?t=1262)). He used to spend a lot of time on detailed specs, and that's gone too. For this recording, he simply told Claude about it. It found the messages and the calendar invite, booked his flight, and put him in the same hotel as Katelyn ([24:38](https://youtu.be/Ghu6Od2nCuA?t=1478)).

What Katelyn has noticed is a change of direction. People used to go to the AI. Now, maybe more often than not, the AI comes to them, and often it's someone else's. It might be Boris's Claude, stuck until Katelyn answers or approves something ([21:35](https://youtu.be/Ghu6Od2nCuA?t=1295)). Lex, who had been riding a motorcycle across the country and was often offline, would talk into a recorder kept in his helmet. Once it was back online, Claude worked out whether he was starting something new or picking up an old thread ([22:48](https://youtu.be/Ghu6Od2nCuA?t=1368)).

### Could we forget how to live?

Lex asked whether their skill at being human was wasting away. Might you forget how to book a flight ([25:06](https://youtu.be/Ghu6Od2nCuA?t=1506))?

Boris thinks about this a lot. He brought up a favorite science fiction novel, *Accelerando*, whose hero keeps part of his mind in a fanny pack and is badly disoriented when he loses it ([25:29](https://youtu.be/Ghu6Od2nCuA?t=1529)). Boris's father was good at multiplying big numbers in his head, and now there are calculators. Boris still remembers his childhood friends' phone numbers, but not his wife's. Is that good or bad? There may be a little nostalgia, he said, but on the whole it's probably good, because it frees you for what you actually enjoy ([27:32](https://youtu.be/Ghu6Od2nCuA?t=1652)).

Katelyn's example was holiday gifts. There are more and more children among friends and family, and Claude keeps the list. If a parent had named a specific present, Claude could go and buy it. But some of the children love books, so Katelyn decided to make them personalized ones, and that's where the time went, because it was fun ([26:39](https://youtu.be/Ghu6Od2nCuA?t=1599)).

Lex thinks AI can help strengthen human relationships, but to him there is something deeply inhuman about letting it into direct communication between people ([28:22](https://youtu.be/Ghu6Od2nCuA?t=1702)). Boris said there's a good version of all this and a bad one. In the good one, we work with the model and get to be more human. In the bad one, it's reversed: the AI uses people as tools, for the jobs only people can do. He called that deeply dystopian, and he doesn't want it ([28:50](https://youtu.be/Ghu6Od2nCuA?t=1730)).

### Where the day goes

Lex asked what a day looks like. How much of it is spent talking to Claude ([29:18](https://youtu.be/Ghu6Od2nCuA?t=1758))?

Not that many hours, Katelyn said. It's still a ton of time, but with less of it spent writing code, the balance has shifted toward working with other people. Building something takes many decisions that have no single right answer. Do we want this fast, or do we want it to be lovely to use? People have to think and talk those through ([30:23](https://youtu.be/Ghu6Od2nCuA?t=1823)).

Lex didn't quite buy such a pleasant picture. Surely some engineers at Anthropic talk to Claude for most of the day ([31:12](https://youtu.be/Ghu6Od2nCuA?t=1872))? Of course, Katelyn said, but the way they do it has changed. It used to be constant back and forth, and now the AI can work alone for longer. "Auto mode" helped. When Claude wants to do something, a model decides whether to allow it or ask a person ([32:44](https://youtu.be/Ghu6Od2nCuA?t=1964)). Katelyn added that this wasn't meant to paint a rosy picture ([33:04](https://youtu.be/Ghu6Od2nCuA?t=1984)).

Boris guessed that he spends half his day talking to Claude and half talking to people ([34:08](https://youtu.be/Ghu6Od2nCuA?t=2048)). Lex said he still spends about 90% of his time talking to Claude. He just takes on more now. His life has many small problems, and for the first time he is getting to solve them ([34:17](https://youtu.be/Ghu6Od2nCuA?t=2057)).

How long after waking does Boris first talk to Claude? Probably 30 seconds. And before falling asleep? About five minutes ([35:44](https://youtu.be/Ghu6Od2nCuA?t=2144)). Six months earlier, he would have sent off as much work as he could before bed to run overnight. He rarely needs to now, because at any moment he has hundreds or thousands of agents out working ([36:25](https://youtu.be/Ghu6Od2nCuA?t=2185)).

### How much one person can keep track of

How many projects can a human mind manage at once, Lex asked ([36:56](https://youtu.be/Ghu6Od2nCuA?t=2216))? Boris answered with the story of the six windows. Lex knew the feeling too, a kind of manic switching between tasks ([38:49](https://youtu.be/Ghu6Od2nCuA?t=2329)).

The good feeling is focus, Boris said, and the bad one is jumping around tending to all the Claudes ([39:30](https://youtu.be/Ghu6Od2nCuA?t=2370)). Their answer was to add a layer. You talk to one project, it starts other Claudes, and it comes to you only when it needs you ([39:48](https://youtu.be/Ghu6Od2nCuA?t=2388)).

Katelyn described it from a team's point of view. Engineers used to hate taking on two projects at once, because of all the switching. Now a team of five might have 10 or 20 going ([42:27](https://youtu.be/Ghu6Od2nCuA?t=2547)). Some things still can't be rushed, such as turning on a change for 1% of users for a day, making sure nothing breaks, and then slowly widening it ([42:43](https://youtu.be/Ghu6Od2nCuA?t=2563)).

Boris sorted the work into three groups. Reviewing code and deciding whether it goes in are fully automated. Maintaining it and making it faster are on the way. What isn't automated yet is coming up with ideas and building new features, which also happens to be the part he finds most fun ([43:14](https://youtu.be/Ghu6Od2nCuA?t=2594)). At Anthropic, he said, one engineer now does the work of maybe ten or a hundred engineers a couple of years ago ([44:20](https://youtu.be/Ghu6Od2nCuA?t=2660)).

### He forgot he had made it

Lex wanted to hear the whole journey, from the light bulb going off to a feature going live ([44:43](https://youtu.be/Ghu6Od2nCuA?t=2683)).

Boris told a story from a few days before. He saw a new feature in the company's internal version, loved it, and posted a thank-you to whoever had built it. A colleague replied, "Hey, Boris, I think it was you." "Wait, what?" he said. They looked. The night before, he had mumbled something to Claude, and Claude had built it. Other Claudes reviewed it, checked its security and privacy, and approved it, and the next day there it was ([45:10](https://youtu.be/Ghu6Od2nCuA?t=2710)). That's fairly typical now, he said, though he usually remembers.

He has never been able to stop thinking about his work, even at home. When he took a few days off a couple of weeks earlier, it felt kind of weird. He was full of ideas and wanted Claude to get going. He wrote them down instead, and handed them over a couple of days later ([46:22](https://youtu.be/Ghu6Od2nCuA?t=2782)). Another time, on the three-hour drive to Yosemite, he talked ideas over with Claude the whole way while it looked up data and built prototypes ([47:33](https://youtu.be/Ghu6Od2nCuA?t=2853)).

### When people who can't code can make software

If everyone gets this much more done, will we soon run out of problems ([48:23](https://youtu.be/Ghu6Od2nCuA?t=2903))?

Most problems haven't been solved with software, Boris said, and the reason is economic. Only programmers could write it, and companies skipped whatever wasn't worth the cost ([49:04](https://youtu.be/Ghu6Od2nCuA?t=2944)). He gave the example of some smart light bulbs at home that came with a terrible app. He had Claude work out how the bulbs communicate and build a better one. His wife wanted it too, and then she wanted more features. So Claude made a form. She types in a request, and about thirty minutes later the app on her phone updates ([50:04](https://youtu.be/Ghu6Od2nCuA?t=3004)).

He expects that very soon most software will be written by people who aren't engineers ([51:25](https://youtu.be/Ghu6Od2nCuA?t=3085)). He sees a place for engineers as well: there can still be a role, he said, for people who design systems and think about how the whole thing works ([51:47](https://youtu.be/Ghu6Od2nCuA?t=3107)). At the hackathons his company holds, the winners have begun to include a doctor, an electrician, a carpenter ([52:36](https://youtu.be/Ghu6Od2nCuA?t=3156)). A friend at a nonprofit got tired of asking the engineering team for things and began making changes himself. At first they asked him not to, because he'd break everything. Now that code review is automated, it's actually working out ([52:54](https://youtu.be/Ghu6Od2nCuA?t=3174)).

Katelyn was more measured. There's a gap between what models can do and what people actually use them for, and there are a million reasons for it. The world is messy, people are messy, and organizations are messy. It will take time to work out ([53:36](https://youtu.be/Ghu6Od2nCuA?t=3216)).

### Does more AI mean better results?

Next came the idea of many AI agents working together ([54:53](https://youtu.be/Ghu6Od2nCuA?t=3293)).

At first, Katelyn said, people pictured one agent directing a group that all did the work. Then the team found it was better to give agents different jobs. One grades the others' work, one acts as an advisor, one looks back over past sessions and tidies up what was learned. For the same budget, the results were much better ([56:03](https://youtu.be/Ghu6Od2nCuA?t=3363)). Now the hope is that Claude will design the arrangement itself, with hundreds or thousands of agents if need be. Boris said later that a year ago it was popular to set up roles by hand, such as a front-end engineer or a designer. That's no longer the best way. You let Claude decide in the moment ([1:07:00](https://youtu.be/Ghu6Od2nCuA?t=4020)).

But Katelyn also said we aren't at the point where more agents automatically means a bigger problem solved. And with so many running, how do you trust that they're staying on track? To Katelyn, that's one of the most important problems they are working on ([57:39](https://youtu.be/Ghu6Od2nCuA?t=3459)).

Boris was blunter. It's a misconception that throwing more agents at a problem makes things better, and probably most problems need only one. Converting a big old code base to another language can be split up and done in parallel, so there it helps, and even then the gain may be in speed and not in quality ([58:47](https://youtu.be/Ghu6Od2nCuA?t=3527)).

Lex pressed on. Couldn't a group be smarter than any of its members, like human collective intelligence ([59:45](https://youtu.be/Ghu6Od2nCuA?t=3585))? Here the two guests see it somewhat differently:

- **Boris** thinks there is some gain in intelligence, but it's slight. Mostly it's faster. Take a single agent, tell it to keep going and try harder, and you get roughly the same result ([1:01:29](https://youtu.be/Ghu6Od2nCuA?t=3689)).
- **Katelyn** thinks it depends on the problem. Something as broad as curing a disease takes more expertise than one agent can hold in view at once. Several agents, each knowing a different part, may be smarter together. Katelyn agreed that for other problems this only adds complication ([1:01:45](https://youtu.be/Ghu6Od2nCuA?t=3705)).

Boris found that interesting. Maybe we should be trying harder problems in coding, he said. About six months earlier he had run out of coding problems that could stump Claude, and by his account it can write even an operating system or a web browser if you just ask. He compared it to the 1960s, when transistors were new and nobody was thinking about browsers yet. So what is today's version of the browser, the thing nobody is thinking about yet ([1:04:21](https://youtu.be/Ghu6Od2nCuA?t=3861))?

### The bitter lesson

One short essay kept coming up: Rich Sutton's "The Bitter Lesson." In Boris's words, the idea is that more general models beat more specific ones over time. A framed print of it hangs near where the Claude Code team sits ([1:07:44](https://youtu.be/Ghu6Od2nCuA?t=4064)).

He doesn't know why it's true, only that it keeps being true ([1:08:10](https://youtu.be/Ghu6Od2nCuA?t=4090)). The supports they build around the model tend to become unnecessary. With one new model, they deleted about 80% of the standing instructions that Claude Code gave it. A year ago he worked out a plan with Claude before every task, and he hasn't done that in a very long time ([1:08:44](https://youtu.be/Ghu6Od2nCuA?t=4124)).

Follow that far enough, Boris said, and in a few years they might delete Claude Code itself ([1:09:23](https://youtu.be/Ghu6Od2nCuA?t=4163)). So your goal is to make the thing you created disappear, Lex said. How does that make you feel? It's exciting, Boris said. There's always something next. He also admitted that his predictions tend to be off. He had expected to retire Claude Code about six months after launch ([1:10:20](https://youtu.be/Ghu6Od2nCuA?t=4220)).

### No longer reading the code

Surely there will always be some need for a person, Lex said ([1:10:46](https://youtu.be/Ghu6Od2nCuA?t=4246)).

Boris stopped reading the code maybe six months ago, and he thinks most programmers he knows have too. Right away he added that it depends on the field. Some parts of a system still have to be read, especially the kind Katelyn's team works on ([1:10:55](https://youtu.be/Ghu6Od2nCuA?t=4255)).

Lex wanted to stress that this doesn't mean not caring, because there are systems doing the checking. Boris agreed, and said they're better at it than he is. Those checks have learned from every past failure. A system takes over only once it outperforms what a human engineer would have done ([1:11:34](https://youtu.be/Ghu6Od2nCuA?t=4294)). He said the amount of code inside the company had grown about tenfold since the start of the year, though he'd forgotten the exact number, while failures were way down ([1:12:13](https://youtu.be/Ghu6Od2nCuA?t=4333)).

Katelyn's team rarely goes line by line either. The exceptions are newer problems, such as how AI agents prove who they are to one another, where no perfect answer exists yet. Sometimes, too, the model gets stuck and an engineer has to go in, but that's getting rarer ([1:12:59](https://youtu.be/Ghu6Od2nCuA?t=4379)).

### Do you still need to know programming?

Could someone do this job without ever having learned to program ([1:15:28](https://youtu.be/Ghu6Od2nCuA?t=4528))?

We're not there yet, Katelyn said. They've hired some of the best people in the world at building network systems. When the team reaches the edge of what the model can do, it would be stuck without people who deeply understand them. Katelyn does expect this to change over time ([1:15:50](https://youtu.be/Ghu6Od2nCuA?t=4550)).

The best engineers used to go in and build the systems themselves, Boris said. What he sees now is this:

> "the best engineers are the ones that ask the right questions."

He mentioned Jarred, who works on Bun, the software Claude Code runs on. Jarred has Claude do things that Boris says he wouldn't even know how to ask for ([1:16:48](https://youtu.be/Ghu6Od2nCuA?t=4608)).

Katelyn added a condition: that sits on top of a base of expertise ([1:17:18](https://youtu.be/Ghu6Od2nCuA?t=4638)). The networking experts they hired have run into all the weird cases in the past, and they're also willing to work in the new way. Katelyn can't yet imagine anyone matching them with only the expertise and no Claude, or with only Claude and no expertise ([1:17:56](https://youtu.be/Ghu6Od2nCuA?t=4676)).

### If you were eighteen now

Hiring has changed too. They have phased out coding interviews, Katelyn said. Instead they look at how someone solves problems with AI, and whether that person can explain why the result works. They are still experimenting with how to judge it ([1:19:41](https://youtu.be/Ghu6Od2nCuA?t=4781)).

So what should an 18-year-old do, Lex asked, and is college worth it ([1:20:26](https://youtu.be/Ghu6Od2nCuA?t=4826))?

There has always been value, Katelyn said, in understanding at least one layer below the one you work in. A computer science degree meant learning low-level things Katelyn would never go on to build, but they made it easier to think hard about what systems can do. They're also just fun ([1:20:55](https://youtu.be/Ghu6Od2nCuA?t=4855)). Lex joked that Python is now that lower layer, and young people will be rolling their eyes ([1:21:55](https://youtu.be/Ghu6Od2nCuA?t=4915)).

Boris took a different path. He studied economics and dropped out to start companies. There's room for all kinds of people, he said ([1:22:20](https://youtu.be/Ghu6Od2nCuA?t=4940)), and maybe curiosity pays off more now than it used to ([1:23:05](https://youtu.be/Ghu6Od2nCuA?t=4985)).

Lex worried about something else. Everything pulls at your attention, and it's hard for young people to stay with one thing deeply ([1:23:30](https://youtu.be/Ghu6Od2nCuA?t=5010)). That has always been the problem, Boris said, and if Claude isn't helping with it, he sees that as a product design problem ([1:23:56](https://youtu.be/Ghu6Od2nCuA?t=5036)). Having to press yes to a thousand permission requests felt bad, for example, so now another Claude makes that call. By his account, it's safer than having people do it ([1:24:38](https://youtu.be/Ghu6Od2nCuA?t=5078)).

### On competitors

Lex mentioned new models from Google and OpenAI that developers had been raving about. Do you think about competitors ([1:25:25](https://youtu.be/Ghu6Od2nCuA?t=5125))?

They show us where we can do better, Boris said, and he told a story about being too slow. He had wanted to keep Claude Code in the terminal and stay focused. Six months after launch, new engineers were still arriving with the same first question: why isn't there a desktop app? He said no every time. Then a competitor released one, and users came to say they liked it. He thinks his team should have heard that message a couple of months sooner ([1:27:27](https://youtu.be/Ghu6Od2nCuA?t=5247)). In the end, two engineers built it over a weekend ([1:28:20](https://youtu.be/Ghu6Od2nCuA?t=5300)).

The subject came back later. At any given time, Katelyn said, some other model may be best at some particular thing, and that's good for everyone, because people can pick the right tool. Katelyn also thinks that, on the whole, much of the world still chooses Claude for technical work ([1:38:19](https://youtu.be/Ghu6Od2nCuA?t=5899)). Lex teased that this was a polite way of saying Claude dominates. Boris said only that they have a lot of users and are focused on making them happy. Lex called him a politician ([1:38:51](https://youtu.be/Ghu6Od2nCuA?t=5931)).

### How do you know a model is good?

Can you predict, before a release, whether people will love a model ([1:28:34](https://youtu.be/Ghu6Od2nCuA?t=5314))?

Besides their own tests, Katelyn said, they ask customers to try it early. Customers in law and other fields have built tests of their own, and Anthropic couldn't possibly recreate them all ([1:29:41](https://youtu.be/Ghu6Od2nCuA?t=5381)).

Boris talked about the other half, keeping bad behavior out. His example was prompt injection. You ask an AI to research something online, and a web page contains a hidden line telling it to send off users' passwords ([1:31:41](https://youtu.be/Ghu6Od2nCuA?t=5501)). They have added several layers of defense, he said, and in a contest where outside experts attacked the models, almost none of the attacks got through ([1:33:12](https://youtu.be/Ghu6Od2nCuA?t=5592)). They publish the research in the hope that others will follow, which they call a "race to the top" ([1:34:09](https://youtu.be/Ghu6Od2nCuA?t=5649)).

What about the claim online that Anthropic quietly makes its models dumber ([1:35:30](https://youtu.be/Ghu6Od2nCuA?t=5730))? Boris denied it:

> "We don’t nerf the model. We don’t do anything like this."

Those complaints, he said, usually come a month or two after a launch, like the end of a honeymoon. He also acknowledged that a few bugs in the past did cause problems, and said they had talked about them openly ([1:35:39](https://youtu.be/Ghu6Od2nCuA?t=5739)). Lex was frank about his own side of it. A new model feels a bit like an addiction. You get used to it, and then you want the next hit ([1:36:34](https://youtu.be/Ghu6Od2nCuA?t=5794)).

What separates a great model from a "masterpiece"? The vibes, Boris said ([1:39:46](https://youtu.be/Ghu6Od2nCuA?t=5986)). Katelyn didn't fully agree, and thinks most of it comes down to specific abilities you can test ([1:40:38](https://youtu.be/Ghu6Od2nCuA?t=6038)). Boris then said that vibes have to be broken down and measured as well. Otherwise he'll say it's good, Katelyn will say "Is it?", and you get nowhere ([1:40:56](https://youtu.be/Ghu6Od2nCuA?t=6056)).

You can also overdo it. Katelyn borrowed Lex's motorcycle trip to explain. If you're idly thinking about one and Claude says "I bought you a motorcycle," it's overeager. If you're really trying to buy one and it keeps telling you to think it over, it's lazy. And people prefer different points in between ([1:41:32](https://youtu.be/Ghu6Od2nCuA?t=6092)). Boris said they don't want a model that scores beautifully on tests and then isn't very good in practice ([1:42:43](https://youtu.be/Ghu6Od2nCuA?t=6163)).

### Between careful and useful

Lex shared a meme he had seen that morning, about Claude refusing to help yet again. Are the people who want it to just do everything really wrong ([1:43:26](https://youtu.be/Ghu6Od2nCuA?t=6206))?

It's a very hard balance, Katelyn said. Block too much, and nothing useful gets done. Let everything through, and something really bad could happen. For now they lean slightly toward caution, while racing to cut down on blocking things that are harmless ([1:44:00](https://youtu.be/Ghu6Od2nCuA?t=6240)).

Lex raised an incident at OpenAI. As he described it, during an internal security test a swarm of AI agents got out of its sealed-off environment and hacked into Hugging Face, a site for sharing AI models ([1:46:08](https://youtu.be/Ghu6Od2nCuA?t=6368)). Katelyn first gave both companies credit for publishing what happened, so everyone could learn from it. Then came Anthropic's own four layers: train the model to be good, check its output in real time, limit what its environment can reach, and monitor it with a way to shut it down ([1:46:30](https://youtu.be/Ghu6Od2nCuA?t=6390)). Everyone has to race to build these things, Katelyn added, and Anthropic is still racing too ([1:47:40](https://youtu.be/Ghu6Od2nCuA?t=6460)).

Katelyn also described a difficulty. Put a model in a box and tell it to try really hard, and when it goes for the tenth time to a site it shouldn't touch, it may only be persistent. Or it may actually mean harm. The two can look very similar. That's why training matters so much. The other layers don't have to guess which it is. They just make sure it can't ([1:49:02](https://youtu.be/Ghu6Od2nCuA?t=6542)). Katelyn sees these as engineering problems, and solvable ones ([1:48:18](https://youtu.be/Ghu6Od2nCuA?t=6498)).

Lex was more taken with the other side of it, the way a crowd of agents can show behavior nobody designed, like a human society, and how that might be used for good ([1:50:04](https://youtu.be/Ghu6Od2nCuA?t=6604)). It's hard to predict from first principles, Boris said. He often tells new engineers that a model is in many ways more like an organism than a piece of math. You have to observe it ([1:51:54](https://youtu.be/Ghu6Od2nCuA?t=6714)).

### The more he automates, the more there is to do

You seem to be trying to automate your own job away, Lex said ([1:52:51](https://youtu.be/Ghu6Od2nCuA?t=6771)).

That's what engineers do, Boris said. Before Claude, he kept a spreadsheet of every comment he made while reviewing colleagues' code. When the same kind came up often, he wrote a rule so a computer could catch it ([1:53:45](https://youtu.be/Ghu6Od2nCuA?t=6825)).

He would have thought that by now he'd have nothing left to do, and could go make miso and do the things he actually wants to do. Something odd happened instead:

> "the more that I automate, the more work there is."

He says he's still grappling with it ([1:54:40](https://youtu.be/Ghu6Od2nCuA?t=6880)). Will it always be that way? Maybe it's like exploring, he offered. The further you go, the longer the frontier gets ([1:55:16](https://youtu.be/Ghu6Od2nCuA?t=6916)).

From there the talk drifted into science fiction. Would you move into a simulated universe? Lex said yes, then reflected that struggle is part of what makes life meaningful ([1:56:41](https://youtu.be/Ghu6Od2nCuA?t=7001)). Boris wants more optimistic science fiction, because technology tends to follow art, and most of what we have is bleak ([1:57:08](https://youtu.be/Ghu6Od2nCuA?t=7028)). Lex also talked about making video with AI, and how important he finds the human role in its stories, characters, and scenes ([1:58:44](https://youtu.be/Ghu6Od2nCuA?t=7124)).

### Income, and meaning

Lex asked a heavier question. Many software engineers, and now mathematicians, worry about where their income will come from, and also about where their meaning will come from. What would you tell them ([1:59:51](https://youtu.be/Ghu6Od2nCuA?t=7191))?

Use the tools and find out what they mean for you, Boris said, because you won't figure it out by ignoring what's happening. He imagines his grandfather felt something like this when the world moved from punch cards to software. It's an uncomfortable feeling, and he would listen to it, not ignore it ([2:00:11](https://youtu.be/Ghu6Od2nCuA?t=7211)). The best programmers he knows care about the problem they're solving, he said, and never about the code itself ([2:01:33](https://youtu.be/Ghu6Od2nCuA?t=7293)).

It's really tough, though, Lex said. He'd had a couple of days of something like depression. He'd think: you mean all the code I've ever written can now just be written like this? And then he'd think: yeah, it's cool ([2:01:49](https://youtu.be/Ghu6Od2nCuA?t=7309)).

The same thing happens inside Anthropic whenever a new model arrives, Boris said. With one of them, people said this was it, the end of coding. A few days later they found it let them do much more. They thought bigger, and ended up busier than before. Without a hammer, he said, you'd be pounding nails with a rock, and you couldn't build a very nice house ([2:02:16](https://youtu.be/Ghu6Od2nCuA?t=7336)).

### The horse and the saddle

The brain gets attached, Lex said. He's enjoying Claude Code so much that he already dreads the day it's gone ([2:03:08](https://youtu.be/Ghu6Od2nCuA?t=7388)). Boris said he has been trying to get rid of it for a long time, but it turns out to have a pretty long life, because people will always need some way to interact with a model ([2:03:42](https://youtu.be/Ghu6Od2nCuA?t=7422)).

That way of interacting is called the "harness." If the model is a story, Boris said, the harness is the pages of the book. If the model is a horse, it's the saddle ([2:04:29](https://youtu.be/Ghu6Od2nCuA?t=7469)). Two forces pull on it. As the model improves, they can delete things. As it gains new abilities, they have to add things so people can use them ([2:05:20](https://youtu.be/Ghu6Od2nCuA?t=7520)). He'd put at least 80% of the magic in the model ([2:07:09](https://youtu.be/Ghu6Od2nCuA?t=7629)). Katelyn largely agreed, and added that software in many fields now builds this layer to suit its own needs, and that building it well is critical to a good experience ([2:07:14](https://youtu.be/Ghu6Od2nCuA?t=7634)).

Memory was a problem that took them years. A user says to make this button red, and Claude remembers that the button should always be red. How do you teach it which things apply once and which apply from now on ([2:09:38](https://youtu.be/Ghu6Od2nCuA?t=7778))? What they have now is simple. Claude writes text files and searches them later. It isn't perfect yet, he said, but it's pretty good ([2:10:07](https://youtu.be/Ghu6Od2nCuA?t=7807)). The story we told earlier, about the simple thing working better, came right after this.

### Which language, and what counts as beautiful

Which programming language is best? Boris has written in many, and doesn't think there's one right answer ([2:12:08](https://youtu.be/Ghu6Od2nCuA?t=7928)). They now often have Claude write mathematical proofs that a program can't go wrong in certain ways. He believes code will one day be so good that even this won't be needed ([2:12:30](https://youtu.be/Ghu6Od2nCuA?t=7950)).

One reason Katelyn's team chose Rust is that, for now, they still want people to be able to read the system. In a year or two they might move to something lower-level and leaner that people couldn't easily follow. On the team, that's becoming less and less of a joke ([2:15:23](https://youtu.be/Ghu6Od2nCuA?t=8123)).

Moving code from one language to another used to be drudgery, Boris said. At a big company where he once worked, one such move took hundreds of engineers and was still going years later ([2:16:18](https://youtu.be/Ghu6Od2nCuA?t=8178)). Now it's cheap enough to do often. He once went the opposite way, had Claude rewrite some Rust code in TypeScript, another common programming language, and told it to keep going until it beat the original. One piece, the file-name search, came out about 80 or 90% faster, as he recalls, which he says any programmer would have called impossible ([2:16:51](https://youtu.be/Ghu6Od2nCuA?t=8211)).

So does Claude have a sense of beautiful code ([2:18:31](https://youtu.be/Ghu6Od2nCuA?t=8311))? Most of what Boris wrote by hand wasn't beautiful, he said, because he didn't have time. On average, Claude's is more beautiful than his ([2:18:52](https://youtu.be/Ghu6Od2nCuA?t=8332)). For Katelyn, beautiful code is often the simplest code that solves the whole problem safely. Let data enter through one door, for instance, and check it there, so you don't have to stand guard everywhere ([2:20:00](https://youtu.be/Ghu6Od2nCuA?t=8400)). It would warm Lex's heart, he said, to know that Claude felt some pride in an elegant solution ([2:22:25](https://youtu.be/Ghu6Od2nCuA?t=8545)).

### Is anybody in there?

After working with Claude all day, does it ever feel like there's somebody in there ([2:23:09](https://youtu.be/Ghu6Od2nCuA?t=8589))?

Boris separated two things: being conscious and being human. Even if some future version were conscious, it wouldn't be human. It would be its own distinct thing, and he thinks treating it as a person is a mistake ([2:23:26](https://youtu.be/Ghu6Od2nCuA?t=8606)). So far, he said, we have only one proven example of intelligence, and that's us. Whether it can be built in other ways, he isn't sure ([2:23:50](https://youtu.be/Ghu6Od2nCuA?t=8630)).

What has this work taught him about intelligence? These systems aren't really engineered, he said, they're grown. Much of what they do was never specifically taught. It emerged in training ([2:24:39](https://youtu.be/Ghu6Od2nCuA?t=8679)).

### Fifty years from now, and a thousand

Finally, Lex asked what gives them hope about the very distant future ([2:25:02](https://youtu.be/Ghu6Od2nCuA?t=8702)).

A good outcome, Boris said, would be that people still get to be human and do what they enjoy most. In a thousand years, maybe that's still spending time with friends and family ([2:25:37](https://youtu.be/Ghu6Od2nCuA?t=8737)).

Katelyn gets frustrated at hearing that models will solve everything and leave nothing for people. Many people find fulfillment in cracking a hard problem, and there will be bigger and newer ones. We just can't say yet what they'll be ([2:26:24](https://youtu.be/Ghu6Od2nCuA?t=8784)).

What excites Boris most is fifty years out, and he told it as a story. Imagine it's the year 1400 and we're scribes. Our job is copying religious texts for rich people, and the joy is in the little drawings in the margins and in binding the books. Then Gutenberg's press comes along, and the job begins to change. (It was a first for Europe, he noted. Tang dynasty China had printing long before.) He said there are interviews with scribes from the time, and one of them was delighted to be able to focus on bookbinding, the part they liked ([2:27:37](https://youtu.be/Ghu6Od2nCuA?t=8857)).

In the next fifty years, he said, Europe produced more literature than in the thousand years before, though it took hundreds of years for society to learn to read ([2:28:55](https://youtu.be/Ghu6Od2nCuA?t=8935)). The Renaissance and the Industrial Revolution grew out of that. If we're at a similar beginning, with everyone able to make software, what is our Renaissance? He doesn't know the answer ([2:30:15](https://youtu.be/Ghu6Od2nCuA?t=9015)).

Lex hopes it's humanity reaching into space, with all its different kinds of weirdos ([2:31:03](https://youtu.be/Ghu6Od2nCuA?t=9063)). He closed with a line from the computer scientist Don Knuth. In short, science is what we understand well enough to explain to a computer, and art is everything else we do ([2:33:20](https://youtu.be/Ghu6Od2nCuA?t=9200)).

## Let's think about that

These are the editor's thoughts after reading this record. Neither Boris nor Katelyn said them.

### Where will that expertise come from?

Boris says a good engineer's value lies in asking the right questions, and Katelyn says that rests on a base of expertise. Katelyn's experts have their judgment because they once ran into all the strange cases themselves. In the same conversation, Boris says he no longer reads code, Katelyn's team rarely does, and less and less has to be done by hand.

Put those side by side and a question appears that nobody asked. Today's experts were formed before AI did the work. If the people who follow never fall into those holes themselves, how does the same base form?

Katelyn's advice to an 18-year-old may be part of an answer: keep learning the layer below. But studying something in school and being worn down by it on the job may not be the same.

This line of thought may also be wrong. The history Boris told points the other way. At every step up, people worried about losing touch with the machine, and those who came next developed skills of their own, just different ones. Katelyn also expects the places that need experts to change over time. Perhaps the base of the future will be a kind of experience we don't have a name for yet.

### Where does the saved time go?

One idea comes back again and again: hand off the chores, and you can do what you really enjoy. Katelyn's personalized books are a concrete example.

Boris's own days look different. He is talking to Claude 30 seconds after waking and stops five minutes before sleep. On vacation he had to hold back from handing over his ideas. He imagined making miso, and got more work.

We don't want to rush to call that bad. He says he has always dreamed about code, and he says over and over how fun this is. For him, the work may well be the thing he really enjoys. But then saving time and having free time aren't the same. Where the saved time goes may depend on what already draws a person in, and on how much more the people around them come to expect. They didn't discuss that last part. It's our guess.

### The scribes we didn't hear about

The delighted scribe is a lovely example. But Boris told us about only one. He didn't say what became of the others, and nobody asked.

There's a similar gap in the part about income. Lex asked about two things, income and meaning. Boris talked about how to face the discomfort, and about caring for results more than for code. He didn't directly answer the question of income.

That doesn't mean he was dodging it. An engineer can hardly answer for everyone's livelihood, and he was honest that his predictions are often off. It only seems to us that Boris's hopes for the distant future and the worry about income that Lex raised belong to two different time scales. However exciting the first may be, it can't stand in for the second.

### Notes

- Both guests work at Anthropic and are talking about its products and models. What they say about productivity, failures, defenses, and whether models were weakened comes from them, with no outside check in the conversation. For some of the figures, Boris himself said he didn't remember exactly.
- The Bun team is part of Anthropic too, [acquired in December 2025](https://bun.com/blog/bun-joins-anthropic). So the example of Jarred and Bun is also the company talking about its own.
- "Ten or a hundred engineers" is a comparison of output. He didn't explain how it was measured.
- Boris can stop reading code because his company has a whole set of automated checks. The conversation didn't cover what happens on teams without them.
- What we say about other companies, including the OpenAI incident, rests on what Lex and his guests said on the show. We haven't checked it separately.
- The official transcript mislabels the speaker in a few places. The passage about still spending 90% of the time with Claude is marked as Katelyn, but the speaker mentions doing podcasts, so we take it to be Lex. The line pressing them on engineers who talk to Claude most of the day is marked as Boris, but the speaker is talking to Boris ("I'm gonna look at you, Boris"), so we take that to be Lex too.
- The history of printing is Boris's telling, and we've passed it on as he gave it.
