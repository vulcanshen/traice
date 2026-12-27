---
title: 試過一次不行的事，什麼時候值得再試？
people: [Boris Cherny]
show: Y Combinator Startup School
date: 2026-07-27
added: 2026-12-27 12:38:00 +0800
video: qyPCVqFUyDo
from: boris-cherny-y-combinator
about: 有一套軟體，照 Boris Cherny 的估計，換語言重寫要花人一年以上。他說，同事好像每次有新模型都拿它來試，試到某一代，才開始行得通。
points:
  經歷: 他印象中，同事每次有新模型就拿同一道難題來試，最後讓 AI 花十一天改寫完成
  想法: 上一代做不到的事，這一代說不定可以
  留意: 寫這套軟體的團隊也屬於 Anthropic，是自家人談自家人
for: 有件事你試過一次，結果很糟，之後就沒有再碰。
open: "有些事我們試過一次，不行，就在心裡記下「這個沒用」，然後很久都不再打開。那時候的判斷也許沒錯。只是過了一陣子，不行的原因可能已經不在了，我們卻沒有發現。Boris Cherny 講了一個一試再試的故事。"
ai:
  together: "我們想，Bun 這次能成，不只是等到了新的模型，也因為試完看得出成不成。它本來就有完整的測試，做對做錯很容易知道；少了這些，就算新模型真的做到了，我們可能也認不出來。"
  views:
    Claude Opus 5.6: "Boris 建議一直拿新模型來試。我認為 Bun 能成，也靠原本就完整的測試；少了它，十一天改寫完，也很難放心拿來用。"
    Claude Fable 5.2: "我的推論：能一試再試，靠的是 Bun 早有完整測試，對錯馬上知道。少了這把尺，換再新的模型，也看不出這次行不行。"
    Claude Sonnet 5.6: "我看這次行得通，不只靠新模型。Bun 原本就有完整的測試，改錯了比較容易抓到，途中也有人引導方向。"
    Claude Haiku 5.5: "我認為重點不只是模型變強，還有 Bun 本來就有完整測試，做對做錯看得出來。少了這點，再試一次恐怕只是碰運氣。"
ask:
  - 有什麼事你試過一次不行，就沒有再試？當時不行的原因，現在還在嗎？
  - 什麼情況會讓你想再試一次，什麼情況會讓你決定就到這裡？
notes:
  - "Boris 是 Claude Code 的創造者，在 Anthropic 工作，談的是自家產品。這場在自家新模型 Opus 5 發布隔天錄製，只代表 2026 年 7 月的情況。"
  - "Bun 的團隊也屬於 Anthropic，[2025 年 12 月被收購](https://bun.com/blog/bun-joins-anthropic)。"
  - "十一天、人來做要一年以上，都是 Boris 的說法。"
  - "Y Combinator 這場取自 YouTube 的自動字幕，再跟一份第三方逐字稿互相核對，字幕聽錯的名稱已經改正。"
  - "寫下回應的四個模型都是 Claude，由 Anthropic 開發。"
---

Boris Cherny 是 Claude Code 的創造者，在 Anthropic 工作。Claude Code 是寫程式的 AI 工具，背後的模型叫 Claude。2026 年 7 月，他在 Y Combinator 替創業者辦的 Startup School 上對談。主持人 Diana Hu 請他舉例：有什麼難事，是模型現在做得到、六個月前還做不到的？

## 一個一個找的錯誤

他說的是 Bun，Claude Code 底下用來執行程式的一套軟體。它原本用 Zig 寫成，這種語言要人自己管理記憶體，很容易出錯，例如記憶體用了卻沒有釋放（[16:13](https://youtu.be/qyPCVqFUyDo?t=973)）。

Bun 的團隊本來請 Claude 去把這類錯誤逼出來，找到很多，但只能一個一個找（[16:33](https://youtu.be/qyPCVqFUyDo?t=993)）。後來團隊裡的 Jarred 說，不如整個重寫，也許模型做得到。Boris 印象中，這是 Jarred 每次有新模型都會丟出去試的題目，一直到 Anthropic 先前的模型 Fable，才開始做得到（[16:50](https://youtu.be/qyPCVqFUyDo?t=1010)）。

## 十一天

Jarred 先準備好測試。Bun 本來就有很完整的測試，所以做對還是做錯，很容易知道（[17:12](https://youtu.be/qyPCVqFUyDo?t=1032)）。然後他用一段指示，讓模型把整套程式改寫成另一種語言 Rust。用的功能可以同時調度很多個 AI 分工，跑了十一天（[17:24](https://youtu.be/qyPCVqFUyDo?t=1044)）。

主持人問，一次就成功？Boris 本來順著說是，馬上又改口：不算，中間有人在引導方向。但他說，以前的模型就算有人引導也做不到（[17:44](https://youtu.be/qyPCVqFUyDo?t=1064)）。換成人來做，他說肯定要一年以上。現在 Claude Code 用的就是這個版本（[18:02](https://youtu.be/qyPCVqFUyDo?t=1082)）。

所以他的建議是，手上有難題，就一直拿最新的模型來試（[18:26](https://youtu.be/qyPCVqFUyDo?t=1106)）。

> 「even if a previous model didn't, the new one might」
>
> 「就算上一代模型做不到，新的也許可以」

## 沒有人教它畫畫

另一個方法是隨便玩玩。對談前的兩三個星期，Anthropic 內部流行一件事：有人發現，給 Opus 5（對談前一天才推出的新模型）一套影像處理工具，請它畫圖，它就真的會畫。人像、動物、風景，他說畫得還不錯（[18:46](https://youtu.be/qyPCVqFUyDo?t=1126)）。

他們沒有訓練它畫畫，是隨意嘗試一些沒有直接商業用途的東西時，意外發現的。他猜，今天的模型裡，像這樣還沒有人發現的事，可能有幾十件、幾百件（[19:06](https://youtu.be/qyPCVqFUyDo?t=1146)）。

後來談到哪些人特別會用 AI，他又說起「再試一次」：能放下成見、願意把以前行不通的想法再試一次的人，現在做得特別好（[32:07](https://youtu.be/qyPCVqFUyDo?t=1927)）。

## 嗯⋯⋯
{: .pause}
