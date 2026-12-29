---
og:description: sphinx-starwarsintroの日本語ドキュメント。使い方、すべてのオプション、スライドでの例をまとめています。
---

# sphinx-starwarsintro（日本語）

<script>document.documentElement.lang = "ja";</script>

```{star-wars-intro}
:intro-text: 遠い昔、はるか彼方の銀河で…
:logo-image: images/logo.svg
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

スプリントのさなか、反乱軍の開発者たちは、帝国の究極のジェネレーター「デス・スフィンクス」の秘密のコードをフォークすることに成功した。Webサイトを丸ごと構築できるほどの力を持つツールである。

帝国の不吉な締め切りに追われながら、レイヤー姫はノートPCを手に故郷へ急ぐ。人々を救い、銀河に自由を取り戻すことのできる、フォークされたコードの守り手として....
```

スター・ウォーズ風のオープニングを、Sphinxのドキュメントと[sphinx-revealjs](https://github.com/attakei/sphinx-revealjs)のスライドに表示するSphinx拡張です。ページを再読み込みすると、上のオープニングをもう一度再生します。

:::::{dropdown} 上のオープニングのソース

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:intro-text: 遠い昔、はるか彼方の銀河で…
:logo-image: images/logo.svg
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

スプリントのさなか、反乱軍の開発者たちは、帝国の究極のジェネレーター「デス・スフィンクス」の秘密のコードをフォークすることに成功した。Webサイトを丸ごと構築できるほどの力を持つツールである。

帝国の不吉な締め切りに追われながら、レイヤー姫はノートPCを手に故郷へ急ぐ。人々を救い、銀河に自由を取り戻すことのできる、フォークされたコードの守り手として....
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :intro-text: 遠い昔、はるか彼方の銀河で…
   :logo-image: images/logo.svg
   :episode: エピソード4
   :subtitle: 新たなる拡張

   時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

   スプリントのさなか、反乱軍の開発者たちは、帝国の究極のジェネレーター「デス・スフィンクス」の秘密のコードをフォークすることに成功した。Webサイトを丸ごと構築できるほどの力を持つツールである。

   帝国の不吉な締め切りに追われながら、レイヤー姫はノートPCを手に故郷へ急ぐ。人々を救い、銀河に自由を取り戻すことのできる、フォークされたコードの守り手として....
```
:::
::::
:::::

- オープニングは、1つのディレクティブで書けます。reStructuredTextとMarkdownの両方に対応しています。
- 同じディレクティブを、HTMLのドキュメントとスライドの両方で使えます。
- JavaScriptは不要です。表示効果には[starwarsintro.css](https://goboldlyforward.github.io/starwarsintro/)を使っています。

このページには、使い方、[オプション](#オプション)、[スライドの例](#スライドの例)をまとめています。CDNを使わない方法などは、英語の{doc}`configuration`を参照してください。

## 使い方

### インストール

Python 3.11以降とSphinx 8以降が必要です。

```{code-block} bash
pip install sphinx-starwarsintro
```

Markdownで書く場合は[MyST Parser](https://myst-parser.readthedocs.io/)、スライドを作る場合は[sphinx-revealjs](https://sphinx-revealjs.readthedocs.io/)もインストールします。

```{code-block} bash
pip install myst-parser sphinx-revealjs
```

### 拡張を有効にする

使う拡張を`conf.py`に追加します。

```{code-block} python
extensions = [
    "myst_parser",  # Markdownで書く場合のみ
    "sphinx_revealjs",  # スライドを作る場合のみ
    "sphinx_starwarsintro",
]
```

### オープニングを書く

`star-wars-intro`ディレクティブを使います。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:logo: SPHINX
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :logo: SPHINX
   :episode: エピソード4
   :subtitle: 新たなる拡張

   時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、...
```
:::
::::

本文は必須です。複数の段落、強調、リンクなど、通常の記法を使えます。そのほかは、すべて[オプション](#オプション)で指定します。

日本語の段落は、途中で改行せずに1行で書いてください。改行すると、ブラウザによってはその位置に空白が入ります。

HTMLのドキュメントでは、オープニングはページを読み込んだときに始まります。スクロールして見える位置に来たときではありません。ページの上のほうに置き、1ページに1つだけ使ってください。スライドでは、そのスライドを表示したときに始まります。

### ビルド

`sphinx-quickstart`が作る`Makefile`で、HTMLのドキュメントやスライドをビルドします。

```{code-block} bash
make html
make revealjs
```

## オプション

`star-wars-intro`ディレクティブのオプションは、すべて省略できます。以下の例は、アニメーションの途中の一場面を表示しています。**再生**を押すと、最初から再生します。

| オプション | 説明 | 既定値 |
| --- | --- | --- |
| [`intro-text`](#冒頭の文字) | 最初に表示する青い文字 | 表示しない |
| [`logo`](#ロゴ) | ロゴの文字、または画像の代替テキスト | 表示しない |
| [`logo-image`](#ロゴ) | ロゴ画像のパス | 表示しない |
| [`episode`](#見出し) | 見出しの1行目 | 表示しない |
| [`subtitle`](#見出し) | 見出しの2行目 | 表示しない |
| [`duration`](#速さ) | 本文が流れる秒数 | `120` |
| [`height`](#高さ) | オープニングの高さ | `480px`、スライドでは`700px` |
| [`align`](#文字揃え) | 本文の揃え方 | `justify` |
| [`class`](#クラスと名前) | 追加するCSSクラス | なし |
| [`name`](#クラスと名前) | 参照用の名前 | なし |

### 冒頭の文字

`intro-text`は、ロゴと本文の前に表示する青い文字です。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:intro-text: 遠い昔、はるか彼方の銀河で…

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :intro-text: 遠い昔、はるか彼方の銀河で…

   時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、...
```
:::
::::

:::::{div} demo
:style: "--at: 1s"

::::{div}
```{star-wars-intro}
:intro-text: 遠い昔、はるか彼方の銀河で…

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

スプリントのさなか、反乱軍の開発者たちは、帝国の究極のジェネレーター「デス・スフィンクス」の秘密のコードをフォークすることに成功した。Webサイトを丸ごと構築できるほどの力を持つツールである。

帝国の不吉な締め切りに追われながら、レイヤー姫はノートPCを手に故郷へ急ぐ。人々を救い、銀河に自由を取り戻すことのできる、フォークされたコードの守り手として....
```
::::
:::::

### ロゴ

ロゴは、本文が流れる前に遠くへ縮んでいきます。`logo`は文字を表示します。空白で区切った単語ごとに改行でき、長い単語は幅に収まるように小さくなります。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:logo: SPHINX DOCS

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :logo: SPHINX DOCS

   反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、...
```
:::
::::

:::::{div} demo
:style: "--at: 2.6s"

::::{div}
```{star-wars-intro}
:logo: SPHINX DOCS

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、帝国軍は反乱軍の書き手たちを隠されたリポジトリから追い出し、銀河の果てまで追い回していた。

恐るべきリンク切れをかわしながら、ルーク・スカイライター率いるコントリビューターの一団は、ホスのリモートサーバーに新たな秘密のブランチを作った。

若きスカイライターを見つけ出すことに執念を燃やす悪の卿ダース・ビルダーは、何千ものエラーメッセージをターミナルの果てまで送り込んだ....
```
::::
:::::

`logo-image`は、文字の代わりに画像を表示します。パスの書き方は`image`ディレクティブと同じです。ドキュメントからの相対パスか、`/`で始めた場合はソースディレクトリからのパスになります。`logo`も指定すると、画像の代替テキストになります。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:logo: SPHINX STAR WARS INTRO
:logo-image: images/logo.svg

ルーク・スカイライターは、卑劣なギャング、ジャバドック・ザ・ハットの魔の手から...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :logo: SPHINX STAR WARS INTRO
   :logo-image: images/logo.svg

   ルーク・スカイライターは、卑劣なギャング、ジャバドック・ザ・ハットの魔の手から...
```
:::
::::

:::::{div} demo
:style: "--at: 2.6s"

::::{div}
```{star-wars-intro}
:logo: SPHINX STAR WARS INTRO
:logo-image: images/logo.svg

ルーク・スカイライターは、卑劣なギャング、ジャバドック・ザ・ハットの魔の手から友人フォント・ソロを救い出すため、故郷のリポジトリ、タトゥイーンに戻ってきた。

だがルークは知らない。銀河帝国Webが、最初の恐るべきデス・スフィンクスをもしのぐ新たなジェネレーターの開発を、ひそかに始めていたことを。

完成すれば、この究極のジェネレーターは、銀河に自由を取り戻そうと奮闘する少数の反乱軍の書き手たちに、確実な破滅をもたらすだろう....
```
::::
:::::

画像は横長のものを使ってください。縦長の画像は、上下が切れることがあります。

### 見出し

`episode`と`subtitle`は、本文の上に中央揃えで表示する2行です。片方だけでも使えます。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :episode: エピソード4
   :subtitle: 新たなる拡張

   時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、...
```
:::
::::

:::::{div} demo demo-2
:style: "--at: 12s"

::::{div}
両方

```{star-wars-intro}
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

スプリントのさなか、反乱軍の開発者たちは、帝国の究極のジェネレーター「デス・スフィンクス」の秘密のコードをフォークすることに成功した。Webサイトを丸ごと構築できるほどの力を持つツールである。

帝国の不吉な締め切りに追われながら、レイヤー姫はノートPCを手に故郷へ急ぐ。人々を救い、銀河に自由を取り戻すことのできる、フォークされたコードの守り手として....
```
::::

::::{div}
`subtitle`のみ

```{star-wars-intro}
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

スプリントのさなか、反乱軍の開発者たちは、帝国の究極のジェネレーター「デス・スフィンクス」の秘密のコードをフォークすることに成功した。Webサイトを丸ごと構築できるほどの力を持つツールである。

帝国の不吉な締め切りに追われながら、レイヤー姫はノートPCを手に故郷へ急ぐ。人々を救い、銀河に自由を取り戻すことのできる、フォークされたコードの守り手として....
```
::::
:::::

### 速さ

`duration`は、本文が流れる時間です。秒数を整数で指定し、小さいほど速くなります。既定値は120秒で、幅が720px以下の画面では100秒です。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:duration: 60

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :duration: 60

   反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、...
```
:::
::::

次の2つは、同じ時点の表示です。

:::::{div} demo demo-2
:style: "--at: 10s"

::::{div}
`:duration: 60`

```{star-wars-intro}
:duration: 60

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、帝国軍は反乱軍の書き手たちを隠されたリポジトリから追い出し、銀河の果てまで追い回していた。

恐るべきリンク切れをかわしながら、ルーク・スカイライター率いるコントリビューターの一団は、ホスのリモートサーバーに新たな秘密のブランチを作った。

若きスカイライターを見つけ出すことに執念を燃やす悪の卿ダース・ビルダーは、何千ものエラーメッセージをターミナルの果てまで送り込んだ....
```
::::

::::{div}
既定値

```{star-wars-intro}

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、帝国軍は反乱軍の書き手たちを隠されたリポジトリから追い出し、銀河の果てまで追い回していた。

恐るべきリンク切れをかわしながら、ルーク・スカイライター率いるコントリビューターの一団は、ホスのリモートサーバーに新たな秘密のブランチを作った。

若きスカイライターを見つけ出すことに執念を燃やす悪の卿ダース・ビルダーは、何千ものエラーメッセージをターミナルの果てまで送り込んだ....
```
::::
:::::

### 高さ

`height`は、オープニングの高さです。`px`などの単位を必ず付けてください。単位のない数字は効きません。幅は、常に使える幅いっぱいになります。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:height: 300px

ルーク・スカイライターは、卑劣なギャング、ジャバドック・ザ・ハットの魔の手から...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :height: 300px

   ルーク・スカイライターは、卑劣なギャング、ジャバドック・ザ・ハットの魔の手から...
```
:::
::::

:::::{div} demo demo-2
:style: "--at: 9s"

::::{div}
`:height: 300px`

```{star-wars-intro}
:height: 300px

ルーク・スカイライターは、卑劣なギャング、ジャバドック・ザ・ハットの魔の手から友人フォント・ソロを救い出すため、故郷のリポジトリ、タトゥイーンに戻ってきた。

だがルークは知らない。銀河帝国Webが、最初の恐るべきデス・スフィンクスをもしのぐ新たなジェネレーターの開発を、ひそかに始めていたことを。

完成すれば、この究極のジェネレーターは、銀河に自由を取り戻そうと奮闘する少数の反乱軍の書き手たちに、確実な破滅をもたらすだろう....
```
::::

::::{div}
既定値（`480px`）

```{star-wars-intro}

ルーク・スカイライターは、卑劣なギャング、ジャバドック・ザ・ハットの魔の手から友人フォント・ソロを救い出すため、故郷のリポジトリ、タトゥイーンに戻ってきた。

だがルークは知らない。銀河帝国Webが、最初の恐るべきデス・スフィンクスをもしのぐ新たなジェネレーターの開発を、ひそかに始めていたことを。

完成すれば、この究極のジェネレーターは、銀河に自由を取り戻そうと奮闘する少数の反乱軍の書き手たちに、確実な破滅をもたらすだろう....
```
::::
:::::

### 文字揃え

`align`には`left`、`center`、`justify`のいずれかを指定します。本文だけに効き、見出しは中央揃えのままです。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:align: center
:episode: エピソード5
:subtitle: ビルドの逆襲

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :align: center
   :episode: エピソード5
   :subtitle: ビルドの逆襲

   反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、...
```
:::
::::

:::::{div} demo demo-3
:style: "--at: 18s"

::::{div}
`left`

```{star-wars-intro}
:align: left
:episode: エピソード5
:subtitle: ビルドの逆襲

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、帝国軍は反乱軍の書き手たちを隠されたリポジトリから追い出し、銀河の果てまで追い回していた。

恐るべきリンク切れをかわしながら、ルーク・スカイライター率いるコントリビューターの一団は、ホスのリモートサーバーに新たな秘密のブランチを作った。

若きスカイライターを見つけ出すことに執念を燃やす悪の卿ダース・ビルダーは、何千ものエラーメッセージをターミナルの果てまで送り込んだ....
```
::::

::::{div}
`center`

```{star-wars-intro}
:align: center
:episode: エピソード5
:subtitle: ビルドの逆襲

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、帝国軍は反乱軍の書き手たちを隠されたリポジトリから追い出し、銀河の果てまで追い回していた。

恐るべきリンク切れをかわしながら、ルーク・スカイライター率いるコントリビューターの一団は、ホスのリモートサーバーに新たな秘密のブランチを作った。

若きスカイライターを見つけ出すことに執念を燃やす悪の卿ダース・ビルダーは、何千ものエラーメッセージをターミナルの果てまで送り込んだ....
```
::::

::::{div}
`justify`（既定値）

```{star-wars-intro}
:align: justify
:episode: エピソード5
:subtitle: ビルドの逆襲

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、帝国軍は反乱軍の書き手たちを隠されたリポジトリから追い出し、銀河の果てまで追い回していた。

恐るべきリンク切れをかわしながら、ルーク・スカイライター率いるコントリビューターの一団は、ホスのリモートサーバーに新たな秘密のブランチを作った。

若きスカイライターを見つけ出すことに執念を燃やす悪の卿ダース・ビルダーは、何千ものエラーメッセージをターミナルの果てまで送り込んだ....
```
::::
:::::

### クラスと名前

`class`はCSSクラスを追加します。`name`を付けると、オープニングへリンクできます。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
```{star-wars-intro}
:class: small-text
:name: opening
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、...
```

[オープニング](#opening)を見てください。
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
.. star-wars-intro::
   :class: small-text
   :name: opening
   :episode: エピソード4
   :subtitle: 新たなる拡張

   時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、...

:ref:`オープニング <opening>` を見てください。
```
:::
::::

たとえば次のCSSは、このオープニングの本文を小さくします。本文の文字は80pxで、幅が720px以下の画面では35pxです。このCSSは、小さい画面の表示を変えません。

```{code-block} css
@media screen and (min-width: 721px) {
  .star-wars-intro.small-text .main-content {
    font-size: 48px;
  }
}
```

`_static/custom.css`として保存し、`conf.py`に追加します。

```{code-block} python
html_static_path = ["_static"]
html_css_files = ["custom.css"]
```

:::::{div} demo demo-2
:style: "--at: 14s"

::::{div}
`:class: small-text`

```{star-wars-intro}
:class: small-text
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

スプリントのさなか、反乱軍の開発者たちは、帝国の究極のジェネレーター「デス・スフィンクス」の秘密のコードをフォークすることに成功した。Webサイトを丸ごと構築できるほどの力を持つツールである。

帝国の不吉な締め切りに追われながら、レイヤー姫はノートPCを手に故郷へ急ぐ。人々を救い、銀河に自由を取り戻すことのできる、フォークされたコードの守り手として....
```
::::

::::{div}
既定値

```{star-wars-intro}
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

スプリントのさなか、反乱軍の開発者たちは、帝国の究極のジェネレーター「デス・スフィンクス」の秘密のコードをフォークすることに成功した。Webサイトを丸ごと構築できるほどの力を持つツールである。

帝国の不吉な締め切りに追われながら、レイヤー姫はノートPCを手に故郷へ急ぐ。人々を救い、銀河に自由を取り戻すことのできる、フォークされたコードの守り手として....
```
::::
:::::

スライドでは、代わりに`revealjs_static_path`と`revealjs_css_files`を使います。

## スライドの例

<iframe src="slides/ja.html" title="スライドの例" allowfullscreen
  style="width: 100%; aspect-ratio: 960 / 700; border: 0"></iframe>

スライドをクリックすると、矢印キーで移動できます。<a href="slides/ja.html">スライドだけのページ</a>でも開けます。

星空は、画面の縦横比にかかわらず、画面全体に広がります。

### スライドのタイトルを表示しない

スライド全体をオープニングに使うには、`:notitle:`を付けた`revealjs-break`の後に書きます。タイトルは、オープニングの前の独立したスライドに表示されます。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
## オープニング

```{revealjs-break}
:notitle:
```

```{star-wars-intro}
:episode: エピソード5
:subtitle: ビルドの逆襲

反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
オープニング
------------

.. revealjs-break::
   :notitle:

.. star-wars-intro::
   :episode: エピソード5
   :subtitle: ビルドの逆襲

   反乱軍の書き手たちにとって暗黒の時代である。デス・スフィンクスは非推奨になったものの、...
```
:::
::::

### スライドのタイトルを表示する

既定の高さの700pxは、スライド全体の高さです。タイトルの下に置くと位置が下がりすぎ、ロゴも中央からずれます。両方が収まるように`height`を指定してください。

::::{tab-set}
:sync-group: markup

:::{tab-item} Markdown
:sync: md

````{code-block} markdown
## タイトル付き

```{star-wars-intro}
:height: 580px
:episode: エピソード6
:subtitle: ドキュメントの帰還

ルーク・スカイライターは、卑劣なギャング、ジャバドック・ザ・ハットの魔の手から...
```
````
:::

:::{tab-item} reStructuredText
:sync: rst

```{code-block} rst
タイトル付き
------------

.. star-wars-intro::
   :height: 580px
   :episode: エピソード6
   :subtitle: ドキュメントの帰還

   ルーク・スカイライターは、卑劣なギャング、ジャバドック・ザ・ハットの魔の手から...
```
:::
::::

`revealjs_script_conf`でスライドの高さを変えた場合も、`height`を指定してください。

### オープニングが始まるタイミング

オープニングは、そのスライドを表示したときに始まります。スライドに戻るたびに、最初から再生します。

---

これは非公式のファンプロジェクトです。LucasfilmおよびDisneyとは提携しておらず、承認も受けていません。Star WarsはLucasfilm Ltd.の商標です。
