---
title: How do you learn to use AI when you don't believe in it yet?
people: [Mitchell Hashimoto]
show: The Pragmatic Engineer
date: 2026-02-25
added: 2026-12-26 22:32:11 +0800
length: 1 h 58 min
video: WjckELpzLOU
about: He didn't believe in AI yet, so he made himself do the same work twice until he understood what it could do. Now he tries to keep an AI busy whenever he works, while turning away the careless AI work other people send him.
points:
  Experience: He did his work by hand, then forced himself to get the same quality out of AI, which more than doubled the work
  Feeling: To him, what matters most about AI is that it lets him choose what to think about
  Practice: He turns off desktop notifications from his AI tools and decides for himself when to check on them
  Caution: He advises a company, not yet public, that works on the same version control problems he describes
for: you've tried AI, weren't impressed, and wonder if you're missing something.
open: "Maybe you tried AI and thought it was just okay, while everyone around you kept praising it. Mitchell has been there. He didn't take their word for it, and he didn't walk away either. He chose a slow way to find out. These days he uses AI every day, and there was also a time when other people's careless AI work had him close to the end of his patience. He is frank about both."
ask:
  - If you could hand some things off, what would you want to save your own thinking for?
  - To find out whether AI can do something well, what would you compare its work to?
  - In your work or your life, where is it fine for things to be rough, and where isn't it?
  - When you can't tell how much effort went into something you're given, how do you decide whether to look at it closely?
  - When do you most want nobody and nothing to interrupt you?
---

Mitchell Hashimoto co-founded HashiCorp, whose tools many companies use to manage their cloud systems. Now he works on Ghostty. It's a terminal, an app for controlling a computer by typing commands.

Gergely Orosz hosted this interview, which runs almost two hours. The first half is mostly about building a company, and we cover it in one short section. The second half, about AI, open source, and how he works, we follow all the way through.

## What he went through

### A manual he couldn't understand, and a mouse he couldn't use

He started teaching himself to program at around 12 or 13, and the only way he could learn was from code that other people had published online ([2:20](https://youtu.be/WjckELpzLOU?t=140), [2:43](https://youtu.be/WjckELpzLOU?t=163)). He printed the first chapter or two of the manual for PHP, a language for building websites. It came to 30 or 40 pages, and he read them on his walk to school every day. For weeks they made no sense. Then one day, on that walk, he suddenly understood what the dollar signs were. They stored things, and the things could change. He got to school so excited ([3:16](https://youtu.be/WjckELpzLOU?t=196)).

He had almost nobody to tell. Being into computers was social death back then, he said, and he hid it even from his best friends. It was very lonely. Later he found friends online, some of whom he's still in touch with ([5:07](https://youtu.be/WjckELpzLOU?t=307)).

In college he worked for a company that built websites for clients. His boss there used Linux, had long black hair, didn't use a mouse, and sat in the corner not wanting to talk to anyone. Mitchell was intrigued and kept asking questions. The man turned out to be very nice, and he began setting challenges. For the first, he unplugged Mitchell's mouse and told him he would never use one at work again. How Mitchell coped was up to him. It took about a week, and he got really good with the keyboard ([8:18](https://youtu.be/WjckELpzLOU?t=498)).

### Twelve years of building a company, in brief

At his university, a research project asked him to find a way to start up large numbers of computers automatically. He tried for ten weeks and failed completely, so he wrote down in a notebook which pieces were missing ([10:16](https://youtu.be/WjckELpzLOU?t=616)). He still has that notebook, and some of what's in it became HashiCorp's products ([11:28](https://youtu.be/WjckELpzLOU?t=688)).

For its first four years, the company had no real business ([32:42](https://youtu.be/WjckELpzLOU?t=1962)), and its first commercial product was a total failure ([35:38](https://youtu.be/WjckELpzLOU?t=2138)). One Friday there was a board meeting that didn't go well. Nobody yelled. It was, he said, like when your parents aren't happy with you and don't have to say so. He and his co-founder, Armon, drove back in silence ([37:19](https://youtu.be/WjckELpzLOU?t=2239)).

At the office they stood at a whiteboard and tried an experiment. If nothing had been spent yet, and they were starting today, what would they do differently? When they had written it all out, Armon (he thinks it was Armon) looked at the board and asked why they didn't just do that. That weekend they decided to throw everything else away ([38:43](https://youtu.be/WjckELpzLOU?t=2323)). They expected people to quit. Nobody did. People were buzzing, because at last there was a clear direction ([39:53](https://youtu.be/WjckELpzLOU?t=2393)). Looking back, he said, customers had been telling them in meeting after meeting what they needed, and he had been too blinded to hear it ([41:50](https://youtu.be/WjckELpzLOU?t=2510)).

He was traveling constantly in those years, and he worked out a way to program on planes. Since it was hard to concentrate for hours in the air, he prepared on the ground. He split the work into pieces of no more than 10 to 15 minutes, none needing heavy design, and did them one by one during the flight ([47:04](https://youtu.be/WjckELpzLOU?t=2824)).

We've left out the rest of the company's story: how it raised money, where each product came from, how it was nearly bought by VMware, how it went public, and what it was like to work with the big cloud companies.

### Unconvinced, so he did it twice

He tried Claude Code right when it came out, he said, probably in May 2025. Honestly, he wasn't very impressed ([1:47:57](https://youtu.be/WjckELpzLOU?t=6477)).

By that summer he had seen so much praise for it that he got scared of falling behind on how to use it ([1:48:11](https://youtu.be/WjckELpzLOU?t=6491)). He still didn't believe in it, so he kept doing everything by hand. Then, with the work already finished, he forced himself to figure out how to get the same quality from AI. It was much slower, and more than double the work, because the AI was slow and there was so much back and forth ([1:48:29](https://youtu.be/WjckELpzLOU?t=6509)).

Some things he couldn't get it to do. It just wasn't there yet. But he also found his way to things that helped, the same ones thousands of other people were discovering ([1:48:53](https://youtu.be/WjckELpzLOU?t=6533)):

- If he asked it to plan first and do the work second, the results were much better ([1:49:01](https://youtu.be/WjckELpzLOU?t=6541)).
- If he gave it better tests, so that it could check its own work, the results were much better again ([1:49:09](https://youtu.be/WjckELpzLOU?t=6549)).
- If it made a mistake and he wrote that down in a file of instructions the AI reads, it never made that mistake again, he said ([1:49:21](https://youtu.be/WjckELpzLOU?t=6561)).

## The conversation, start to finish

We've already summed up the first half, about building a company. From here we pick up where the talk turns to open source, and keep to the original order.

### A project that started backward

Open source means publishing your code so that anyone can use it and help improve it. The host said it seemed to be changing a lot with AI, and asked what Mitchell was seeing at Ghostty ([1:06:09](https://youtu.be/WjckELpzLOU?t=3969)).

The most widespread problem right now, he said, is the flood of contributions made with AI. Very little of it is useful, most of it is noise, and it puts the whole system under a lot of stress ([1:06:29](https://youtu.be/WjckELpzLOU?t=3989)). He would come back to this in detail. First, the host asked how Ghostty began.

The usual advice is to find a problem, then pick the best technology to solve it. He did the exact opposite. He picked technologies he wanted to work with, then asked what he could build with them ([1:07:55](https://youtu.be/WjckELpzLOU?t=4075)). After 15 years of thinking about cloud systems, he felt rusty at desktop software, and he had no idea how GPUs, the chips that draw graphics, actually worked ([1:08:28](https://youtu.be/WjckELpzLOU?t=4108)). He had played with some prototypes before he left HashiCorp, and once he left he put in far more time ([1:07:05](https://youtu.be/WjckELpzLOU?t=4025)).

He lived in a terminal and yet understood very little about terminals, so he decided to build one as a toy. Once he dug beneath the surface, everything he had taken for granted turned out to be far more complicated than he'd imagined, and he got sucked in ([1:09:52](https://youtu.be/WjckELpzLOU?t=4192)).

### Faster than anyone can see

The host then asked a question the host called stupid: how hard can a terminal be? Mitchell said he gets asked that a lot, and it isn't a dumb question ([1:10:34](https://youtu.be/WjckELpzLOU?t=4234)). A terminal is like a browser for text, with other programs running inside it that need to show words, colors, and images ([1:11:31](https://youtu.be/WjckELpzLOU?t=4291)). He likes to joke that Ghostty is 30 percent terminal and 70 percent drawing letters ([1:11:56](https://youtu.be/WjckELpzLOU?t=4316)).

We're skipping a more technical stretch about how it's built. But one small thing in it says something about him. Preparing each screen used to take Ghostty about 800 microseconds (a microsecond is a millionth of a second). He spent a lot of time getting that down to about nine. People using it can't tell the difference, and he thought it was awesome anyway. A lot of Ghostty, he said, is just love of the game ([1:16:01](https://youtu.be/WjckELpzLOU?t=4561), [1:17:17](https://youtu.be/WjckELpzLOU?t=4637)).

### He didn't expect AI to mean more terminals

AI tools were arriving around the time he started Ghostty. The host asked how his way of working had changed ([1:17:29](https://youtu.be/WjckELpzLOU?t=4649)).

He started with something he finds funny. Because so many AI tools run in a terminal, people now spend more time in terminals than before. If you had told him that in 2023, he would have said no ([1:17:40](https://youtu.be/WjckELpzLOU?t=4660)). People everywhere were also building small pieces of a terminal into their own products, and doing it badly, so the display would break. So he took the core of Ghostty and made it into a part that anyone can use. He's tired of seeing broken terminals everywhere, he said, so please use this ([1:18:32](https://youtu.be/WjckELpzLOU?t=4712)).

### Not having to spend two hours on something he doesn't want to learn

Then he turned to his own use of AI. For the right kinds of things he's a big fan. He uses it every day and gets a lot of joy from it ([1:19:19](https://youtu.be/WjckELpzLOU?t=4759)).

The most important thing, he said, is that it lets him choose what he wants to think about. He used to feel limited. The next two hours would have to go to something repetitive and annoying that he didn't even want to learn. Now he can spend those two hours on something else. He was also plain about the cost: he isn't building skills in that kind of work ([1:19:33](https://youtu.be/WjckELpzLOU?t=4773)).

While he's working, he tries to have an AI agent, meaning an AI that can carry out tasks on its own, doing something at all times. If he's writing code, it's planning. If it's writing code, he's reviewing. He doesn't leave it running while he sleeps. A lot of people go that far, he said, and he doesn't ([1:20:15](https://youtu.be/WjckELpzLOU?t=4815)).

Usually he runs two at most. Someone has to clean up after agents, that someone is him, and he doesn't find it much fun ([1:20:43](https://youtu.be/WjckELpzLOU?t=4843)). When a task is harder and he isn't confident they'll manage it, he gives the same task to two different AIs and has them compete ([1:21:00](https://youtu.be/WjckELpzLOU?t=4860)). Or one writes code while another does research. For research, he absolutely loves them ([1:21:11](https://youtu.be/WjckELpzLOU?t=4871)).

### Does he read the code it writes? It depends

The host asked whether he always reviews the code AI writes ([1:21:21](https://youtu.be/WjckELpzLOU?t=4881)).

It depends on what it's for, he said. Everything that goes into Ghostty, he reviews. But he also set up a wedding website for someone in his family, and there he didn't care at all what the code looked like. It displayed properly in the three browsers he tried and on his phone. It didn't connect to anything else or have access to any secrets, and it would only be online for two months. So, ship it ([1:21:39](https://youtu.be/WjckELpzLOU?t=4899)).

### Effort for effort

Ghostty's rules on AI have changed several times. About a year earlier, he had started asking people to say whether they'd used it. Some asked why it should matter how code was made, which he called a very fair question. It matters to him because it tells him how much effort he should put into fixing it ([1:22:20](https://youtu.be/WjckELpzLOU?t=4940)).

> "If you put in hours, I'm going to put in hours back"

But if someone spent a few minutes and tossed it over without ever reading it, he should be able to look at it for a few minutes, say "No, thank you," and close it ([1:22:53](https://youtu.be/WjckELpzLOU?t=4973)).

Bad code in itself isn't the issue. Open source has always received bad code. The difference is that it used to come from people who were genuinely trying their best and had worked hard just to get that far. If they were beginners, or new to the project, he would review their work carefully and try to teach them ([1:23:09](https://youtu.be/WjckELpzLOU?t=4989)).

### Close to his limit

Asking people to disclose their use of AI worked decently well. The trouble was the sheer number of low-quality AI contributions ([1:23:37](https://youtu.be/WjckELpzLOU?t=5017)).

He noticed a turning point. At some point, AI tools went beyond writing code and began submitting the proposed changes themselves ([1:24:23](https://youtu.be/WjckELpzLOU?t=5063)). Even when people hid it, he could tell. Claude, for example, would open an empty draft, fill in the description, then submit it properly, all within a minute or two. Maybe one human a year used to do it that way. Now it was three times a day ([1:24:36](https://youtu.be/WjckELpzLOU?t=5076)). He wishes these tools would stop submitting changes for a while, because he thinks that's where a lot of the friction comes from ([1:25:15](https://youtu.be/WjckELpzLOU?t=5115)).

The host brought up something he had said recently, that he'd thought about closing the door to contributions altogether. He was "crashing out in that moment," he said, and there was laughter. But he admitted that he had kind of meant it ([1:25:28](https://youtu.be/WjckELpzLOU?t=5128)).

The rule that followed was that changes written by AI were allowed only for features already agreed on. Two or three a day still arrived out of nowhere, and he closed them without reading them. Was the code any good? He has no idea and doesn't care, he said, because he doesn't have time ([1:25:36](https://youtu.be/WjckELpzLOU?t=5136)).

### Someone has to vouch for you

When this was recorded, he was about to change the rule again. With or without AI, nobody would be able to propose a change until someone in the community had vouched for them ([1:26:11](https://youtu.be/WjckELpzLOU?t=5171)). Critics had said it shouldn't matter where code comes from. Well, now it wouldn't. All that would matter is whether someone vouched for you.

If you behave badly, you're blocked for good, and so are the person who vouched for you and everyone else that person ever brought in ([1:26:44](https://youtu.be/WjckELpzLOU?t=5204)). The idea comes from a site called Lobsters, and the point is that you put your own reputation on the line for someone else. He added that he's a reasonable person. If someone does behave badly, he'll take it that he, another maintainer, or someone in the community made a mistake in letting them in. If that person gets in touch and seems reasonable and apologetic, he'll give them another chance. He isn't going to hold a trial ([1:26:52](https://youtu.be/WjckELpzLOU?t=5212)).

Another inspiration was a project called Pi. It's a bit ironic, he said, since Pi is itself an AI tool, but the people behind it care a lot about code quality and have a similar system ([1:27:28](https://youtu.be/WjckELpzLOU?t=5248)). Ghostty would add one thing: besides vouching for people, you could mark someone as a bad actor, and they couldn't even try to contribute again. Just the day before, a contribution had been closed for breaking the rules, and about ten minutes later the same person sent it in again. The problem, he said, is that this just wastes time ([1:27:59](https://youtu.be/WjckELpzLOU?t=5279)).

### Trust used to be the default

The host said it feels as though most of open source will have to change because of AI. He thinks so too, in a lot of ways. One extreme version of the argument is that if agents get good enough, you can build anything yourself and won't need open source. He called that one of the extremes and didn't go into it ([1:28:29](https://youtu.be/WjckELpzLOU?t=5309)).

His attention was on the problem at hand. It used to take real effort to submit a change, and that natural barrier was enough. AI has removed it ([1:29:06](https://youtu.be/WjckELpzLOU?t=5346)). He likes how Pi puts it: AI makes it trivial to create contributions that look plausible but are incorrect and low in quality ([1:29:19](https://youtu.be/WjckELpzLOU?t=5359)).

In his view, open source has always run on trust. Before, you were trusted by default. Now the default is no, until someone gives you their trust ([1:29:57](https://youtu.be/WjckELpzLOU?t=5397)).

### Accepting a change is the easy part

The host wondered whether more people would simply make their own copy of a project and change that, which is called forking. "I hope so," he said, twice ([1:30:05](https://youtu.be/WjckELpzLOU?t=5405)).

For him, this has nothing to do with AI. He has argued for it publicly for the past few years. Some contributors feel that because their change is clean and valuable, the project ought to accept it. When the answer is no, people get angry, even if the change really was perfect ([1:30:26](https://youtu.be/WjckELpzLOU?t=5426)).

But pressing the merge button, which accepts a change into the project, is the easiest step, he said. The hard part is the years that follow: fixing its bugs, fitting it into your plans, looking after the people who use it. Once a feature is in, it's very hard to take out. And the core right that open source gives you is the right to fork, and to maintain your own version ([1:31:11](https://youtu.be/WjckELpzLOU?t=5471)).

### Five years ago, nobody would have asked whether Git would last

The host had seen a rumor that big tech companies were rethinking how they store their code, because AI was producing so much of it. What's wrong with Git, the tool programmers use to track and combine changes to code ([1:31:49](https://youtu.be/WjckELpzLOU?t=5509))?

He gave several answers:

- Git is relatively bad at very large projects, because you pretty much have to download the whole thing. There are add-ons that help, but Git itself can't really do it ([1:32:04](https://youtu.be/WjckELpzLOU?t=5524)).
- When many people change the same code, their changes have to wait in line to be merged. At a human scale, waiting in line works. With ten times as many changes, which he called a conservative guess, the line gets very long. If you believe the hype and make it 100 or 1,000 times, it can't work at all ([1:32:41](https://youtu.be/WjckELpzLOU?t=5561)).
- People mostly share only what succeeded. When an experiment turns out to be wrong, it stays on their own computer, where nobody else sees it. He thinks those failures are fairly important too, though not as important as the successes ([1:33:17](https://youtu.be/WjckELpzLOU?t=5597)).

He compared it to Gmail. People used to have to keep deleting email. Then Gmail gave everyone so much space that they could stop. He thinks code should get to the same place, where you keep everything and use better tools to find what you need ([1:33:47](https://youtu.be/WjckELpzLOU?t=5627)).

At this point he mentioned that he advises a company, one that hasn't gone public about what it does yet, working on this problem. The ones struggling most, he said, are companies that have gone all in on agents. So many changes are landing that each time you try to add yours, someone else's has got there first ([1:34:21](https://youtu.be/WjckELpzLOU?t=5661)).

So will Git still be around in a few years? Who knows, he said. What interests him is that for the first time in 12 to 15 years, someone can ask that without laughing. Five years ago it would have sounded crazy ([1:35:09](https://youtu.be/WjckELpzLOU?t=5709)).

The host thought the instructions people give to AI should be saved as well. If what arrives is just a pile of AI-generated code, the host said, the proposed change itself is meaningless ([1:35:40](https://youtu.be/WjckELpzLOU?t=5740)). Mitchell said that Git and GitHub in their current form don't work with the way agents operate. Change will happen, though he isn't sure where, and he isn't trying to make it happen himself ([1:35:45](https://youtu.be/WjckELpzLOU?t=5745)).

### Everything could change

What other habits, stable for 10 or 20 years, might change ([1:36:10](https://youtu.be/WjckELpzLOU?t=5770))?

He has worked for about 20 years, he said, and this is the first time so much has been open to change at once. He's an optimist, so he finds it exciting and a lot of fun ([1:36:30](https://youtu.be/WjckELpzLOU?t=5790)). Take editors, the programs people write code in. Once you'd picked one, you hardly ever switched. In the past few years, people have been jumping from one to another ([1:36:54](https://youtu.be/WjckELpzLOU?t=5814)).

Testing has to change as well. It used to be enough to check a few cases, because a person had also thought the problem through. But AI heads straight for its goal. If no document or test says that something else has to keep working, it will break that thing on the way ([1:37:19](https://youtu.be/WjckELpzLOU?t=5839)).

So he set himself a goal for the year: to spend more time on what he likes to call "harness engineering." Whenever AI does something wrong, he tries to build a tool that would have prevented it or steered it back ([1:38:09](https://youtu.be/WjckELpzLOU?t=5889)). But with many more tests, today's systems for checking code automatically don't have the computing power. He isn't sure how that will change, only that it will ([1:38:39](https://youtu.be/WjckELpzLOU?t=5919)).

One thing he hadn't seen coming. Agents need a great many sealed-off computer environments to work in, and the numbers surprised even him, after all his years in cloud systems. The products he built, and others like them, will be put under real strain. Fun problems, he called them ([1:39:02](https://youtu.be/WjckELpzLOU?t=5942)).

### The best engineers are hard to find online

The host moved on to hiring. Mitchell had once said that some of the best engineers he'd hired had really boring backgrounds ([1:39:56](https://youtu.be/WjckELpzLOU?t=5996)).

He stands by it. Most of the best engineers he can remember are very private. They aren't hiding. They just don't care about being public. They don't have social media profiles, and very often they work nine to five, go home to their families, and don't program at night. But while they're at work they are completely focused, and they're very skilled ([1:40:22](https://youtu.be/WjckELpzLOU?t=6022)). So when he sees a résumé with no public work and a list of companies he's never heard of, he gets interested. This person might know something deep ([1:40:53](https://youtu.be/WjckELpzLOU?t=6053)).

The irony, he said, is that he spends a lot of time on social media, and these engineers are better than he is ([1:41:25](https://youtu.be/WjckELpzLOU?t=6085)). Time spent there is taken from something else, and getting your concentration back takes time too. If you glance at it while you wait for the computer to build your code, you've already given up some thinking ([1:41:30](https://youtu.be/WjckELpzLOU?t=6090)).

His own thinking time comes at night. With the lights off and his wife asleep, he lies in bed writing code in his head, going over products, working on the words for a website. The night before the recording, he went to bed at 9:30. It didn't feel like long, but when he looked, it was 12:30. All that time he'd been thinking about the vouching system, and how it might work or might not ([1:42:17](https://youtu.be/WjckELpzLOU?t=6137)). He enjoys competing, and feels he can take on anyone when it comes to building products, because he believes he'll spend more time thinking about the problem than they will ([1:43:01](https://youtu.be/WjckELpzLOU?t=6181)).

All this led him to think that the best engineers are probably the ones who switch their attention the least ([1:43:20](https://youtu.be/WjckELpzLOU?t=6200)).

### Knowing AI, and where it stops being useful

Would AI change that? How would he hire now ([1:43:33](https://youtu.be/WjckELpzLOU?t=6213))?

He would definitely require people to be competent with AI tools, he said. They don't have to use them for everything. What matters is understanding the edges, when the tools are useful and when they aren't. But if you ignore them completely, he said, some of what you do will turn out worse than it could have ([1:43:48](https://youtu.be/WjckELpzLOU?t=6228)).

His example was trying out an idea. To see whether something works, he would much rather have a person spend a day letting AI throw something together than spend a week building it by hand. It will be thrown away regardless. This is why he finds the subject so nuanced. He gets worked up about sloppy contributions to open source because sloppy work has its time and place, and that isn't it ([1:44:10](https://youtu.be/WjckELpzLOU?t=6250)).

He would also want everyone to have an agent running all the time, though not necessarily writing code. He said first that he didn't know whether this was the right thing to do ([1:44:54](https://youtu.be/WjckELpzLOU?t=6294)).

His own habit is to spend 30 minutes at the boundaries of his day, such as after waking up, before he stops work, or before he leaves the house, asking what slow job his agent could do next. During the hour's drive to this recording, he had AI looking for software libraries that met certain conditions. It finished long before he arrived ([1:45:17](https://youtu.be/WjckELpzLOU?t=6317)).

Before leaving, he'd also had AI look through his work on the vouching system for unusual cases he might have missed. He'd think about that himself as well. With another two hours, he said, he wouldn't have needed the agent and would have done it himself. But he didn't have two hours ([1:45:55](https://youtu.be/WjckELpzLOU?t=6355)).

### He decides when to interrupt it

Does that get in the way of his own thinking? The host guessed that it didn't ([1:46:21](https://youtu.be/WjckELpzLOU?t=6381)).

He has turned off desktop notifications from these tools, he said. He thinks such notifications are, for the most part, a mistake ([1:46:36](https://youtu.be/WjckELpzLOU?t=6396)).

> "I choose when I interrupt the agent ... it doesn't get to interrupt me"

He now tries to separate tasks that need thinking from tasks that don't, and to hand off the second kind. He admitted that doing the ones that don't need thinking can feel productive, as if he'd got a lot done that day ([1:47:00](https://youtu.be/WjckELpzLOU?t=6420)).

Some people say AI makes you think less. If you use the tools wrong, he said, you do. You start an agent, then go and watch YouTube or scroll through social media. But if you treat it as a way to choose what you think about, he doesn't believe you have to give up any thinking. The problem, he added, is that most people probably won't use it that way ([1:47:22](https://youtu.be/WjckELpzLOU?t=6442)).

### After only an hour

The host asked what had changed his mind. Was it that the models got better? Mitchell couldn't remember which model he'd been using, and went on to tell the story of doing everything twice ([1:47:50](https://youtu.be/WjckELpzLOU?t=6470)).

Afterward he mentioned some livestreams he'd watched, in which people who are more or less against AI try it out. To him they looked like people swinging a hammer and missing by a mile. It's as if someone used Git for an hour and decided it didn't make them more productive. It takes much longer than that to get good at it. You put in the effort, and the rewards come later ([1:49:36](https://youtu.be/WjckELpzLOU?t=6576)).

And his first advice for someone who hasn't warmed to it? Take work you've done and reproduce it with an agent. If you really don't want AI writing code, reproduce the research part. You don't have to accept what he called the propaganda that it must replace you. You can just find some corners of your work and hand those over ([1:50:06](https://youtu.be/WjckELpzLOU?t=6606)).

### Others say five years, he says ten

People often write to ask him how to succeed as a founder. He always warns them that they're asking a survivor, and that what survivors say is skewed by having survived ([1:51:08](https://youtu.be/WjckELpzLOU?t=6668)).

His most general advice is that a startup takes much longer than you think. A lot of people say five years. He says to imagine ten. That takes a certain amount of ego, enough to believe you'll do it better than anyone else, but not so much that you can't see change coming. Many people have cool ideas and burn out fairly quickly ([1:51:38](https://youtu.be/WjckELpzLOU?t=6698)).

### Being able to try more isn't the same as getting more done

What are startups doing differently now? AI startups, he said, are under more pressure to go fast than any startups he has ever seen, and they're being pushed to prove themselves quickly. He said he doesn't advise any AI startups, but he has talked to some, and even as an advisor it feels like too much pressure to him ([1:52:32](https://youtu.be/WjckELpzLOU?t=6752)).

And what about engineers? If they can now produce so much more, are they being pushed to do a bit of everything ([1:53:20](https://youtu.be/WjckELpzLOU?t=6800))?

He hesitated to call it more productive. What he sees is an expectation that engineers can do more, which isn't necessarily the same. One person should now be able to build a full demo that used to take a team, and to handle vaguer tasks. There's far more room to experiment ([1:53:39](https://youtu.be/WjckELpzLOU?t=6819)).

Turning something into a finished product people can rely on, though, feels to him much as it always has. A lot of companies are following the AI companies in shipping whatever they have, and he finds that a little scary ([1:54:18](https://youtu.be/WjckELpzLOU?t=6858)). The host added that companies see Anthropic build a product in ten days and panic. He didn't take that up. Another big change, he said, is in raising money. Founders used to say they needed funding to build a prototype. Now the answer is, show me the prototype. For some kinds of hard technology, that still isn't possible ([1:54:35](https://youtu.be/WjckELpzLOU?t=6875)).

At the end they talked about rest. He's introverted, he said, and what restores him most is quiet time alone. When things aren't working, he closes his laptop and takes a walk outside ([1:55:02](https://youtu.be/WjckELpzLOU?t=6902)). Apart from the news, he reads almost nothing but fiction. The latest was a novel about a woman who trades her soul to live forever, at the cost that people forget her as soon as they walk out of the room ([1:55:55](https://youtu.be/WjckELpzLOU?t=6955)).

In closing, the host picked out the part of the conversation that had stuck most, Mitchell's own rule: always have an agent doing something, but be the one who decides when to look ([1:57:34](https://youtu.be/WjckELpzLOU?t=7054)).

## Let's think about that

These are the editor's thoughts after reading the record of this interview. Mitchell didn't say them.

### What did the slow part give him?

Doing your work twice sounds like a bad bargain. But we think it may have given him something that's hard to get any other way, a ruler. He had his own finished version in hand. Whatever the AI produced, he could hold it up against that and see.

It reminds us a little of his early years. The manual that made no sense for weeks, the keyboard he had to relearn when the mouse was gone: both times he was stuck for a while before it came. That connection is ours. He didn't make it.

There are places where this idea may not hold. He has about 20 years of experience, so he was able to make that ruler. If you can't do something yet yourself, you have no version to compare. AI may have been improving over those months too, and when the host asked whether better models were the reason, he didn't give a clear answer. So we can't tell how much was him learning and how much was the tool getting better.

### Both are rough work. Is the difference whose time it takes?

Rough AI contributions make him angry, and yet he's happy for people to have AI throw together an experiment. The difference, he says, is the time and place.

Thinking a little further, maybe there's another way to put it: who has to spend time looking? When you make something to try out and then throw away, the time is your own. When you send it to someone else's project, another person has to spend time working out whether it's right. Writing used to take effort and reviewing took effort, and the two sides were roughly in balance. AI made the first half cheap. It didn't do the same for the second.

We shouldn't push this too far. Inside a company, someone still has to look at the experiment, and that takes a colleague's time too.

### How does a newcomer earn the first bit of trust?

At first, he went by effort: he would match whatever you put in. As effort got harder to see, he turned to trust, and to whether somebody would vouch for you.

Those aren't quite the same thing. Think of the beginners he used to teach, whose code was bad but who had tried hard. Under the new system, whom would they need to know before sending in their first change? The interview doesn't get to that.

The answer may be simple. Perhaps they spend some time talking with the community, and someone is glad to vouch for them. Or perhaps some will turn back at the door. The system hadn't started when this was recorded, and he had been awake the night before thinking about how it might not work. We can't settle it for him.

### How do you know which tasks don't need thinking?

He splits his work into tasks that need thinking and tasks that don't, and hands off the second kind. To do that, you already have to be able to tell them apart.

For him, repetitive chores are just chores. For someone starting out, the same chore might be the chance to finally understand something, like those 30 or 40 printed pages. He says himself that he isn't building skills in what he hands off. Which skills are fine to skip probably differs from person to person, and for the same person at different times.

One more thing. He says the best engineers switch their attention least, and he also wants an agent running at all times. Turning off notifications may be how he makes room for both. Whether spending 30 minutes at the boundaries of the day lining up work for an agent is another kind of switching, nobody asked him.

### Notes

- The company he advises works on version control for the age of agents, which bears directly on what he says about Git. He didn't name it. Later he said that he doesn't advise any AI startups, and he didn't explain how the two statements fit together. Perhaps he doesn't count that company as an AI startup, but that is our guess.
- Ghostty is his own project, and so is the vouching system. The rules he describes are only as they stood when this was recorded.
- We worked from YouTube's automatic captions and checked misheard words against a third-party transcript. We didn't have an official one. The captions don't name the speakers, so we judged from context.
- This piece relies on this one interview. We haven't compared it with what he has said elsewhere.
