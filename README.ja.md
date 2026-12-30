# sphinx-starwarsintro

[English](README.md) | 日本語

[![PyPI][pypi-badge]][pypi-link]
[![Python versions][versions-badge]][pypi-link]
[![CI][ci-badge]][ci-link]
[![Documentation status][rtd-badge]][rtd-link]
[![PyPI - Downloads][downloads-badge]][downloads-link]
[![License][license-badge]][license-link]

[pypi-badge]: https://img.shields.io/pypi/v/sphinx-starwarsintro.svg
[pypi-link]: https://pypi.org/project/sphinx-starwarsintro/
[versions-badge]: https://img.shields.io/pypi/pyversions/sphinx-starwarsintro.svg
[ci-badge]: https://github.com/takanory/sphinx-starwarsintro/actions/workflows/ci.yml/badge.svg?branch=main
[ci-link]: https://github.com/takanory/sphinx-starwarsintro/actions/workflows/ci.yml
[rtd-badge]: https://readthedocs.org/projects/sphinx-starwarsintro/badge/?version=latest
[rtd-link]: https://sphinx-starwarsintro.readthedocs.io/
[downloads-badge]: https://img.shields.io/pypi/dm/sphinx-starwarsintro.svg
[downloads-link]: https://pypistats.org/packages/sphinx-starwarsintro
[license-badge]: https://img.shields.io/pypi/l/sphinx-starwarsintro.svg
[license-link]: https://github.com/takanory/sphinx-starwarsintro/blob/main/LICENSE

スター・ウォーズ風のオープニングを、Sphinxのドキュメントと[sphinx-revealjs](https://github.com/attakei/sphinx-revealjs)のスライドに表示するSphinx拡張です。

エフェクトには、CDNから読み込む[starwarsintro.css](https://goboldlyforward.github.io/starwarsintro/)を使っています。JavaScriptは不要です。

**2027年は「スター・ウォーズ」公開50周年！** ドキュメントにもスライドにもオープニングを流して、世界中のファンと一緒に祝いましょう。

![冒頭の文字が現れ、ロゴが遠ざかって小さくなり、本文が星空の中を流れていく](docs/images/crawl-ja.gif)

## インストール

Python 3.11以降とSphinx 8以降が必要です。

```bash
pip install sphinx-starwarsintro
```

Markdownで書く場合は[MyST Parser](https://myst-parser.readthedocs.io/)、スライドを作る場合は[sphinx-revealjs](https://sphinx-revealjs.readthedocs.io/)もあわせてインストールします。

```bash
pip install myst-parser sphinx-revealjs
```

## 拡張を有効にする

`conf.py`に拡張機能を追加します。

```python
extensions = [
    "myst_parser",  # Markdownで書く場合のみ
    "sphinx_revealjs",  # スライドを作る場合のみ
    "sphinx_starwarsintro",
]
```

## オープニングを書く

`star-wars-intro`ディレクティブを使います。

Markdown:

````markdown
```{star-wars-intro}
:intro-text: 遠い昔　はるか彼方の銀河で…
:logo-image: logo.svg
:episode: エピソード4
:subtitle: 新たなる拡張

時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

スプリントのさなか、...
```
````

reStructuredText:

```rst
.. star-wars-intro::
   :intro-text: 遠い昔　はるか彼方の銀河で…
   :logo-image: logo.svg
   :episode: エピソード4
   :subtitle: 新たなる拡張

   時はライティングの時代。隠されたリポジトリからタイプする反乱軍の書き手たちは、邪悪な銀河帝国Webに対抗する最初のページを公開した。

   スプリントのさなか、...
```

日本語の段落は、途中で改行せずに1行で書いてください。改行すると、ブラウザによってはその位置に空白が入ります。

すべてのオプションとスライドの例は、[日本語のドキュメント](https://sphinx-starwarsintro.readthedocs.io/en/latest/japanese.html)を参照してください。

## ビルド

`sphinx-quickstart`が作る`Makefile`で、HTMLのドキュメントやスライドをビルドします。

```bash
make html
make revealjs
```

## 開発

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[docs,test]'
pytest
```

ドキュメントをビルドし、続けて、その中に埋め込むスライドの例をビルドします。

```bash
cd docs
make html
make revealjs
```

`docs/_build/html/index.html`を開くと、結果を確認できます。

SNS用の画像`docs/_static/og-*.png`は、`docs/og/card.html`からGoogle Chromeで作ります。カードやロゴを変えたら、フォントがそろっているmacOSで次のコマンドを実行し、画像をコミットします。

```bash
make og-images
```

## リリース

1. `src/sphinx_starwarsintro/__init__.py`の`__version__`と`CHANGELOG.md`を更新し、`main`にマージする
2. `v0.1.0`のように、`v`とバージョンをつなげたタグでGitHubのリリースを公開する。リリース用のワークフローが、パッケージをPyPIにアップロードする

## ライセンス

[MIT][license-link]です。starwarsintro.cssは[Go Boldly Forward](https://github.com/GoBoldlyForward/starwarsintro)が作成したもので、こちらもMIT Licenseです。

ロゴの`docs/images/logo.svg`と、ロゴを含む画像は、MIT Licenseの対象外です。文字の形は、Boba Fontsのフリーウェアフォント[Star Jedi](https://www.dafont.com/star-jedi.font)から変換したものです。「STAR WARS」の部分はスター・ウォーズのロゴを再現したもので、ロゴの権利はその所有者に帰属します。

これは非公式のファンプロジェクトです。LucasfilmおよびDisneyとは提携しておらず、承認も受けていません。Star WarsはLucasfilm Ltd.の商標です。

**フォースと共にあらんことを**
