---
title: 為什麼漂亮的設計，常常輸給笨方法？
people: [Boris Cherny, Katelyn Lesse]
show: Lex Fridman Podcast
date: 2026-12-20
added: 2026-12-27 12:32:00 +0800
video: Ghu6Od2nCuA
from: boris-cherny-katelyn-lesse-lex-fridman
rss: false
about: Boris Cherny 每次想替 AI 做一個優雅的設計，最後幾乎都是簡單的笨方法比較好用。他和同事 Katelyn Lesse 也談到，什麼才算漂亮。
points:
  經歷: 團隊用過比較複雜的搜尋技術，很快發現最基本的文字搜尋就夠了
  教訓: 資深工程師加入後很快學到，工程上好看的東西，其實不是行得通的東西
  留意: 他說的是在 AI 模型上面做東西的經驗，不是所有的設計
for: 你花了很多心思把一件事做得周到，最後用上的卻是最簡單的版本。
open: "你可能也做過這樣的東西：想得很周全，每個細節都照顧到了，拿出來用，卻比不上隨手湊的那個版本。Boris Cherny 說，這種事在他身上一再發生。"
ask:
  - 你有沒有一個很得意的做法，後來被更簡單的取代了？
  - 你怎麼分辨，一件事是真的需要複雜，還是你喜歡它複雜？
notes:
  - "兩位都在 Anthropic 工作，談的是自家產品 Claude Code 和 Claude 平台。"
  - "「幾乎總是比較好」是 Boris 的個人經驗，對談裡沒有拿出比較的數字。"
  - "我們依據的是節目的官方逐字稿，並對照影片字幕。"
---

Boris Cherny 是 Claude Code 的創造者，那是一套讓自家的 AI「Claude」替人寫程式的工具。2026 年 12 月，他和同事 Katelyn Lesse 一起上 Lex Fridman 的 podcast。談到怎麼打造這些工具時，他說了一件自己一再遇到的事。

## 用不著的資料庫

Claude Code 要在一大堆檔案裡找到需要的程式碼。有一陣子，他們用的是向量資料庫，把文字轉成數字，再找意思相近的內容。很快他們就發現用不著，用最基本的文字搜尋就夠了（[2:11:24](https://youtu.be/Ghu6Od2nCuA?t=7884)）。

他說，每次他想在 AI 模型上面蓋一個漂亮、優雅的東西，效果都還可以。但是：

> 「if I do the stupid dumb thing ... that’s really simple, it almost always tends to work better.」
>
> 「如果我用那種很笨、很簡單的做法，效果幾乎總是比較好。」

他也看過很資深的工程師走同一段路。這些人以前做過很複雜的系統，剛加入時，常把每樣東西都做得太複雜，然後很快學到：工程上好看的東西，其實不是行得通的東西（[2:11:04](https://youtu.be/Ghu6Od2nCuA?t=7864)）。

## 永遠是紅色的按鈕

讓 AI 記住事情，他們花了好幾年。一開始，他們給 Claude 讀和寫記憶的工具，請它該記的時候就記。使用者說，把這個藍色按鈕改成紅色，Claude 就記住：按鈕永遠要是紅色。可是使用者說的，只是這一個按鈕。哪些事以後都算數，哪些只有這一次，要怎麼跟它解釋（[2:09:38](https://youtu.be/Ghu6Od2nCuA?t=7778)）？

現在的做法很單純：讓 Claude 把記憶寫成文字檔，要用的時候再去搜尋。他說還不完美，但滿好的（[2:10:07](https://youtu.be/Ghu6Od2nCuA?t=7807)）。

## 什麼才算漂亮

後來 Lex 問，Claude 懂得什麼是漂亮的程式碼嗎（[2:18:31](https://youtu.be/Ghu6Od2nCuA?t=8311)）？Boris 說，自己以前親手寫的多半不漂亮，因為沒有時間。平均來說，Claude 寫的比較美（[2:18:52](https://youtu.be/Ghu6Od2nCuA?t=8332)）。

負責 Claude 平台工程的 Katelyn 說，漂亮的程式碼，常常就是能把問題解決的程式碼裡最簡單的那一種，而且該顧到的都顧到了（[2:20:00](https://youtu.be/Ghu6Od2nCuA?t=8400)）。Katelyn 舉了一個安全上的例子：要存資料，就讓所有資料從同一個入口進去，在那裡檢查，不要散得到處都是，每一處都得提防（[2:21:15](https://youtu.be/Ghu6Od2nCuA?t=8475)）。

## 嗯⋯⋯
{: .pause}

以下是編輯的想法，不是 Boris 或 Katelyn 說的。

記憶的做法看起來只是幾個文字檔，但 Boris 也提到，背後做了很多模型訓練（[2:10:02](https://youtu.be/Ghu6Od2nCuA?t=7802)）。那幾年的功夫也許沒有消失，只是從外面看不到了。我們看到一個簡單的東西，不太容易知道，它是一開始就簡單，還是走了很遠才變簡單。
