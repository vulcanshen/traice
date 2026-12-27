---
title: AI can do your thinking. Can it do your understanding?
people: [Andrej Karpathy]
show: Sequoia Capital
date: 2026-04-29
added: 2026-12-26 10:00:00 +0800
length: 30 min
video: 96jN2OCOfLs
about: In October 2025 he said that if he can't build something, he doesn't understand it. Two months later he hardly ever had to correct the AI's code. So where does understanding come from?
points:
  Experience: In October 2025 he said AI wasn't much help on his own project. By December he couldn't remember the last time he had corrected it
  Idea: He keeps returning to one line, that you can outsource your thinking but not your understanding. Without understanding, it's hard to direct AI well
  Practice: To really learn something, build it yourself, then try explaining it to someone else
  Caution: In May 2026, after this conversation, he joined Anthropic, the company that makes Claude
for: you worry that the more you use AI, the less you understand.
open: "Think of the last thing AI finished for you. Could you explain to someone else how it was done? Karpathy is very good at using AI, and this question still stays on his mind. Here we put things he said in several places over the course of a year side by side, to see how he got here."
ask:
  - When AI is cheap and easy to get, what is still worth your time to learn deeply?
  - As AI does more, which of your own abilities do you think will matter more?
  - In your work or your life, which details can you safely forget, and which ideas do you have to understand?
  - How can you tell that you really understand something, and don't just feel that you do?
---

Andrej Karpathy co-founded OpenAI and once led self-driving work at Tesla. He also coined "vibe coding," the practice of building software by telling AI what you want and going with the flow.

This piece centers on his April 2026 conversation at Sequoia Capital. We read it alongside two earlier records: [a post he wrote](https://karpathy.bearblog.dev/vibe-coding-menugen/) in April 2025, and [an interview with Dwarkesh Patel](https://www.dwarkesh.com/p/andrej-karpathy) from October 2025. For the part about "ghosts," we also used an essay of his.

## What he went through

### An app he didn't understand himself

In April 2025 he wrote about MenuGen, an app he had made that turns a photo of a restaurant menu into pictures of the dishes. He had almost no experience building for the web, and AI wrote all of the code. When it was done, he was frank about it:

> "I basically don’t really know how MenuGen works in the conventional sense that I am used to."

Even so, he caught a mistake. The app sold credits, and the code AI had written matched each payment to an account by email address. But people may pay with one email and sign in with another, and then the credits they bought might never reach them ([his post](https://karpathy.bearblog.dev/vibe-coding-menugen/)). A year later he was still using this example to show why people need to stay in charge ([20:09](https://youtu.be/96jN2OCOfLs?t=1209)).

### A different project, and AI wasn't much help

In the October 2025 interview, he talked about nanochat, a project he had spent just over a month on: about 8,000 lines of code that show, from start to finish, how to build a small ChatGPT. This time he wrote most of it himself and used AI mainly to complete lines he had already started typing ([30:43](https://youtu.be/lXUZvyajciY?t=1843)).

He did try handing work over. The AI kept misreading the way he had written things ([32:20](https://youtu.be/lXUZvyajciY?t=1940)) and kept adding code he didn't need ([33:08](https://youtu.be/lXUZvyajciY?t=1988)). He felt the industry was making too big a jump and pretending the results were amazing when they weren't. "It's slop," he said. Yet almost in the same breath he called the models themselves amazing, while saying they still need a lot of work ([37:14](https://youtu.be/lXUZvyajciY?t=2234)).

There were two places where he let AI do more. One was the code that generates a report, which he didn't consider critical. The other was a part he rewrote in Rust, a programming language he was fairly new to. He felt safer there because he had a Python version he fully understood, and tests to check the result against ([34:08](https://youtu.be/lXUZvyajciY?t=2048)).

### By December, he hardly had to correct it

The April 2026 conversation opens with something he had said a few months before: that he had never felt more behind as a programmer. Was that feeling exhilarating or unsettling? A mixture of both, he said ([1:00](https://youtu.be/96jN2OCOfLs?t=60)).

Then he described December 2025. He was on a break and had more time. The code the AI gave him came out fine. He asked for more, and that came out fine too. Eventually he couldn't remember the last time he had corrected it ([1:20](https://youtu.be/96jN2OCOfLs?t=80)).

That doesn't mean he was fully satisfied. In the same conversation he said that when he actually looks at the code, he sometimes gets "a little bit of a heart attack." It's bloated and full of copy and paste. It works, but it's gross. And when he wanted to strip a program for training AI down to its simplest form, the models just couldn't do it ([22:42](https://youtu.be/96jN2OCOfLs?t=1362)).

## The conversation, start to finish

The April 2026 conversation ran about thirty minutes. Stephanie Zhan of Sequoia Capital hosted it, with many founders in the audience. We've already covered the opening, about feeling behind and what changed in December. He added one more thing there: many people still picture AI as the ChatGPT they tried last year, and as of December they really need to look again ([1:53](https://youtu.be/96jN2OCOfLs?t=113)). He had been coding all the time, and his folder of side projects was full to bursting ([2:15](https://youtu.be/96jN2OCOfLs?t=135)).

Here is the rest, in the order it happened.

### Three ways to write software

The host asked: you often describe large language models as a new kind of computer. If a team truly believed that, what would it do differently?

He sorts software into three generations. In the first, people write the code line by line. In the second, people prepare data, and a neural network (a program that finds patterns on its own from a great many examples) learns what to do. In the third, people talk to the model in plain words. What you say, and what you give it to look at, decides what it does ([2:50](https://youtu.be/96jN2OCOfLs?t=170)).

A tool called OpenClaw brought the difference home for him. Installing software usually takes a script, and a script that has to cope with every kind of computer keeps growing longer and more complicated. The installation instructions for OpenClaw, an AI agent, were just a block of text to copy and hand to your own AI. The AI looks at your computer and fixes problems as it goes ([3:44](https://youtu.be/96jN2OCOfLs?t=224)).

### Some apps may not need to exist

Then he came to MenuGen. In restaurants, the menu usually has no pictures, and he has no idea what a third to a half of the dishes are ([4:59](https://youtu.be/96jN2OCOfLs?t=299)). So he built the app. You upload a photo, and it reads the names of the dishes, generates a picture for each, and lays them all out on a page.

Later he saw another way to do it. You give the photo of the menu to an AI and ask it to draw the dishes right onto it. What comes back is the same photo he took, now with pictures in it ([5:41](https://youtu.be/96jN2OCOfLs?t=341)). It "blew my mind," he said. Seen this way, his whole app was unnecessary. It shouldn't exist ([5:59](https://youtu.be/96jN2OCOfLs?t=359)).

In fact, the thought had come to him much earlier. At the end of that post a year before, he had already asked whether MenuGen could be just a prompt ([his post](https://karpathy.bearblog.dev/vibe-coding-menugen/)).

What he took from this is that AI isn't only a way to do old things faster. Some things simply weren't possible before ([6:33](https://youtu.be/96jN2OCOfLs?t=393)). You can hand AI a pile of documents, for example, and have it rework them into a wiki for yourself or your company. No earlier kind of program could do that, he said. He finds this side of it almost more exciting ([7:34](https://youtu.be/96jN2OCOfLs?t=454)).

### If this keeps going, what does a computer become?

The host tried another angle. In the '90s people built websites, and in the 2010s they built mobile apps. What is the 2026 version of that, something mostly unbuilt today that will seem obvious in hindsight ([7:50](https://youtu.be/96jN2OCOfLs?t=470))?

He didn't name a product. Instead he followed the menu example further. In the early days, he said, it wasn't obvious whether computers should be like calculators, which follow rules step by step, or like neural nets, which learn from examples. We took the calculator path ([8:44](https://youtu.be/96jN2OCOfLs?t=524)). He can imagine that flipping one day, with neural nets doing most of the work and conventional computers helping on the side, and even the screen in front of you generated on the spot.

He admitted that this sounds very strange. He expects we'd get there piece by piece, and how it would unfold is still to be determined ([9:33](https://youtu.be/96jN2OCOfLs?t=573)).

### Why it's brilliant one moment and baffling the next

The host asked which kinds of work will move faster than people expect, and which jobs people think are safe but aren't ([9:53](https://youtu.be/96jN2OCOfLs?t=593)).

He didn't name any jobs. He explained the principle. Conventional computers can automate what you can spell out. Today's AI can easily automate what you can **verify**. In training, right answers earn rewards, so the model can practice over and over, and that is how it became so strong at math and code ([10:09](https://youtu.be/96jN2OCOfLs?t=609)). What the AI companies care about matters too: they put more work into areas with more economic value ([11:01](https://youtu.be/96jN2OCOfLs?t=661)).

One thing, he said, was still a big mystery: how the same model can be so good and so bad. Take this question. The car wash is 50 meters away and you want to wash your car. Should you drive or walk? The best models of the time told you to walk, because it's so close. But how do you wash a car you've left at home? The same model can restructure 100,000 lines of code and find security holes nobody knew about. "This is insane," he said ([11:29](https://youtu.be/96jN2OCOfLs?t=689)).

As long as its abilities are this uneven, he said, people need to stay in the loop a little, treat it as a tool, and keep in touch with what it's doing ([12:06](https://youtu.be/96jN2OCOfLs?t=726)).

He gave chess as another example. GPT-4 played far better than the model before it, and many people assumed it had simply become smarter overall. But he recalled seeing online, in what he thought was public information, that a huge amount of chess data had gone into its training ([12:30](https://youtu.be/96jN2OCOfLs?t=750)). So we are, he said, slightly at the mercy of whatever these companies decide to put in ([13:02](https://youtu.be/96jN2OCOfLs?t=782)).

What you end up with comes with no manual. You have to try it to learn where it works and where it doesn't ([13:08](https://youtu.be/96jN2OCOfLs?t=788)). If your task falls inside what it's good at, you fly. If it doesn't, you'll struggle, and you may have to do some training of your own ([13:21](https://youtu.be/96jN2OCOfLs?t=801)).

### What AI still can't reach

On behalf of the founders in the room, the host asked: if the big companies are already racing ahead in the most obvious areas, what's left? He said that if answers in your field can be verified, and you can create the exercises AI needs to practice on, you may be able to train a model further yourself, even if the big companies aren't focused on it ([14:01](https://youtu.be/96jN2OCOfLs?t=841)). At that point he mentioned that he had one very valuable area in mind, didn't want to give it away on stage, and apologized for being vague ([14:55](https://youtu.be/96jN2OCOfLs?t=895)).

What about the reverse? What looks automatable but is really still far off? Almost everything can be made verifiable to some extent, he said, and some things are just harder than others. Even for writing, you could imagine a panel of AI judges ([15:14](https://youtu.be/96jN2OCOfLs?t=914)). So in the end, what can be automated? "Everything," he said, and there was laughter ([15:43](https://youtu.be/96jN2OCOfLs?t=943)).

### Letting anyone build, and building like a professional

He had come up with "vibe coding" the year before. Now he set it apart from something else:

- **Vibe coding** raises the floor, so that anyone can make software. He thinks that's amazing ([15:58](https://youtu.be/96jN2OCOfLs?t=958)).
- **Agentic engineering**, or engineering with AI agents, means keeping the quality that professional software had before. You can go faster, but that's no excuse for security holes, and you are still responsible for your software ([16:06](https://youtu.be/96jN2OCOfLs?t=966)).

People used to talk about the "10x engineer," someone who does the work of ten. Among people who are very good at working with AI, he sees a gap much wider than that ([17:01](https://youtu.be/96jN2OCOfLs?t=1021)).

How do you spot them? Engineers have always tuned the programs they write code in until they felt right, he said, and it's the same now: you invest in your tools and your setup ([17:56](https://youtu.be/96jN2OCOfLs?t=1076)).

But most companies he sees haven't changed how they hire ([18:37](https://youtu.be/96jN2OCOfLs?t=1117)). If you're still handing out puzzles, that's the old way. He would ask a candidate for a big project, such as a Twitter for AI agents, and have them make it really good and really secure. Then he'd send ten AI agents to try to break it, and see whether it holds ([18:53](https://youtu.be/96jN2OCOfLs?t=1133)).

### As AI does more, which human skills matter more?

That was the host's next question ([19:31](https://youtu.be/96jN2OCOfLs?t=1171)). AI today is like an intern, he said, and people still have to be in charge of the aesthetics, the judgment, the taste, and a bit of oversight ([19:45](https://youtu.be/96jN2OCOfLs?t=1185)).

This is where he brought up the payment mistake. Why would you use email addresses to match up the money? It's such a weird thing to do, he said. So he thinks people should work with AI to write a very detailed spec, look after the big picture themselves, and leave the details underneath to the AI ([20:30](https://youtu.be/96jN2OCOfLs?t=1230)).

Which details can you let go? He no longer remembers the exact commands in many programming libraries, and doesn't feel he has to, because AI has such good recall. But you still need to know how the data is stored underneath, and when you'd be making needless copies of it and slowing things down ([21:16](https://youtu.be/96jN2OCOfLs?t=1276)).

The host pressed on: could taste and judgment come to matter less as well ([22:15](https://youtu.be/96jN2OCOfLs?t=1335))? He said he hopes AI improves. It may be weak here, he said, because nothing in its training rewards good-looking code, or not well enough. The "heart attack" we mentioned earlier was part of this answer. Getting AI to simplify code further, he said, was like pulling teeth ([22:58](https://youtu.be/96jN2OCOfLs?t=1378)). So for now these things are still up to people. But he sees no fundamental reason why AI couldn't do them. The companies just haven't got to it yet ([23:26](https://youtu.be/96jN2OCOfLs?t=1406)).

### Ghosts, not animals

The host brought up an essay of his, which says that we aren't building animals, we are summoning ghosts ([23:31](https://youtu.be/96jN2OCOfLs?t=1411)).

In the essay, he explains that much of what an animal can do comes from evolution. A baby zebra can run after its mother within a few dozen minutes of being born. AI is different. It is distilled from the documents people have left behind, a kind of imperfect replica of us, which is why he calls it a ghost. He leaves the future open: these ghosts might become more like animals over time, or they might drift further away and still be incredibly useful. When someone told him that ghosts are scary, he said not necessarily, and pointed to Casper, his childhood favorite ([his essay](https://karpathy.bearblog.dev/animals-vs-ghosts/)).

Why think about this at all? He said he's trying to wrap his head around what these things are. The better you know what they are and aren't, the better you'll be at using them ([24:12](https://youtu.be/96jN2OCOfLs?t=1452)). Yelling at them, for instance, won't make them work better or worse ([24:39](https://youtu.be/96jN2OCOfLs?t=1479)).

He also said he wasn't sure the idea has any real power, and that it may be a little bit of philosophizing ([24:29](https://youtu.be/96jN2OCOfLs?t=1469)). He doesn't have five obvious tips to offer. It's more of an attitude: stay suspicious of what AI does, and figure it out over time ([25:11](https://youtu.be/96jN2OCOfLs?t=1511)).

### When the user is no longer a person

The host asked what the world looks like when everyone's AI has real permissions and acts on their behalf ([25:27](https://youtu.be/96jN2OCOfLs?t=1527)).

He began with his favorite pet peeve: documentation is still written for people. Why, he asked, are people still telling him what to do? He doesn't want to do anything. He just wants to know what to paste into his AI. Being told to go to some web address gets to him every time, and there was laughter as he said so ([25:51](https://youtu.be/96jN2OCOfLs?t=1551)).

He hopes things will be designed for AI first. That means breaking work into two kinds of parts, those that sense the world and those that act on it, and describing them in a way AI can read ([26:13](https://youtu.be/96jN2OCOfLs?t=1573)).

With MenuGen, too, the hardest part wasn't the code. It was putting the app online. He had to go back and forth between the settings pages of several services and string them all together, and it was "just so annoying" ([26:47](https://youtu.be/96jN2OCOfLs?t=1607)). He'd like to be able to say "build MenuGen" one day and have it appear on the internet without his touching anything. That, he thinks, would be a good test of whether our tools are ready for AI to use ([27:09](https://youtu.be/96jN2OCOfLs?t=1629)).

Beyond that, he sees a world where people and organizations each have an AI to represent them, and my AI works out the details of our meeting with yours ([27:25](https://youtu.be/96jN2OCOfLs?t=1645)).

### The last question: what is still worth learning deeply?

When intelligence gets cheap, the host asked, what still remains worth learning deeply ([27:57](https://youtu.be/96jN2OCOfLs?t=1677))?

He didn't list subjects. He brought up a tweet that had blown his mind, one he keeps thinking about every other day. Quoting from memory, he said it went something like this ([28:06](https://youtu.be/96jN2OCOfLs?t=1686)):

> "you can outsource your thinking, but you can’t outsource your understanding."

His reasons are practical. He is still part of the system, and information still has to make it into his brain. What are we building, why is it worth doing, how should he direct his AI? He has to understand all of that himself, and he feels he's becoming the bottleneck ([28:27](https://youtu.be/96jN2OCOfLs?t=1707)).

He also uses AI to help him understand. He builds a personal wiki out of the articles he reads and asks it questions. Tools like these can deepen understanding, he said, and whenever he sees the same information from another angle, he feels he gains some insight ([28:52](https://youtu.be/96jN2OCOfLs?t=1732)). But AI certainly doesn't excel at understanding, he said, and that part is still uniquely up to you ([29:23](https://youtu.be/96jN2OCOfLs?t=1763)).

The conversation closed with a look ahead, to coming back in a couple of years and seeing whether we've been fully automated out of the loop, and whether AI takes care of understanding as well ([29:35](https://youtu.be/96jN2OCOfLs?t=1775)). (The captions don't show who said this. The AI-edited transcript on his website attributes it to the host.)

## What counts as understanding? His answer half a year earlier

He said more about understanding in the October 2025 interview.

### If you can't build it, you don't understand it

Asked how someone should learn from nanochat, he suggested putting the code on a second monitor and writing the whole thing again from scratch. You may look at it, but you may not copy and paste ([29:09](https://youtu.be/lXUZvyajciY?t=1749)).

> "If I can’t build it, I don’t understand it."

He thought the line came from the physicist Richard Feynman, and said he had always held to it strongly. It's when you build something that you run into the gaps you didn't know you had ([30:00](https://youtu.be/lXUZvyajciY?t=1800)).

Another way is to explain it to someone. He often finds, partway through an explanation, that he doesn't really understand the thing himself, and has to go back and fill in the gap ([2:25:01](https://youtu.be/lXUZvyajciY?t=8701)).

### Good learning is just hard enough

When he was learning Korean, he started on his own, then joined a small class, and finally switched to a one-on-one tutor. After a very short conversation, the tutor knew what he understood and what he didn't, and gave him material that was neither too hard nor too easy. AI at the time, he said, couldn't come close ([2:00:20](https://youtu.be/lXUZvyajciY?t=7220)).

## Let's think about that

These are the editor's thoughts after reading these records. Karpathy didn't say them.

### Is he contradicting himself?

In October he said that if he can't build it, he doesn't understand it. By December, he couldn't remember the last time he had corrected the AI's code. By his own standard, how much of what he makes now does he really understand? Nobody asked him that in the April 2026 conversation.

Here is one way to look at it. There may be two different things going on. One is making something in order to **learn**, which is why he tells people not to copy and paste. Being slow is the point. The other is making something in order to **use** it, like the menu app. Both are reasonable. But finishing something isn't always the same as learning it.

That distinction is ours, and it doesn't cover everything. Nanochat doesn't quite fit either side. He made it so that others could learn, and said he wasn't sure he had learned anything from it, since he already knew how to build it ([28:33](https://youtu.be/lXUZvyajciY?t=1713)).

If there's something to the distinction, then next to "Can this be handed to AI?" sits another question: is the aim to get it done, or to understand it?

### What kind of understanding caught that mistake?

The payment mistake deserves a second look. He said he didn't really know how the app worked, and yet he saw the problem. He himself treats it as a matter of design and judgment: every person needs a fixed user ID, and an email address won't do ([21:55](https://youtu.be/96jN2OCOfLs?t=1315)).

We think there may be another layer. First it has to occur to you that one person might have two email addresses. That is knowledge about people, and not only about programs.

We shouldn't push this too far. He is a very experienced engineer, and someone with no experience might not have noticed. All we can say is that understanding may have more than one layer. Some of it comes from knowing programs, and some from knowing people and everyday life.

### Feeling that you understand, and understanding

He said that seeing the same information from another angle always feels like gaining insight. Many of us know that feeling. But by what he said in October, it's easy to believe we understand something, and only building it or explaining it shows whether we do.

So if we outsource the thinking, can understanding still grow? Nobody asked him that directly. He said only that tools like these can enhance understanding, and that understanding is still up to us ([29:14](https://youtu.be/96jN2OCOfLs?t=1754)).

The two things he described in October, building it yourself and explaining it to someone, may be how he tells the difference. But when AI can do the building and the explaining too, how much those two can still tell us is something we don't know either.

### Notes

- His view of AI-written code changed within two months, but only in part. What he says about AI's abilities holds only for the moment he said it.
- At the time of the October 2025 interview he was running his own education company, Eureka Labs ([1:58:15](https://youtu.be/lXUZvyajciY?t=7095)), which may have something to do with how much he values understanding. In May 2026 he joined Anthropic, the company that makes Claude (he has since deleted his post announcing it; [Daring Fireball quoted it](https://daringfireball.net/linked/2026/05/19/karpathy-anthropic)).
- "You can outsource your thinking, but you can't outsource your understanding" is someone else's line that he was passing on. It's easy to remember, but he didn't spell out where thinking ends and understanding begins.
