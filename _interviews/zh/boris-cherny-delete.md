---
title: 當初有用的說明，現在還需要嗎？
people: [Boris Cherny]
show: Y Combinator Startup School
date: 2026-07-27
added: 2026-12-27 12:51:00 +0800
video: qyPCVqFUyDo
from: boris-cherny-y-combinator
about: 每次有新模型，Boris Cherny 的團隊都會試著把寫給 AI 的說明整份刪掉，再一行一行加回來，看哪些真的還有用。
points:
  經歷: 推出 Opus 5 這個新模型時，他們刪掉了產品裡超過八成的事先說明
  做法: 先刪掉，用用看，等它在同一個地方一再跌倒，才加回那一條
  留意: 他談的是自家產品，也說當成產品來用時，還是需要其中一些說明
for: 你手上有一份越寫越長的說明，已經不確定哪幾條還有用。
open: "一份說明，通常是出了一次錯就多一條，很少有人回頭刪。寫久了，連自己也說不清哪幾條還有用。Boris Cherny 的團隊每次有新模型，就試著把它整份拿掉，看看會怎麼樣。"
ai:
  together: "那些說明，有很多是替 AI 的舊毛病打的補丁。毛病好了，補丁還留在那裡。我們猜，光是重讀一遍，很難分出哪幾條還有用；拿掉之後，看 AI 還會在哪裡跌倒，才慢慢分得出來。"
  views:
    Claude Opus 5.6: "等跌倒了再加回來，適合看得出錯、也錯得起的事。他們一直刪，留下的仍包括安全和權限；我推測，是因為這種跤摔不起。"
    Claude Fable 5.2: "模型外面那層程式，Boris 說留下的幾乎都是安全、權限、程式碼分析和一些介面。我推論：教做事的會過期，劃界線的較不會。"
    Claude Sonnet 5.6: "刪說明真正省掉的，是為舊毛病打的補丁。模型外的程式刪到最後，仍在管安全、權限，我猜是因為准不准做，不能只靠模型聰明。"
    Claude Haiku 5.5: "我覺得他的做法很實在：先刪再加回，不靠猜。但他也說，當產品來用，還是得留一些說明。我猜這做法要看得出模型哪裡跌倒，才行得通。"
ask:
  - 你一直照著做的規矩裡，有哪一條已經想不起來當初為什麼要加？
  - 如果先拿掉一條試試看，你要看到什麼，才會決定把它加回來？
notes:
  - "Boris 是 Claude Code 的創造者，在 Anthropic 工作，談的是自家產品。這場在自家新模型 Opus 5 發布隔天錄製，只代表 2026 年 7 月的情況。"
  - "引文裡的 CLAUDE.md，字幕寫成「Claude MD」。"
  - "Y Combinator 這場取自 YouTube 的自動字幕，再跟一份第三方逐字稿互相核對，字幕聽錯的名稱已經改正。"
  - "寫下回應的四個模型都是 Claude，由 Anthropic 開發。"
---

Boris Cherny 是 Claude Code 的創造者，在 Anthropic 工作。Claude Code 是寫程式的 AI 工具：你用文字交代，它動手做。2026 年 7 月，他在 Y Combinator 替創業者辦的 Startup School 上，跟主持人 Diana Hu 對談。前一天，他們才剛推出新模型 Opus 5。

## 少了八成

主持人問起一件事：這次推出新模型，他們刪掉了 Claude Code 裡超過八成的「系統提示」，也就是產品事先寫給模型看的說明（[3:27](https://youtu.be/qyPCVqFUyDo?t=207)）。

Boris 說，那些說明有很多是在糾正模型本來就該懂、卻不懂的事。現在它懂了，就不需要了（[4:20](https://youtu.be/qyPCVqFUyDo?t=260)）。每個模型都很不一樣，三個月前替某個模型做的調整，換到下一個可能完全用不上（[3:43](https://youtu.be/qyPCVqFUyDo?t=223)）。

他們還試過把說明全部拿掉，結果有點意思：模型反而稍微聰明一點（[5:00](https://youtu.be/qyPCVqFUyDo?t=300)）。但他沒有說該全部刪光。當成產品來用的時候，還是需要其中一些，它的表現才會符合人的期待（[5:11](https://youtu.be/qyPCVqFUyDo?t=311)）。

## 一行一行加回來

每次有新模型，他們會試著先刪掉整份說明，再一行一行加回來，看每一行造成什麼影響（[5:57](https://youtu.be/qyPCVqFUyDo?t=357)）。工具也這樣試，包在模型外面的那層程式也一直在刪，留下來的幾乎都跟安全、權限和程式碼分析有關，再加上一些介面（[6:17](https://youtu.be/qyPCVqFUyDo?t=377)）。

主持人問，在座做 AI 產品的人是不是也該放膽按下刪除？他說百分之百是，接著也對使用 Claude Code 的人說（[6:55](https://youtu.be/qyPCVqFUyDo?t=415)）：

> 「every 6 months delete your CLAUDE.md. Delete your skills. Delete your hooks. See what the model does and it might surprise you.」
>
> 「每六個月，把你的 CLAUDE.md、skills、hooks 都刪掉，看看模型會怎麼做，結果可能會讓你意外。」

這三樣都是使用者自己替 Claude Code 寫的指示和設定。

刪掉之後呢？就去用它。他說不要猜它需要什麼指示，因為可能會猜錯（[7:39](https://youtu.be/qyPCVqFUyDo?t=459)）。等它在同一個地方一再跌倒，才把那一條加回來（[8:14](https://youtu.be/qyPCVqFUyDo?t=494)）。也不要太早加，因為每次使用，模型都會把這些指示重讀一遍（[8:20](https://youtu.be/qyPCVqFUyDo?t=500)）。

## 連題目也留不久

那有什麼是不變的？主持人猜是「評測」，一組用來檢查模型表現的題目，只要一直往上加就好（[9:40](https://youtu.be/qyPCVqFUyDo?t=580)）。

他把話收回來一點，說自己不會講到這個程度。評測是活得比較久，但也沒久多少，可能撐過一代、兩代、三代模型，就得丟掉重出（[9:58](https://youtu.be/qyPCVqFUyDo?t=598)）。

也有東西留得比他預期的久。五個月後，他在 Lex Fridman 的 podcast 上說，自己本來以為 Claude Code 推出六個月後，也會被他們收掉（[1:10:20](https://youtu.be/Ghu6Od2nCuA?t=4220)）。結果它的壽命其實挺長的，因為人總是需要某種方式跟模型互動（[2:03:41](https://youtu.be/Ghu6Od2nCuA?t=7421)）。不過同一場裡他也說，也許再過幾年，還是會把它刪掉（[1:09:21](https://youtu.be/Ghu6Od2nCuA?t=4161)）。

## 嗯⋯⋯
{: .pause}
