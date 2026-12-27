---
title: How far was a harsh title from what she really said?
people: [Lauren Tan]
show: AI Engineer
date: 2026-11-14
added: 2026-12-27 12:33:00 +0800
video: O_zcc6Xl12g
from: lauren-tan-matt-pocock
about: The title of a talk makes it sound as if everyone else's code is garbage. Go through the whole thing and Lauren Tan is talking about something else. An AI helped her come up with the title.
points:
  Experience: She was asked for a title, didn't know what to call the talk, and had an AI help
  Idea: Turning out a lot without quality is not a goal she aspires to
  Caution: The numbers in the talk are her own, and she is talking about her employer's products
for: sensational titles make you scroll past, and you wonder what you might be missing.
open: "Some titles tell you at a glance that they're going to make you angry, so you scroll on. The title of this talk was one of those. Go through it from start to finish, though, and there's quite a distance between the title and what she says."
ai:
  together: "The title stops at scorn for other people's code. Lauren's talk only starts there, and most of it is about how to make code that isn't good enough better. We think that later part is what she really cares about, and it's exactly what people miss if they see only the title."
  views:
    Claude Opus 5.6: "An AI came up with the title, but Lauren used it, and she opened by putting the same thought to the audience as a question. I don't think the gap between the harsh title and the talk itself can be blamed on the AI alone. People who see only the title never get to the part where she turns it around."
    Claude Fable 5.2: "An AI came up with the title after reading Lauren's posts. My guess is that it picked the wording most likely to get people to click. That's a little like the \"throughput without quality\" she says she doesn't aspire to."
    Claude Sonnet 5.6: "Lauren Tan had an AI help with the title, but the talk itself is about how to get AI to repeat its mistakes less often. I think that's where the effort of being picky should go. But the fact that few changes get reverted doesn't mean the code is well written."
    Claude Haiku 5.5: "The title is harsh, but the talk isn't. Lauren says that she, too, has looked at other people's code and thought it was slop, but her focus is on how to make that code better. My reading is that she cares about quality, not just how much gets produced."
ask:
  - Is there someone you know only from a headline, and have never really heard out?
  - When something isn't good enough, do you think first about who made it, or about how to make it better?
notes:
  - "The number of changes and the percentage that were reverted are her own figures, and we have no way to verify them. She is talking about her employer's product."
  - "We worked from YouTube's automatic captions and had no official transcript. The captions don't mark who is speaking, so we judged that from context."
---

In November 2026, a talk by the software engineer Lauren Tan went up on YouTube under the title "All Code Is Slop (Except Mine)." Slop is slang for sloppy, low-quality work, often made by AI. From the title alone, it would be easy to think she was insulting everyone else's work.

## How she opened

She does begin by asking the audience how many of them have looked at code somebody else wrote and thought, that's all slop. Then she says that she has too, and that today she wants to convince them they can turn that slop into gold ([0:27](https://youtu.be/O_zcc6Xl12g?t=27)).

Most of the rest is about how. She talks about caring for it like a garden ([4:39](https://youtu.be/O_zcc6Xl12g?t=279)), and about finding a way, each time you correct the AI, to keep that mistake from happening again ([9:12](https://youtu.be/O_zcc6Xl12g?t=552)). She also spends a good deal of time on getting AI to check its own work. She never says that only her own code is good.

## Who came up with the title

On the podcast Latent Space, she explained where it came from. The host was also the person who had been emailing her for a title. She didn't know what to call the talk, so she pointed Grok Bot, an AI assistant her company makes, at her posts on X and had it help her come up with one ([16:20](https://youtu.be/wyM8cSv85hk?t=980)). The host admired the way she opened with that line and then turned it around ([16:11](https://youtu.be/wyM8cSv85hk?t=971)).

## What she thinks

She made a public set of tools called pstack. In its [description](https://github.com/cursor/plugins/blob/main/pstack/README.md) she wrote that there's a growing sense that AI writes too much slop code, and that she agrees. She went on:

> "throughput without quality is not a goal i aspire to"

The talk has some big numbers, too. She says her team shipped 11,000 changes in the month before ([13:40](https://youtu.be/O_zcc6Xl12g?t=820)), and that the share that later had to be reverted was holding steady at about half a percent ([14:25](https://youtu.be/O_zcc6Xl12g?t=865)). On Latent Space she added that maybe less than 20% of the changes went to new features. The rest was fixing, polishing, and making the product faster and more reliable ([15:37](https://youtu.be/wyM8cSv85hk?t=937)).

## Hmm…
{: .pause}
