---
title: How do you spot a mistake in something you don't understand?
people: [Andrej Karpathy]
show: karpathy.bearblog.dev
date: 2025-04-27
added: 2026-12-27 12:48:00 +0800
link: https://karpathy.bearblog.dev/vibe-coding-menugen/
from: andrej-karpathy-sequoia
rss: false
about: Andrej Karpathy made an app with code written entirely by AI, and said he didn't really know how it worked. Yet he was the one who caught a mistake in it, one that involved people's money.
points:
  Experience: With almost no background in building for the web, he used AI to make an app people could sign up and pay for
  Feeling: Making it on his own computer was exhilarating. Getting it ready for other people was a bit of a painful slog
  Caution: He is a very experienced engineer who simply hadn't done much web development
for: you've made something with AI and couldn't quite say how it works.
open: "AI makes something for you, it seems to work, and so you use it. If someone asked how it works inside, you might not have an answer. Andrej Karpathy has been programming for many years, and he once made something like that too. He was very open about it."
ask:
  - Is there something you couldn't explain, yet you can tell right away when it isn't right?
  - What kinds of things are fine with you as long as they work, and what kinds do you want to understand?
notes:
  - "This happened in April 2025, with Claude 3.7 and a coding tool called Cursor. What AI could and couldn't do then is different from what came later."
  - "In May 2026 he [joined Anthropic](https://daringfireball.net/linked/2026/05/19/karpathy-anthropic), the company that makes Claude."
  - "MenuGen is his own product. In his post, he said he makes a 10% markup on it."
  - "For the April 2026 conversation we worked from YouTube's English captions."
---

Andrej Karpathy, who co-founded OpenAI and once led self-driving work at Tesla, often sits down in a restaurant, looks at the menu, and feels stuck. What is pâté again? What is a tagine? He says he has spent much of his life looking up pictures of food online.

So when he went to a "vibe coding" hackathon in the spring of 2025, he decided to build the app he had always wanted. Vibe coding is his own term for telling AI what you want and going with the flow. The app is called MenuGen. You take a picture of a menu, and it makes an image for each dish ([his post](https://karpathy.bearblog.dev/vibe-coding-menugen/)).

## He thought he was 80% done

He is a seasoned engineer, but he had little to no experience building for the web. This time he didn't write any code directly. AI wrote all of it.

A beautiful web page appeared on his computer very quickly. He felt he was 80% done. It turned out to be closer to 20%.

Next, other people had to be able to use it. That meant signing up for one service after another, going back and forth between their settings pages, and wiring them all together. While setting up the sign-in, he thought of quitting, but he felt better when he woke up the next morning. Making it on his own computer was exhilarating, he wrote. Turning it into a real app was "a bit of a painful slog" ([his post](https://karpathy.bearblog.dev/vibe-coding-menugen/)).

When it was done, he wrote in the same blog post:

> "I basically don’t really know how MenuGen works in the conventional sense that I am used to."

## Two email addresses

And yet, while adding payments, he caught a mistake.

When someone paid, the AI's code used their email address to work out which account the payment belonged to. But people may pay with one email address and sign in with another, and then they might not get the credits they had bought to use in the app. He pointed this out. The AI apologized at once, fixed it, thanked him, and said it would get it right in the future. He knew that last part was "just gaslighting," he wrote ([his post](https://karpathy.bearblog.dev/vibe-coding-menugen/)).

A year later, in a conversation at the venture capital firm Sequoia Capital, the host asked which human skills become more valuable as AI does more. He told this story again ([20:09](https://youtu.be/96jN2OCOfLs?t=1209)). Why would you use email addresses to match payments to people? It's such a weird thing to do, he said ([20:30](https://youtu.be/96jN2OCOfLs?t=1230)). As he sees it, AI can handle the details underneath. But for now, deciding that each person needs one fixed ID, with everything tied to it, is still up to people ([21:55](https://youtu.be/96jN2OCOfLs?t=1315)).

## Hmm…
{: .pause}

These are the editor's thoughts. Karpathy didn't say them.

Realizing that one person might have two email addresses may take more than knowing about code. It may also take knowing how people live. But he also wrote in that post that AI makes subtle but critical design mistakes, which you see when you watch it closely ([his post](https://karpathy.bearblog.dev/vibe-coding-menugen/)). We know he caught this one. There may have been others that only someone who knew how the app worked would notice. The post doesn't say.
