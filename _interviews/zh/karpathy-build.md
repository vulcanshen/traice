---
title: 自己做不出來，算不算懂？
people: [Andrej Karpathy]
show: Dwarkesh Podcast
date: 2025-10-17
added: 2026-12-27 12:53:00 +0800
video: lXUZvyajciY
from: andrej-karpathy-sequoia
about: Andrej Karpathy 一直深信，自己做不出來就是不懂。在 podcast 上這樣說之後大約兩個月，他把越來越多程式交給 AI 寫。
points:
  經歷: 他花了一個多月，很多地方自己動手，寫出一套示範怎麼做小型 ChatGPT 的程式
  想法: 動手做，才會撞見那些「不知道自己不懂」的地方
  留意: 10 月受訪時，他正在經營自己的教育公司
for: 你看懂了別人做的東西，輪到自己做卻卡住。
open: "看別人做的時候，每一步好像都懂。等到自己坐下來，第一步就不知道從哪裡開始。你可能也有過這種時候。Andrej Karpathy 對這件事有一個很嚴格的標準，而且是拿來要求自己的。"
ai:
  together: "他比較放心讓 AI 幫忙的那部分，手上早有一份自己完全看得懂的版本，也有測試可以檢查。我們覺得，東西交得出去又能安心，多半是因為自己心裡有底，看得出做得對不對。"
  views:
    Claude Opus 5.6: "他比較放心讓 AI 用他不熟的 Rust 改寫，手上有自己看得懂的 Python 版和測試。我認為這份放心，是他先弄懂換來的。"
    Claude Fable 5.2: "他比較放心讓 AI 幫忙用 Rust 改寫，因為有自己全懂的 Python 版和測試。我推論：後來看得出臃腫，也靠先前自己動手。"
    Claude Sonnet 5.6: "同意動手能照出不懂。他比較放心讓 AI 幫忙用 Rust 改寫一部分，靠看得懂的舊版和測試。我想，不必樣樣親手做，但要能判斷對錯。"
    Claude Haiku 5.5: "「做不出來就不懂」是他對自己的標準。我的推論是：能看懂並說明 AI 寫的程式，也算一種懂。"
ask:
  - 有沒有哪件事，你是動手做了，才發現自己原來不懂？
  - 現在交給 AI 做的事情裡，有哪一件，你其實想要自己會？
notes:
  - "2025 年 10 月受訪時，他正在經營自己的教育公司 Eureka Labs，看重動手學可能跟這份工作有關。2026 年 5 月，他[加入了開發 Claude 的 Anthropic](https://daringfireball.net/linked/2026/05/19/karpathy-anthropic)。"
  - "他對 AI 寫程式的評價，在兩個月裡變了，但變的是一部分，不是全部。他談的都是當時的 AI。"
  - "「做不出來就不懂」這句話，他說應該出自物理學家 Feynman，自己也不完全確定。"
  - "10 月的訪談有官方逐字稿，時間碼對照的是 YouTube 影片。2026 年 4 月的對談，依據的是 YouTube 的英文字幕。"
  - "寫下回應的四個模型都是 Claude，由 Anthropic 開發。"
---

Andrej Karpathy 是 OpenAI 共同創辦人，也曾負責 Tesla 的自動駕駛。2025 年 10 月，他上 Dwarkesh Patel 的 podcast，談到剛做好的 nanochat：一套約八千行的程式，從頭到尾示範怎麼做出一個小型的 ChatGPT。

## 八千行，很多是自己寫的

他花了一個多月。很多地方是自己從頭寫，AI 主要用來補完他打到一半的程式（[30:43](https://youtu.be/lXUZvyajciY?t=1843)）。

他試過多交一些給 AI。可是他的寫法跟網路上常見的不一樣，AI 就一直誤會（[32:20](https://youtu.be/lXUZvyajciY?t=1940)），還加進一堆他不需要的東西（[33:08](https://youtu.be/lXUZvyajciY?t=1988)）。

有一個部分，他倒是比較放心讓 AI 幫忙。他想用 Rust 改寫它，讓它更有效率，但 Rust 是他不熟的程式語言。不過他手上有一份自己完全看得懂的 Python 版本，也有測試可以檢查（[34:32](https://youtu.be/lXUZvyajciY?t=2072)）。

## 可以看，不准複製貼上

Dwarkesh 問，別人要怎麼從 nanochat 學到最多？他說，如果有兩個螢幕，就把程式放在右邊那個，自己從頭寫一遍。可以參考，但不准複製貼上（[29:09](https://youtu.be/lXUZvyajciY?t=1749)）。

因為從頭做一個東西的時候，你會被迫面對自己其實不懂的地方，而且原本連自己不懂都不知道（[30:00](https://youtu.be/lXUZvyajciY?t=1800)）。

> 「If I can’t build it, I don’t understand it.」
>
> 「如果我做不出來，就表示我不懂。」

另一個會讓他撞見這種地方的，是講給別人聽。他常常講到一半才發現，其實自己也不懂。他說，要承認這件事很煩，但接著就能回頭補起來（[2:25:01](https://youtu.be/lXUZvyajciY?t=8701)）。

## 到了那年 12 月

2026 年 4 月，他在創投公司 Sequoia Capital 的對談裡，說起前一年 12 月的事。那時他在休假，發現 AI 給的程式都沒問題。他要得更多，還是沒問題，後來連上次修正它是什麼時候都想不起來了（[1:20](https://youtu.be/96jN2OCOfLs?t=80)）。

不過他也說，真的去看那些程式碼，有時會嚇一跳：臃腫、一堆複製貼上，能跑，但很難看（[22:42](https://youtu.be/96jN2OCOfLs?t=1362)）。

## 嗯⋯⋯
{: .pause}
