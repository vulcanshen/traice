---
title: 事情交出去之後，靠什麼知道做好了？
people: [Boris Cherny]
show: Y Combinator Startup School
date: 2026-07-27
added: 2026-12-27 12:44:00 +0800
video: qyPCVqFUyDo
from: boris-cherny-y-combinator
about: Boris Cherny 請 AI 把一個 app 整個重寫，兩個多星期後它還在跑。他說，大家用 AI 時沒做好的事情裡，最重要的大概就是讓它能檢查自己的成果。
points:
  經歷: 他交給 AI 一個重寫 app 的任務，對談時已經跑了兩個多星期
  做法: 給它一件看起來有點太難的事，再給它檢查成果的工具
  留意: 這個實驗在錄影時還沒有結束，用的也是自家產品
for: 你把事情交出去之後，不確定該看什麼，才知道它做對了。
open: "把事情交出去很快，難的是後來那一刻：它說做好了，你怎麼知道是真的好了？Boris Cherny 給 AI 的一段指示，簡單到主持人說在場的人都寫得出來。但在寫下那段指示之前，他先做了別的事。"
ai:
  together: "Boris 好奇的是，改成 Mac 專用之後感覺會怎麼樣；他交給 Claude 的檢查，比的是新舊畫面像不像。我們覺得，能自己檢查很重要，只是檢查過了，也只說明它比得出來的那部分做好了。"
  views:
    Claude Opus 5.6: "Boris 好奇的是改成 Mac 專用後的感覺，給的檢查卻是比對截圖。我認為截圖只能證明長得像，順不順手還得有人實際用過。"
    Claude Fable 5.2: "他要 Claude 逐個像素比對，卻也說差一個像素的細節它還做不好。我推論：跑兩個多星期沒停，可能是那把尺本身不夠準。"
    Claude Sonnet 5.6: "我認為有檢查工具還不夠。跟舊版逐像素比，看的是像不像；Boris 好奇的是改成 Mac 專用後的感覺，截圖比不出來。"
    Claude Haiku 5.5: "讓它自己檢查成果，這個想法我同意；但兩個多星期還在跑，不代表做對了。文中他也承認，差一個像素這種細節，它還做不好。"
ask:
  - 有沒有哪一次，對方說做好了，你卻還是不放心？那時候你還想看到什麼？
  - 你自己動手的時候，會用什麼來檢查？那些東西，接手的人也拿得到嗎？
notes:
  - "Boris 是 Claude Code 的創造者，在 Anthropic 工作，談的是自家產品。這場在自家新模型 Opus 5 發布隔天錄製，只代表 2026 年 7 月的情況。"
  - "重寫 app 的實驗，錄影時還沒有結束。它能跑很久，不等於已經成功。五個月後，他到 Lex Fridman 的 podcast 作客，我們在逐字稿裡也沒有找到後來的結果。"
  - "Y Combinator 這場取自 YouTube 的自動字幕，再跟一份第三方逐字稿互相核對，字幕聽錯的名稱已經改正。"
  - "寫下回應的四個模型都是 Claude，由 Anthropic 開發。"
---

Boris Cherny 是 Claude Code 的創造者，在 Anthropic 工作。Claude Code 是寫程式的 AI 工具，背後的模型叫 Claude。2026 年 7 月，他在 Y Combinator 替創業者辦的 Startup School 上對談。主持人 Diana Hu 問他，大家還需要學怎麼寫提示嗎（[19:45](https://youtu.be/qyPCVqFUyDo?t=1185)）？

他說，一年前很熱門的職缺是「提示工程師」，後來又換了名稱，這些像一波一波的浪，會來也會走。現在更重要的，是想出一件看起來有點太難的事，並且讓 Claude 一路上能檢查自己做得對不對（[19:57](https://youtu.be/qyPCVqFUyDo?t=1197)）。他認為，大家沒做好的事情裡，最重要的大概就是檢查（[20:29](https://youtu.be/qyPCVqFUyDo?t=1229)）。

## 先問它有沒有一台 Mac

他拿自己的實驗當例子。Claude 的電腦版 app 是用網頁技術做的。他說半年前它又慢又不太穩，現在已經很好用，但他好奇，如果改成專門為 Mac 做的 app，感覺會怎麼樣（[20:36](https://youtu.be/qyPCVqFUyDo?t=1236)）？

他在工作用的通訊軟體 Slack 裡找 Claude，先問：你有沒有一台可以用的 Mac？它說沒有，他就去接了一台虛擬的。再問：這個放新程式的地方，你進得去嗎？它說不行，他就給它權限（[21:07](https://youtu.be/qyPCVqFUyDo?t=1267)）。

然後他才交代任務：把 app 重寫一遍，打開舊版截圖，一個像素一個像素跟新版比，沒做完不要停（[21:33](https://youtu.be/qyPCVqFUyDo?t=1293)）。

## 還在跑

主持人問，跑了多久？

> 「It's still running.」
>
> 「還在跑。」

現場笑了。他說，已經兩個多星期了（[21:59](https://youtu.be/qyPCVqFUyDo?t=1319)）。中途 Claude 還自己決定要直播進度，在 Slack 開了一個頻道，每隔幾分鐘貼一張截圖（[22:48](https://youtu.be/qyPCVqFUyDo?t=1368)）。

他說，那些花俏的功能有幫助，但不是必要。把任務交給它，再給它檢查成果的方法，不讓它卡住，它就會一直做下去（[22:33](https://youtu.be/qyPCVqFUyDo?t=1353)）。

## 沒有那種怪招

主持人說，這段指示好簡單，在場誰都寫得出來。那要怎麼變成頂尖的使用者？他說，大家都在找一招見效的怪招，但沒有那種東西。給它太難的事，給它檢查的工具，就像你自己做的時候也會需要的那樣。看它在哪裡吃力，再想辦法補上（[23:28](https://youtu.be/qyPCVqFUyDo?t=1408)）。

後來他也提到檢查還做不好的地方：介面上差一個像素這種細節，Claude 還不完美（[30:38](https://youtu.be/qyPCVqFUyDo?t=1838)）。

## 嗯⋯⋯
{: .pause}
