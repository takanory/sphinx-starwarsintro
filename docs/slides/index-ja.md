---
orphan: true
---

# sphinx-starwarsintro

## 概要

**sphinx-starwarsintro**は、スター・ウォーズ風のオープニングをドキュメントやスライドに表示するSphinx拡張です。

このスライドは、<a href="https://sphinx-revealjs.readthedocs.io/" target="_blank">sphinx-revealjs</a>で使った例です。

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:lang: ja
:intro-text: 遠い昔　はるか彼方の銀河で…
:logo: SPHINX STAR WARS INTRO
:logo-image: ../images/logo.svg
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

スプリントのさなか、反乱軍の開発者たちは、帝国の究極のジェネレーター「デス・スフィンクス」の秘密のコードをフォークすることに成功した。Webサイトを丸ごと構築できるほどの力を持つツールである。

帝国の不吉な締め切りに追われながら、レイヤー姫はノートPCを手に故郷へ急ぐ。人々を救い、銀河に自由を取り戻すことのできる、フォークされたコードの守り手として....
```

## 基本の使い方<br>（タイトルなし）

### Markdown

````{code-block} markdown
## オープニング

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:logo-image: logo.svg
:episode: エピソード5
:subtitle: ビルドの逆襲

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは...
```
````

### reStructuredText

```{code-block} rst
オープニング
------------

.. revealjs-break::
   :notitle:

.. star-wars-intro::
   :logo-image: logo.svg
   :episode: エピソード5
   :subtitle: ビルドの逆襲

   反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは...
```

### オープニング

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:lang: ja
:logo: SPHINX STAR WARS INTRO
:logo-image: ../images/logo.svg
:episode: エピソード5
:subtitle: ビルドの逆襲

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、帝国軍は反乱軍の書き手たちを隠されたリポジトリから追い出し、銀河の果てまで追い回していた。

恐るべきリンク切れをかわしながら、ルーク・スカイライター率いるコントリビューターの一団は、ホスのリモートサーバーに新たな秘密のブランチを作った。

若きスカイライターを見つけ出すことに執念を燃やすシスの暗黒卿ダース・ビルダーは、何千ものエラーメッセージをターミナルの果てまで送り込んだ....
```

## タイトル付きの使い方

### Markdown

````{code-block} markdown
## 最後のエピソード

```{star-wars-intro}
:height: 580px
:logo-image: logo.svg
:episode: エピソード6
:subtitle: ドキュメントの帰還

ルーク・スカイライターは、故郷のリポジトリ「タトゥイーン」に戻り、...

だがルークは知らない。...
```
````

### reStructuredText

```{code-block} rst
最後のエピソード
----------------

.. star-wars-intro::
   :height: 580px
   :logo-image: logo.svg
   :episode: エピソード6
   :subtitle: ドキュメントの帰還

   ルーク・スカイライターは、故郷のリポジトリ「タトゥイーン」に戻り、...

   だがルークは知らない。...
```

### 最後のエピソード

```{star-wars-intro}
:lang: ja
:height: 580px
:logo: SPHINX STAR WARS INTRO
:logo-image: ../images/logo.svg
:episode: エピソード6
:subtitle: ドキュメントの帰還

ルーク・スカイライターは、故郷のリポジトリ「タトゥイーン」に戻り、友人フォント・ソロを卑劣なギャング、ジャバドック・ザ・ハットの魔の手から救い出そうとしている。

だがルークは知らない。銀河帝国Webが、恐るべきデス・スフィンクスをもしのぐ新たなジェネレーターの開発を、ひそかに始めていたことを。

完成すれば、この究極のジェネレーターは、銀河に自由を取り戻そうと奮闘する小さな集団である反乱軍の書き手たちに、確実な破滅をもたらすだろう....
```

## もっと知りたい方へ

詳しい使い方は、ドキュメントにあります。\
<a href="https://sphinx-starwarsintro.readthedocs.io/en/latest/japanese.html" target="_blank">sphinx-starwarsintro.readthedocs.io</a>

気に入ったら、GitHubでスターをお願いします ⭐

<a class="github-button" href="https://github.com/takanory/sphinx-starwarsintro" data-icon="octicon-star" data-size="large" data-show-count="true" aria-label="Star takanory/sphinx-starwarsintro on GitHub">Star</a>

<script async src="https://buttons.github.io/buttons.js"></script>
