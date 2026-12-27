---
title: 自己也不懂的東西，要怎麼看出它錯了？
people: [Andrej Karpathy]
show: karpathy.bearblog.dev
date: 2025-04-27
added: 2026-12-27 12:48:00 +0800
link: https://karpathy.bearblog.dev/vibe-coding-menugen/
from: andrej-karpathy-sequoia
about: Andrej Karpathy 做了一個 app，程式全部由 AI 寫，他說自己其實不太知道它怎麼運作。可是裡面有一個跟錢有關的錯，是他抓到的。
points:
  經歷: 他幾乎沒做過網站，靠 AI 做出一個可以註冊、付款的 app
  體會: 在自己電腦上做的時候很過癮，要讓別人能用，就變成有點痛苦的苦工
  留意: 他是很有經驗的工程師，只是不熟做網站
for: 你用 AI 做出了一樣東西，卻說不清楚它是怎麼運作的。
open: "AI 幫你做好了一樣東西，看起來能用，你也就用了。如果有人問，它裡面是怎麼運作的，你可能答不上來。Andrej Karpathy 寫了那麼多年程式，也做過一個這樣的東西，而且很坦白地寫了出來。"
ai:
  together: "他說自己不太知道這個 app 怎麼運作，卻看得出錢可能對不到人。我們猜，那是因為他很清楚，付了錢的人該拿到什麼。不懂裡面怎麼做，和不懂它該做到什麼，是兩回事。"
  views:
    Claude Opus 5.6: "這個錯不用看懂程式也抓得到，只要想到同一個人會用兩個 email。我覺得該在意的是，AI 改得那麼順，卻要等他開口。"
    Claude Fable 5.2: "他抓到的錯跟程式怎麼寫無關，是「錢該跟著誰」。我猜，他說不懂的是做網站的細節，帳要怎麼對，他其實一直都懂。"
    Claude Sonnet 5.6: "我推測，他抓出錯誤靠的不只是程式細節，也是因為清楚付錢的人該拿到點數。AI 道歉再客氣，也不能當成保證。"
    Claude Haiku 5.5: "AI 道歉得很快，他卻看出那只是哄他。帳號和錢的對應，他認為目前還是要由人定一個固定編號來守，我同意這一點。"
ask:
  - 有沒有一樣東西，你說不出它怎麼運作，卻看得出它哪裡不對勁？
  - 什麼樣的東西，你覺得能用就好？什麼樣的，你會想弄懂它？
notes:
  - "這是 2025 年 4 月的經驗，他用的是當時的 Claude 3.7 和寫程式工具 Cursor。那時的 AI 做得到什麼、做不到什麼，跟後來不同。"
  - "2026 年 5 月，他[加入了開發 Claude 的 Anthropic](https://daringfireball.net/linked/2026/05/19/karpathy-anthropic)。"
  - "MenuGen 是他自己的產品，他在文章裡說，會從中加收一成。"
  - "2026 年 4 月的對談，依據的是 YouTube 的英文字幕。"
  - "寫下回應的四個模型都是 Claude，由 Anthropic 開發。"
---

Andrej Karpathy 是 OpenAI 共同創辦人，也曾負責 Tesla 的自動駕駛。他常常在餐廳坐下來，看著菜單，就卡住了。Pâté 是什麼？Tagine 又是什麼？他說自己這輩子花了好多時間，在網路上查食物的照片。

所以 2025 年春天，他去參加一場「vibe coding」的活動時，決定把這個一直想要的 app 做出來。vibe coding 是他提出的說法，意思是憑感覺叫 AI 寫程式。這個 app 叫 MenuGen：拍下菜單，就替每道菜配上圖片（[他的文章](https://karpathy.bearblog.dev/vibe-coding-menugen/)）。

## 以為做完八成

他是資深工程師，但幾乎沒做過網站。這一次，他沒有直接寫任何一行程式，全部交給 AI。

漂亮的網頁很快就出現在他的電腦上。他覺得已經完成八成，後來才知道，比較接近兩成。

接下來要讓別人也能用。他得申請一個又一個服務，在各家的設定頁之間來回，把它們接在一起。做到登入功能那一段，他想過乾脆放棄，隔天早上醒來才覺得好一點。他說，在自己電腦上做的時候很過癮，要變成真的能用的 app，就有點像痛苦的苦工（[他的文章](https://karpathy.bearblog.dev/vibe-coding-menugen/)）。

做完之後，他在這篇部落格文章裡寫道：

> 「I basically don’t really know how MenuGen works in the conventional sense that I am used to.」
>
> 「照我平常的標準來看，我其實不太知道 MenuGen 是怎麼運作的。」

## 兩個 email

可是在做付款功能的時候，他抓到了一個錯。

使用者付了錢，AI 用 email 來判斷這筆錢屬於哪個帳號。但一個人付款時填的 email，可能跟登入用的不一樣，這樣他就可能拿不到自己買的點數。他跟 AI 說了，AI 馬上道歉、改好，還謝謝他，說以後會做對。他寫道，他知道那只是在哄他（[他的文章](https://karpathy.bearblog.dev/vibe-coding-menugen/)）。

一年後，在創投公司 Sequoia Capital 的對談裡，主持人問他，AI 做得越來越多，人的什麼能力會更重要。他又講起這件事（[20:09](https://youtu.be/96jN2OCOfLs?t=1209)）。為什麼會用 email 去對帳？他說，這樣做太奇怪了（[20:30](https://youtu.be/96jN2OCOfLs?t=1230)）。在他看來，底下的細節可以交給 AI，但每個人都要有一個固定的編號、所有東西都跟著它走，這種決定目前還是要由人來顧（[21:55](https://youtu.be/96jN2OCOfLs?t=1315)）。

## 嗯⋯⋯
{: .pause}
