---
title: "話し言葉で学んだ TTS は、書き言葉を読み間違える"
type: source
publisher: "Sakana"
url: https://pub.sakana.ai/j-tts/
published: 2026-12-23
---

ルビを使って 13.9 万時間分の音声を合成し、漢字の読みの正答率を向上

Improving kanji pronunciation with 139,000 hours of speech synthesized using ruby annotations

Sakana AI は本日、書き言葉の読みに強い日本語の音声合成（Text-to-Speech、TTS）モデルの重みと、話し言葉の書き起こしでの出現頻度別に読みを評価するベンチマーク SpeechFreq-Yomi を公開しました。

TTS は話し言葉から読みを学びますが、読み上げるのは書き言葉です。日本語には、会話ではめったに使わなくても、本や新聞ではよく目にする語があります。同じ漢字でも組み合わせによって読みが変わるため、音声の例が少ないと、文字だけから読みを推測するのは容易ではありません。

そこで私たちは、ルビ（読みがな）を指定できる教師モデルで、こうした語を含む文の音声を 13.9 万時間分合成し、HTR（HardToRead）Dataset を構築しました。この合成音声を実音声に加え、ルビのない文を入力として TTS を学習させると、出現頻度の集計に使った実音声の書き起こしに一度も出なかった語の正答率が 50.0% から 92.0% に上がりました。常用漢字の読みでも 95.6% と、比較した既存の TTS を上回りました。

普段の会話ではあまり使わなくても、本やニュースではよく目にする言葉があります。話すときにはその場で思い浮かぶ言葉を選びがちですが、文章を書くときには時間をかけて表現を選ぶことができます。その差が積み重なって、書き言葉には話し言葉にほとんど出てこない語が多く含まれます。

近年の TTS は大量の音声とその書き起こしから言葉の読みを学びます。学習に使われる音声の多くは会話などの話し言葉です。一方、TTS が実際に読み上げるのはニュースや本、ウェブ記事といった書き言葉です。

もちろん、学習データに含まれていない言葉でも、文字から読みを推測できれば正しく読み上げられることがあります。しかし日本語では、同じ漢字でもほかの字との組み合わせや文脈によって読みが変わるため、この推測が特に難しくなります。例えば「時雨」を「しぐれ」と読むことは「時」と「雨」それぞれの読みを知っているだけでは分かりません。

冒頭の動画では話し言葉と書き言葉の語彙の差を氷山にたとえました。「自分」「本当」「昨日」など、音声データによく出てくる語は、いわば氷山の一角です。水面の下には「村社」や「通詞」のように、音声データにはほとんど出てこず、字面からも読みを推測しにくい語が数多く隠れています。

「村社」「書留」「通詞」などを含む文を 3 つの TTS モデルに読ませました。まずは青字の語に注目して、私たちのモデル（Ours）とその右隣のベースモデル（Qwen3-TTS-1.7B-Base）を聞き比べてみてください。

Ours は実音声に今回作成した合成音声（HTR Dataset）を加えて学習させたモデルです。右端はベースモデルを実音声だけで追加学習したモデルです。こうした語は実音声にあまり出てこないため、この追加学習だけでは読みを学ぶ機会が限られます。

| 語 | 文 | Ours (Base + 実音声 + HTR) | Base | Base + 実音声 | 
|---|---|---|---|---|

SpeechFreq-Yomi の全 15,150 文のうち、3 つのモデルで Ours だけが対象の語を正しく読めたのは 1,008 文でした。このデモでは、そのうちの 36 文と、常用漢字のベンチマークから選んだ 10 文の計 46 文を紹介しています。Ours の SpeechFreq-Yomi 全体での正答率は 96.6% でした。

Sakana AI の SpeechFreq-Yomi では、LLM-jp Corpus v4 から抜粋した文の空白や句読点、見出しなどを、読み上げ用に一部調整しました。詳しくは出典一覧と利用条件をご覧ください。

日本語版 Wikipedia16 文

各記事の執筆者による文章です。記事名から参照した版を開けます。各版のライセンスを併記し、著作権が生じる改変部分には CC BY-SA 4.0 を適用しています。

三が日

指宿市

羽二重

青空文庫11 文

GLOBIS University の aozorabunko-clean（CC BY 4.0）を使用しました。作品名から青空文庫の図書カードを開けます。

筆談太宰 治　水仙入力　柴田卓治 · 校正　高橋真也

一町宮本 百合子　夜寒入力　柴田卓治 · 校正　土屋隆

止して豊島 与志雄　不肖の兄入力　tatsuki · 校正　小林繁雄、門田裕志

即かず林 不忘　丹下左膳入力　小林繁雄、門田裕志 · 校正　花田泰治郎

〆切宮本 百合子　獄中への手紙入力　柴田卓治 · 校正　花田泰治郎

潮騒有島 武郎　星座入力　大野晋 · 校正　地田尚

庇山本 周五郎　樅ノ木は残った入力　特定非営利活動法人はるかぜ · 校正　富田晶子

鴎田中 英光　オリンポスの果実入力　大野晋 · 校正　伊藤時也

関脇橘 外男　雷嫌いの話入力　門田裕志 · 校正　仙酔ゑびす

柏手野村 胡堂　銭形平次捕物控入力　特定非営利活動法人はるかぜ · 校正　結城宏

祝儀坂口 安吾　明日は天気になれ入力　tatsuki · 校正　成宮佐知子

e-Gov法令検索4 文

デジタル庁の法令データを早稲田大学が整形した nlp-waseda/e\_gov（CC BY 4.0）から、Sakana AI が読み上げ用に抜粋・編集しました。

池沼自然公園法施行規則昭和三十二年厚生省令第四十一号

摂政皇室典範昭和二十二年法律第三号

指図書再生医療等製品の製造管理及び品質管理の基準に関する省令平成二十六年厚生労働省令第九十三号

前払金国土交通省設置法平成十一年法律第百号

SpeechFreq-Yomi のために作成した例文5 文

Sakana AI が評価用に作成しました。SpeechFreq-Yomi Evaluation License v1.0 が適用されます。

常用漢字10 文

Joyo Kanji Yomi Benchmark · © 2026 SB Intuitions

MIT License
Copyright (c) 2026 SB Intuitions
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

話し言葉と書き言葉の語彙の違いを調べるため、日本語の Podcast 24.7 万時間分の書き起こしと、書き言葉のコーパス LLM-jp Corpus v4 を比較しました。どちらも形態素解析器 Sudachi で単語に区切り、漢字を含む語（以下、漢字語）の出現回数を数えました。

**(a)** 漢字語の出現回数の合計をそろえて比べると、書き言葉に出てくる漢字語の種類は Podcast の書き起こしの 1.9 倍でした。比較する量を増やすほど差は開いていきます。**(b)** よく出てくる上位 1 万語を除くと、残りの語が漢字語全体に占める割合は、Podcast の書き起こしでは 5.2%、書き言葉ではその 2 倍以上の 11.5% でした。**(c)** 書き言葉のコーパスで 10 件以上の文書に登場する約 23 万種類の漢字語（人名を除く）のうち、51.1% は Podcast の書き起こしに一度も出てきませんでした。

このように、実音声の書き起こしと書き言葉の語彙には大きな差があります。そのため、音声とその書き起こしだけで学習した TTS は書き言葉に出てくる語の多くを学ぶ機会がほとんどありません。

音声データに足りない語を補うために、私たちは HTR（HardToRead）Dataset を作りました。ベースモデルが実際に読み間違えた語を含む文を書き言葉から集め、ルビで読みを指定して音声を合成したデータセットです。

学習データに足りない語の音声を合成で補うとして、TTS が読めるようになるには 1 語あたり何回分の合成音声が必要なのでしょうか。これを調べるため、同じ語の合成音声を繰り返し学習させ、その回数によって読みの正答率がどう変わるかを測りました。回数は 1 語あたり 0 回から 1,024 回まで変え、モデルの更新回数はどの条件でもそろえています。

対象には 2 種類の語、計 100 語を選びました。ひとつは「時雨（しぐれ）」や「雪崩（なだれ）」のように、漢字を一字ずつ読んでも単語の読みにならない熟字訓を中心とする難読語 30 語です。もうひとつは「強か（したたか）」や「蔑む（さげすむ）」のように、漢字をまれな読み方で使う 70 語です。評価では、学習に使っていない文を 1 語につき 1 文ずつ読ませ、目的の語を正しく読めた割合を正答率としました。

合成音声を使わない場合、正答率は 39.0% でした。1 語あたり 128 回学習させると 64.0%、384 回で 75.0% まで上がり、512〜1,024 回では 77.0〜78.0% でほぼ頭打ちになりました。1 語あたり約 500 回で正答率の伸びが鈍ったことから、大規模な音声合成では語と読みの組ごとに 600 文を目安にしました。書き言葉のコーパスから、その語が狙った読みで使われている文を集め、教師モデルに 1 文ずつ読み上げさせます。

ただし、ここに問題があります。補いたいのはモデルが読み間違える語なので、同じモデルに合成させても間違った読みの音声が増えるだけです。

そこで、**漢字にルビを振ったテキストを入力にとる教師モデル**を作りました。実音声の書き起こしに、音声から推定した読みを付けて学習させたもので、発音はルビのひらがなに従い、漢字はアクセントとイントネーションを決める手がかりとして使われます。ルビ付き教師モデルは、出現頻度の集計に使った実音声の書き起こしに一度も出てこない語でも 90.0% を正しく読みました。

教師モデルへの入力の例

ただし、\<r>しちけんしゃ|質権者\</r>の\<r>しょうだく|承諾\</r>を…

この教師モデルを使い、次の手順で HTR Dataset を作りました。

1. 書き言葉で 256 回以上出てくる一方、実音声の書き起こしでは 1,024 回以下しか出てこない語を主な候補とし、ベースモデルが実際に読み間違える語と読みの組を調べる。
2. 書き言葉のコーパスから、それぞれの語を含む文を 1 組あたり約 600 文ずつ集める。
3. 教師モデルに読み上げさせ、指定どおりの読みになっているか、繰り返しや途切れがないかを自動で検証する。

最終的に自動検証を通過した合成音声は 5,930 万発話、合計 13.9 万時間に上りました。これらの音声には語と読みの約 12.6 万組が含まれます。これが HTR Dataset です。最後に、この合成音声と実音声を合わせて TTS を学習させます。このとき教師モデルに与えたルビは取り除き、ルビのない文を入力として使います。

語が実音声の書き起こしにどれくらい出てくるかによって、TTS の読みの正確さはどう変わるのでしょうか。これを調べるため、私たちは日本語の読みの評価ベンチマーク SpeechFreq-Yomi を構築しました。

SpeechFreq-Yomi では実音声の書き起こしの一部を使って語の出現頻度を調べ、よく出る語から一度も出ない語までを同じ数ずつ集め、出現頻度ごとに TTS の読みの正答率を測ります。LLM-jp Corpus v4 に含まれる漢字語を、この書き起こしでの出現頻度に応じて 101 のグループに分けました。出現頻度の集計に使った書き起こしに一度も出てこない語を「未出現語（absent）」としています。各グループから語と読みの組を 50 組ずつ選び、1 組につき 3 文、合計 15,150 文を用意しました。下の図では出現頻度の近い 10 グループずつをまとめ、未出現語と合わせて 11 のグループで結果を示しています（左ほど珍しい語、右ほどよく出る語）。

評価では、各モデルが読み上げた音声を Kana-Whisper でかなに書き起こし、評価対象の語を正しく読めた文の割合を測りました。

よく出てくる語（図の右側）では、私たちのモデル（Ours）は商用モデルと拮抗する高い正答率を示しています。一方、まれな語になるほど（図の左に行くにつれて）モデル間の差が開き、Ours は Gemini 3.8 Flash TTS、Fish Audio Drama 3、ElevenLabs Eleven v4 Turbo、Sarashina2.2-TTS といった既存の TTS をすべて上回りました。

未出現語では、ベースモデルの正答率は 42.0% で、実音声だけで追加学習しても 50.0% にとどまりました。これに対し、合成音声も使って学習した私たちのモデルは、ルビを与えずに 92.0% の正答率を達成しました。これは Gemini 3.8 Flash TTS の 77.3% を大きく上回り、ルビ付き教師モデルの 90.0% と同程度の結果でした。また、合成対象の語では、正答率は実音声だけで追加学習した場合の 55.3% から 91.6% に向上し、2 位の Gemini 3.8 Flash TTS（82.5%）を 9.1 ポイント上回りました。

下の表に示すように、SpeechFreq-Yomi 全体でも私たちのモデルの正答率が 96.6% と最も高くなりました。さらに、Sarashina2.2-TTS の論文で提案された、常用漢字 2,136 字すべての読みを評価するベンチマーク（Joyo Kanji Yomi Benchmark）でも、95.6% と最も高い正答率を記録しました。HTR Dataset は単に難しい語を集めて合成したものではなく、ベースモデルが実際に読み間違えた語を選んで合成しています。そのため、まれな語に限らず、読みの能力全体の底上げにつながったと考えられます。

| モデル | SpeechFreq-Yomi |  |  |  |  | 常用漢字 ↑ | JSUT ↓ | 
|---|---|---|---|---|---|---|---|
|  | 全体 ↑ | 合成対象 ↑ | 対象外 ↑ | 未出現 ↑ | 最もまれ ↑ |  |  | 
| 既存の TTS |  |  |  |  |  |  |  | 
| Qwen3-TTS-1.7B-Base(日本語指定) | 86.0 | 42.5 | 92.8 | 46.0 | 64.9 | 78.3 | 3.72 | 
| Qwen3-TTS-0.6B-Base(日本語指定) | 83.1 | 40.3 | 89.9 | 45.3 | 62.4 | 74.1 | 23.21 | 
| Sarashina2.2-TTS | 87.7 | 73.4 | 89.9 | 60.0 | 73.0 | 90.4 | 3.71 | 
| Gemini 3.8 Flash TTS | 94.2 | 82.5 | 96.0 | 77.3 | 86.4 | 94.0 | 1.60 | 
| Gemini 3.8 Flash Lite TTS | 91.9 | 72.5 | 94.9 | 72.0 | 81.2 | 90.0 | 2.17 | 
| Fish Audio Drama 3 | 93.0 | 77.8 | 95.4 | 69.3 | 81.6 | 93.0 | 1.85 | 
| ElevenLabs Eleven v4 Turbo | 88.9 | 68.6 | 92.1 | 58.7 | 73.4 | 91.3 | 4.04 | 
| 私たちの学習(Qwen3-TTS-1.7B-Base から) |  |  |  |  |  |  |  | 
| ベースモデル (Qwen3-TTS-1.7B-Base) | 83.7 | 39.6 | 90.6 | 42.0 | 62.3 | 77.4 | 4.85 | 
| + 実音声 | 88.3 | 55.3 | 93.4 | 50.0 | 68.7 | 83.0 | 3.52 | 
| + 実音声 + HTR Dataset (Ours) | 96.6 | 91.6 | 97.3 | 92.0 | 92.1 | 95.6 | 1.50 | 

**SpeechFreq-Yomi と常用漢字ベンチマークでの読みの正答率（%）。**合成対象：論文で合成対象に分類した語を評価する文（2,052 文）。対象外：それ以外の文（13,098 文）。未出現：出現頻度の集計に使った実音声の書き起こしに一度も出てこない語（150 文）。最もまれ：頻度グループ 1（1,500 文）。常用漢字：Joyo Kanji Yomi Benchmark の読み正答率。JSUT は、かな表記での文字誤り率（K-CER、%）。低いほどよい。「日本語指定」は Qwen3-TTS を日本語モードに固定したもので、下の 3 行は言語を自動判定させている。

今回の手法でも、すべての読み間違いを解消できたわけではありません。個々の語の読みを繰り返し学習することで正答率は向上しましたが、そこで学んだ読み方を学習データに含まれない語にも応用できるかはまだ分かっていません。

今回の出現頻度の分析には、音声認識モデルが書き起こしの際に選ぶ表記の偏りも反映されています。実際に発話されている語でも、書き起こしにその表記が現れなければ、TTS はその表記と読みの対応を直接学ぶことができません。今回の手法では、書き言葉からこうした表記を含む文を集め、その音声を合成することで、学習データの偏りも補っています。詳しくは論文をご覧ください。

また、音声の自然さにも課題が残ります。今回の教師モデルではルビで読みを指定しながらも、漢字の情報を残すことで、アクセントやイントネーションの手がかりを与えています。しかし、今回の研究では読みの正確さに重点を置いており、音声の自然さについては十分に検証できていません。実際、合成音声には実音声に比べて、ゆっくり話すものや早口のものが少ない傾向が見られました。読みの正確さと自然で多様な話し方をいかに両立するかが、今後の課題です。

本研究では、話し言葉の音声だけでは TTS が学びにくい語を、書き言葉から補う方法を示しました。まず、大規模なコーパスの比較から、調査対象とした書き言葉の漢字語の約半数が実音声の書き起こしに一度も出てこないことを確かめました。次に、ルビ付き教師モデルでこうした語を含む文の音声を合成し、13.9 万時間の HTR Dataset を構築しました。この合成音声を実音声に加え、ルビのない文を入力として TTS を学習させると、集計に使った書き起こしに一度も出てこない語の正答率が 50.0% から 92.0% に上がりました。常用漢字の読みでも 95.6% と、比較した既存の TTS を上回りました。

読みを指定した音声合成やルビを使う方法は Sarashina2.2-TTS や Ruby-OPD などの先行研究でも試されています。本研究は話し言葉と書き言葉の語彙の差を大規模なデータで定量化し、その差を 13.9 万時間の合成音声で埋めることで、読みの精度が実際に上がることを示しました。

今回公開したモデルの重みと評価ベンチマーク SpeechFreq-Yomi が、日本語の TTS の読みの改善とその評価に役立てば幸いです。

本モデルの開発は、経済産業省とNEDOが実施する、国内の生成AIの開発力強化・社会実装を目的としたプロジェクト「GENIAC（Generative AI Accelerator Challenge）」の支援を受けて実施したものです。

Today, Sakana AI released the weights for a text-to-speech (TTS) model that excels at reading written Japanese aloud. We also released SpeechFreq-Yomi, a benchmark that evaluates pronunciation accuracy based on how often words occur in transcripts of spoken Japanese.

TTS models learn from what people say, but we often ask them to read what people write. In Japanese, many words that are familiar from books and newspapers rarely come up in conversation. The same kanji can have different readings depending on the characters around it. With few spoken examples to learn from, a model can struggle to work out how to pronounce a word from its spelling alone.

We used pronunciation guides called *ruby annotations* to show a teacher model how to read these words in context. The resulting 139,000 hours of synthetic speech make up the HardToRead (HTR) Dataset. We trained our TTS model on a mix of real and synthetic speech, using plain text without ruby annotations in both cases. Adding synthetic speech raised accuracy from 50.0% to 92.0% on words that never appeared in the transcript sample we used to count word frequencies. Our model also scored 95.6% on a benchmark for common-use kanji, the highest score among the systems we tested.

When we speak, we tend to reach for the first words that come to mind. When we write, we have time to choose them more carefully. Over many conversations and articles, those choices add up. Some words that readers see regularly in books and news stories hardly ever come up in conversation.

Modern TTS models learn how to pronounce words from large collections of recordings paired with transcripts. Much of that audio comes from conversations and other forms of spontaneous speech. Yet the texts we ask TTS models to read aloud often come from books, news stories, and websites.

A model can sometimes infer how to pronounce a word it has never heard. That’s especially tricky in Japanese, where the reading of a kanji can depend on both the surrounding characters and the context. Take 時雨 (*shigure*, “a passing shower”). Knowing how to read 時 (*toki*, “time”) and 雨 (*ame*, “rain”) individually won’t tell you how to read them together.

The iceberg in the opening video illustrates this gap. Words we hear often, like 自分 (*jibun*, “oneself”), 本当 (*hontō*, “really”), and 昨日 (*kinō*, “yesterday”), are just the tip of the iceberg. Below the surface are words like 村社 (*sonsha*, “village shrine”) and 通詞 (*tsūji*, “interpreter”). They rarely turn up in speech recordings, and their pronunciations are hard to guess from the characters alone.

We asked three models to read sentences containing words such as 村社 (*sonsha*), 書留 (*kakitome*), and 通詞 (*tsūji*). Listen for the words in blue. Start by comparing our model (Ours) with the base model immediately to its right, Qwen3-TTS-1.7B-Base.

We fine-tuned our model on a mix of real speech and the synthetic speech we created for this study (the HTR Dataset). For the model in the rightmost column, we fine-tuned the same base model on real speech alone. The highlighted words don’t often come up in the transcripts, so that model had few opportunities to learn how to pronounce them.

| Word | Sentence | Ours (Base + real speech + HTR) | Base | Base + real speech | 
|---|---|---|---|---|

In 1,008 of the 15,150 sentences in SpeechFreq-Yomi, our model was the only one of the three to pronounce the target word correctly. The 46 sentences in this demo include 36 of those examples and 10 from the Joyo Kanji Yomi Benchmark. Our model’s overall accuracy on SpeechFreq-Yomi was 96.6%.

For SpeechFreq-Yomi, Sakana AI selected excerpts from LLM-jp Corpus v4 and adjusted spacing, punctuation and headings where needed for speech synthesis. See the source credits and reuse notes.

Japanese Wikipedia16 sentences

Each title links to the revision by Japanese Wikipedia contributors used for that sentence. The license shown applies to that revision. Copyrightable edits to these excerpts are shared under CC BY-SA 4.0.

Aozora Bunko11 sentences

We used the aozorabunko-clean corpus from GLOBIS University (CC BY 4.0). Each title links to the work’s catalog entry.

筆談太宰 治　水仙Transcription by 柴田卓治 · Proofreading by 高橋真也

一町宮本 百合子　夜寒Transcription by 柴田卓治 · Proofreading by 土屋隆

止して豊島 与志雄　不肖の兄Transcription by tatsuki · Proofreading by 小林繁雄、門田裕志

即かず林 不忘　丹下左膳Transcription by 小林繁雄、門田裕志 · Proofreading by 花田泰治郎

〆切宮本 百合子　獄中への手紙Transcription by 柴田卓治 · Proofreading by 花田泰治郎

潮騒有島 武郎　星座Transcription by 大野晋 · Proofreading by 地田尚

庇山本 周五郎　樅ノ木は残ったTranscription by 特定非営利活動法人はるかぜ · Proofreading by 富田晶子

鴎田中 英光　オリンポスの果実Transcription by 大野晋 · Proofreading by 伊藤時也

関脇橘 外男　雷嫌いの話Transcription by 門田裕志 · Proofreading by 仙酔ゑびす

柏手野村 胡堂　銭形平次捕物控Transcription by 特定非営利活動法人はるかぜ · Proofreading by 結城宏

祝儀坂口 安吾　明日は天気になれTranscription by tatsuki · Proofreading by 成宮佐知子

e-Gov Law Search4 sentences

Sakana AI selected and formatted these excerpts from the Digital Agency of Japan’s law database via Waseda University’s nlp-waseda/e\_gov (CC BY 4.0).

Original SpeechFreq-Yomi examples5 sentences

Created for evaluation by Sakana AI under the SpeechFreq-Yomi Evaluation License v1.0.

Common-use kanji10 sentences

We used Whisper to transcribe 247,000 hours of Japanese podcasts and compared the transcripts with LLM-jp Corpus v4, a collection of written Japanese. We used Sudachi, a Japanese morphological analyzer, to split both collections into words. We then counted how often each word containing at least one kanji appeared. We’ll call these “kanji words.”

**(a)** For the same total number of kanji word occurrences, we found 1.9 times as many distinct kanji words in writing as in the transcripts. The gap widened as the samples grew.**(b)** Words outside the 10,000 most frequent accounted for 5.2% of all kanji word occurrences in the transcripts. In writing, that share was more than twice as high at 11.5%.**(c)** Of the roughly 230,000 distinct kanji words that appeared in at least ten written documents, excluding personal names, 51.1% never appeared in the transcripts.

Even with hundreds of thousands of hours of speech paired with transcripts, a TTS model gets very few chances to learn how to pronounce many of the words it will encounter in writing.

We built the HTR Dataset to supply those missing examples. We identified words the base model mispronounced, collected sentences containing those words from a corpus of written Japanese, and added ruby annotations to specify their intended readings.

Before generating speech at scale, we ran a small experiment to see how many examples our base model needed. We varied the number of times it heard each word in synthetic speech during training, from 0 to 1,024, while keeping the total number of training updates fixed.

We chose 100 words in two groups. The first group contained 30 difficult words. Most had readings that are hard to infer from the individual kanji, as in 時雨 (*shigure*, “a passing shower”) and 雪崩 (*nadare*, “avalanche”). The other 70 used uncommon readings of individual kanji, as in 強か (*shitataka*) and 蔑む (*sagesumu*). We tested each word in one sentence the model hadn’t seen during training and measured the percentage of words it pronounced correctly.

Without synthetic speech, the model scored 39.0%. Accuracy rose to 64.0% after 128 examples per word and 75.0% after 384. It leveled off at 77.0–78.0% between 512 and 1,024 examples. Since the gains slowed after about 500 examples, we aimed for 600 sentences per word–reading pair. We collected sentences that used each word with the intended reading. The teacher model then read them aloud one at a time.

There’s a catch, though. The words we need more examples of are precisely the ones the base model mispronounces. Asking it to generate those examples would give us more recordings of the same mistakes.

So we trained **a teacher model that can read text annotated with ruby**. In Japanese, ruby often takes the form of small hiragana characters printed above kanji to show how to read them. We inferred the readings from the original recordings and added them to the transcripts to train the teacher. The hiragana specify the pronunciation, while the kanji provide clues about pitch accent and intonation. With ruby, the teacher achieved 90.0% accuracy even on words absent from the transcript sample we used to measure word frequency.

Example input to the teacher model

Inside each pair of `<r>` tags, the reading comes first. For example, しちけんしゃ (*shichikensha*) tells the teacher how to read 質権者.

We used the teacher model to build the HTR Dataset in three steps.

1. **Find words the base model misreads.** We focused on words that appeared at least 256 times in written Japanese and at most 1,024 times in the transcripts. We then tested which word–reading pairs the base model got wrong.
2. **Collect sentences.** For each pair, we looked for about 600 sentences in LLM-jp that used the word with that reading.
3. **Generate and check the audio.** We had the teacher read the sentences aloud. We automatically checked the pronunciation of each target word and screened for problems such as repeated phrases or speech that cut off mid-sentence.

In all, 59.3 million utterances passed our checks. Together they make up the HTR Dataset, with 139,000 hours of speech covering roughly 126,000 word–reading pairs.

We then combined this synthetic speech with real speech to train our TTS model, the student. We removed the ruby annotations we had given the teacher, so the student learned from plain text paired with audio.

We built SpeechFreq-Yomi to evaluate how pronunciation accuracy varies with word frequency in spoken Japanese, from everyday words to those that never appeared in our transcript sample.

We counted how often kanji words from LLM-jp Corpus v4 appeared in a sample of transcripts from the recordings. We divided the words we found into 100 groups by frequency and put words that never appeared in the sample in a separate group, labeled *absent*. From each of the 101 groups, we selected 50 word–reading pairs and prepared three sentences per pair, for a total of 15,150 sentences.

In the figure below, we combined every ten adjacent frequency groups into one and kept the absent group separate. This gives us 11 groups, with the rarest words on the left and the most frequent on the right.

We used Kana-Whisper to transcribe each model’s speech in kana, which represent the sounds of Japanese. We measured the percentage of sentences in which the model pronounced the target word correctly.

For common words (right), our model performed about as well as the leading commercial systems. The farther left you look, the rarer the words and the wider the gap between models. Our model outperformed every other plain-text TTS system we tested on rare words, including Gemini 3.8 Flash TTS, Fish Audio Drama 3, ElevenLabs Eleven v4 Turbo, and Sarashina2.2-TTS.

For words absent from the transcript sample, the base model scored 42.0%. Fine-tuning on real speech alone brought that figure to 50.0%. Adding the HTR Dataset raised accuracy to 92.0% with plain text as input. That put our model well ahead of Gemini 3.8 Flash TTS (77.3%) and roughly on par with the teacher model (90.0%), which had the intended readings in its input.

We also looked at sentences containing words we had specifically targeted for synthesis. On those sentences, accuracy rose from 55.3% with real speech alone to 91.6% with the HTR Dataset added. That’s 9.1 percentage points ahead of the next best system, Gemini 3.8 Flash TTS (82.5%).

As the table shows, our model scored highest overall on SpeechFreq-Yomi (96.6%). It also ranked first at 95.6% on the Joyo Kanji Yomi Benchmark, which covers all 2,136 common-use kanji and was introduced in the Sarashina2.2-TTS paper. We selected words for synthesis by checking which ones the base model actually misread. That may help explain why the gains extended beyond rare words.

| Model | SpeechFreq-Yomi |  |  |  |  | Joyo ↑ | JSUT ↓ | 
|---|---|---|---|---|---|---|---|
|  | Overall ↑ | Targeted ↑ | Other ↑ | Absent ↑ | Rarest ↑ |  |  | 
| Existing TTS systems |  |  |  |  |  |  |  | 
| Qwen3-TTS-1.7B-Base (Japanese) | 86.0 | 42.5 | 92.8 | 46.0 | 64.9 | 78.3 | 3.72 | 
| Qwen3-TTS-0.6B-Base (Japanese) | 83.1 | 40.3 | 89.9 | 45.3 | 62.4 | 74.1 | 23.21 | 
| Sarashina2.2-TTS | 87.7 | 73.4 | 89.9 | 60.0 | 73.0 | 90.4 | 3.71 | 
| Gemini 3.8 Flash TTS | 94.2 | 82.5 | 96.0 | 77.3 | 86.4 | 94.0 | 1.60 | 
| Gemini 3.8 Flash Lite TTS | 91.9 | 72.5 | 94.9 | 72.0 | 81.2 | 90.0 | 2.17 | 
| Fish Audio Drama 3 | 93.0 | 77.8 | 95.4 | 69.3 | 81.6 | 93.0 | 1.85 | 
| ElevenLabs Eleven v4 Turbo | 88.9 | 68.6 | 92.1 | 58.7 | 73.4 | 91.3 | 4.04 | 
| Our experiments with Qwen3-TTS-1.7B-Base |  |  |  |  |  |  |  | 
| Base model (Qwen3-TTS-1.7B-Base) | 83.7 | 39.6 | 90.6 | 42.0 | 62.3 | 77.4 | 4.85 | 
| + real speech | 88.3 | 55.3 | 93.4 | 50.0 | 68.7 | 83.0 | 3.52 | 
| + real speech + HTR Dataset (Ours) | 96.6 | 91.6 | 97.3 | 92.0 | 92.1 | 95.6 | 1.50 | 

**Pronunciation accuracy (%) on SpeechFreq-Yomi and the Joyo Kanji Yomi Benchmark.** The first five scores are for SpeechFreq-Yomi. “Targeted” covers sentences testing words classified as synthesis targets in the paper (2,052 sentences). “Other” covers the remaining 13,098. “Absent” covers words missing from the transcript sample used to count frequencies (150 sentences). “Rarest” corresponds to group 1 (1,500 sentences). “Joyo” reports accuracy on the Joyo Kanji Yomi Benchmark. JSUT reports the character error rate in kana (K-CER, %). Lower is better. We set the language to Japanese for the first two Qwen3-TTS models and used automatic language detection for the last three rows.

Our approach hasn’t eliminated all reading errors. Repeated examples helped the model learn how to pronounce individual words. We don’t yet know how well it can apply what it learned to words missing from its training data.

Our word frequency estimates also reflect which spellings the speech recognition model favors. Even if a word comes up often in speech, a particular spelling may never appear in the transcripts. In that case, the TTS model never sees that spelling paired with its pronunciation when training on real speech. To help fill this gap, we find examples of these spellings in written Japanese and synthesize speech for the sentences that contain them. See our paper for details.

Naturalness is another open question. The teacher model uses ruby to determine the reading, while the original kanji provide clues about pitch accent and intonation. We focused on pronunciation accuracy and have yet to conduct a detailed evaluation of how natural the speech sounds. We also observed that the synthetic speech exhibited a narrower range of speaking rates, with fewer examples of very slow or very fast speech than in the original recordings. The challenge now is to make the speech sound more natural and varied while preserving the gains in accuracy.

Written Japanese can help us teach TTS models to read words they rarely hear. About half the distinct kanji words we studied in written Japanese never appeared in our transcripts of real speech. We collected sentences containing words the base model struggled with and used a ruby-guided teacher to turn them into 139,000 hours of synthetic speech. The result was the HTR Dataset.

We combined that speech with real recordings and trained our TTS model on plain text without ruby. For words absent from the transcript sample we used to measure frequency, adding synthetic speech raised accuracy from 50.0% to 92.0%. On common-use kanji, the model scored 95.6%, outperforming the other TTS systems we tested.

Previous studies on Sarashina2.2-TTS and Ruby-OPD explored how to guide pronunciation during synthesis and how to use ruby in TTS. We measured the vocabulary gap between spoken and written Japanese at scale and showed that generating speech to fill that gap improved pronunciation accuracy.

We hope that releasing our model weights and SpeechFreq-Yomi will help the research community develop and evaluate Japanese TTS systems with more accurate pronunciation.

GENIAC (Generative AI Accelerator Challenge) supported the development of this model. Japan’s Ministry of Economy, Trade and Industry (METI) and the New Energy and Industrial Technology Development Organization (NEDO) run GENIAC to strengthen Japan’s capacity to develop generative AI and encourage its adoption across society.

BIBTEX

```
@misc{asano2026hardtoread,
      title={Quantifying and Bridging the Spoken--Written Vocabulary Gap in Japanese TTS
             with Large-Scale Ruby-Guided Speech Synthesis},
      author={Hikaru Asano and Yotaro Kubo and So Kuroki},
      year={2026},
      eprint={2611.37197},
      archivePrefix={arXiv},
      url={https://arxiv.org/abs/2611.37197}
}
```
