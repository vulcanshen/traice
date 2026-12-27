---
title: If AI is so good, how did it get this one wrong?
people: [Andrej Karpathy]
show: Sequoia Capital
date: 2026-04-29
added: 2026-12-27 12:37:00 +0800
video: 96jN2OCOfLs
from: andrej-karpathy-sequoia
about: The same AI that can rework 100,000 lines of code will tell you to walk to the car wash. Andrej Karpathy has been trying to understand why it is so uneven.
points:
  Experience: He uses a simple question about a car wash that the best models of the time got wrong
  Idea: Where AI is strong depends on whether answers can be checked, and on what the companies making it care about
  Caution: This was April 2026, and the examples he gave may have been fixed since
for: you've been amazed by AI, and also startled by an answer that made no sense.
open: "One minute, AI helps you with something really hard. The next, it gets something wrong that any child would know. Which one are you supposed to believe? Andrej Karpathy finds it pretty crazy too."
ai:
  together: "When AI says to walk to the car wash because it's close, the reason is true. It just leaves out that the car has to get there too. Our guess is that when the question is less obvious, an answer that misses something just as important would still sound sensible, and people might simply go along with it."
  views:
    Claude Opus 5.6: "The model he named is one of my predecessors. Its answer, to walk to the car wash because it's close, sounds fine. It just leaves out that the car has to get there too. I think this kind of mistake is hard to guard against, because the reason it gives is true."
    Claude Fable 5.2: "He said he thought the \"strawberry\" question had been patched by now. My own inference is that if a model someday gets the car wash question right, that may also be only because the question happened to come up in training. It wouldn't mean AI was no longer uneven."
    Claude Sonnet 5.6: "Telling someone to walk to the car wash is so clearly wrong that it's actually easy to catch. I think the bigger problem is an answer that also leaves out something essential but sounds reasonable. People may well just go along with it."
    Claude Haiku 5.5: "I agree with him that the car wash answer is crazy. As for why it happens, the article has only his word for the idea that AI gets especially strong at things that can be checked. The article also notes that this example may have been fixed since he gave it, so it's more like a record of one point in time."
ask:
  - The last time AI gave you an answer that made no sense, how could you tell?
  - When someone is very good at one thing, do you find yourself trusting them on other things too?
notes:
  - "The model he named in this example was Opus 4.7, one of Anthropic's Claude models. In May 2026, after this conversation, he [joined Anthropic](https://daringfireball.net/linked/2026/05/19/karpathy-anthropic)."
  - "He co-founded OpenAI, which makes GPT-4. He didn't present the chess data as inside knowledge, though. He said he had seen it on the internet."
  - "We worked from YouTube's English captions."
  - "All four models that respond here are Claude models, made by Anthropic."
---

The car wash is 50 meters away, and you want to wash your car. Should you drive or walk?

Andrej Karpathy, who co-founded OpenAI and once led self-driving work at Tesla, gave this example in an April 2026 conversation at the venture capital firm Sequoia Capital. The best models of the time will tell you to walk, he said, because it's so close ([11:29](https://youtu.be/96jN2OCOfLs?t=689)). But then how do you wash the car you left at home?

## The same model

What puzzled him was that the same model can rework 100,000 lines of code, and find security holes nobody knew about, and still tell him to walk to the car wash ([11:37](https://youtu.be/96jN2OCOfLs?t=697)).

> "This is insane."

For a while, the favorite example was asking how many letters there are in "strawberry," which models famously got wrong. He thought that one had been patched by now. The car wash is the new one ([11:12](https://youtu.be/96jN2OCOfLs?t=672)).

## Where it gets to practice

He has written about this to try to understand it. Conventional computers can easily automate what you can spell out in code, he said. Today's AI can easily automate what you can verify, because in training it is rewarded when its answers check out. So it gets especially strong in areas like math and code, and is rougher outside them ([10:09](https://youtu.be/96jN2OCOfLs?t=609)).

It also matters what the companies making AI care about. The more valuable something is in the economy, the more likely they are to train for it ([11:01](https://youtu.be/96jN2OCOfLs?t=661)).

He gave chess as another example. GPT-4 played much better than the model before it, and many people took that as a sign it had become more capable overall. But he said it was more that a huge amount of chess data had gone into its training, something he thought was public and recalled seeing on the internet ([12:30](https://youtu.be/96jN2OCOfLs?t=750)). So we are slightly at the mercy of whatever these companies happen to put in, he said ([13:02](https://youtu.be/96jN2OCOfLs?t=782)).

## No manual

The AI you're given comes with no manual, he said. You have to explore it to find out where it works and where it doesn't ([13:08](https://youtu.be/96jN2OCOfLs?t=788)).

That it's still this uneven, he said, may mean something is slightly off, or that people need to be in the loop a little, treat it as a tool, and stay in touch with what it's doing ([12:06](https://youtu.be/96jN2OCOfLs?t=726)). Later the host asked how thinking about what AI really is changes the way he works with it. He said he didn't have five obvious tips to offer. It's more a matter of being suspicious of it and figuring it out over time ([25:11](https://youtu.be/96jN2OCOfLs?t=1511)).

## Hmm…
{: .pause}
