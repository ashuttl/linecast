<div align="center">

# linecast

**天気、潮汐、太陽、月、地図、そしてプラネタリウムを、ターミナルで。『The Old Farmer's Almanac』とミニテルの出会い。**

[![Tests](https://github.com/ashuttl/linecast/actions/workflows/test.yml/badge.svg)](https://github.com/ashuttl/linecast/actions/workflows/test.yml)
[![PyPI](https://img.shields.io/pypi/v/linecast)](https://pypi.org/project/linecast/)
[![Python](https://img.shields.io/pypi/pyversions/linecast)](https://pypi.org/project/linecast/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

<a href="https://terminaltrove.com/linecast/" title="linecast on Terminal Trove, the $HOME of all things in the terminal"><img src="https://cdn.terminaltrove.com/media/badges/tool_of_the_week/svg/terminal_trove_tool_of_the_week_green_on_dark_grey_bg.svg" alt="Terminal Trove Tool of The Week" height="36"></a>

[English](README.md) | 日本語

</div>

この日本語版は英語版READMEの要約です。全文と最新の内容は[英語版](README.md)にあります。

![Omarchyのデスクトップに並んだlinecast。メイン州ウェストブルックの天気とその一年、ポートランドのレーダーと潮汐、アイスランド語で表示したレイキャビクの一年の日照](screenshots/hero.png)

linecastは、無料で公開されているデータを使う、7つのターミナルアプリです。Pythonで書かれ、macOS・Linux・Windowsで動きます。どれもリアルタイムに更新され、マウスでも操作できます。色はターミナルのテーマに従い、アカウントもAPIキーも要りません。SSH越しでも、tmuxの中でも使えます。

| コマンド | 表示するもの |
| --- | --- |
| `linecast weather` | 現在の天気と予報、46か国の公式警報、過去の天気を月・年で見る表示 |
| `linecast sunshine` | 今日の太陽が空を渡る軌跡と、一年を通じた昼の長さ |
| `linecast moon` | その場所から見た月相、月の出と月の入り、ひと月の暦 |
| `linecast sky` | 星、星座、惑星、月、天の川を映すプラネタリウム |
| `linecast tides` | 一日・ひと月・一年の潮汐と、その潮を動かすもの |
| `linecast radar` | 世界中の気象レーダーをアニメーション表示 |
| `linecast maps` | 街路地図、地形、経路案内、今の昼夜と雲を映した地球儀 |

**[インストール](#インストール) · [使い方](#使い方) · [日本語で](#日本語で) · [設定](#設定) · [貢献するには](#貢献するには)**

## インストール

[Homebrew](https://brew.sh/)で:

```sh
brew install linecast
```

または[uv](https://docs.astral.sh/uv/)で:

```sh
uv tool install linecast
```

`pipx install linecast` と `pip install linecast` も使えます。コミュニティによるパッケージが[AUR](https://aur.archlinux.org/packages/linecast)と[nixpkgs](https://search.nixos.org/packages?channel=unstable&show=linecast)（今のところunstableチャンネル）にもあります。linecastにはPython 3.10以降が必要です。

何もインストールせずに試すには:

```sh
uvx linecast weather
```

Python 3.10以降があれば、curlでも試せます。[`get.sh`](get.sh)がマシンにあるPythonを探し、それでlinecastを実行します:

```sh
curl -sL https://raw.githubusercontent.com/ashuttl/linecast/main/get.sh | sh
```

これで `weather` が開きます。行末の `sh` を `sh -s sunshine` にすると別のツールが開き、`sh -s -- --metric` ならフラグを渡せます。

ファイルとして持ち歩くなら、最新の[リリース](https://github.com/ashuttl/linecast/releases/latest)から `linecast.pyz` をダウンロードし、`python3 linecast.pyz weather` で実行できます。macOSやLinuxでは、`chmod +x linecast.pyz` で実行可能にし、`linecast` に改名してPATHの通ったディレクトリに置くこともできます。新しいリリースは週に1回確認します。更新も管理したい場合は、パッケージマネージャーを使ってください。

<details>
<summary><strong>Windowsでは</strong></summary>

Windows Terminalを使ってください。Git Bashとminttyでは、リアルタイム表示ではなく静止した出力になります。アイコンは絵文字ですが、Nerd Fontを設定していれば `linecast icons nerd` で切り替えられます。

</details>

## 使い方

どのコマンドも、[場所を保存する](#設定)までは、IPアドレスから推定した場所で開き、リアルタイムに更新されます。キー操作は `?` で表示されます。`weather` と `tides` では、地名をクリックするか `l` を押すと、最近の場所に切り替えたり、別の場所を検索したりできます。

コマンドをそのまま、あるいはフラグ付きで試してみてください:

```sh
linecast weather --location "kyoto"
linecast radar --location 44.35,-68.22
linecast sky --culture hawaiian --location molokai
linecast sunshine --year --location "vostok station"
linecast moon --lang zh
linecast tides --station "Burntcoat Head"
linecast maps --view terrain --location "new zealand"
linecast maps --from "477 congress street 04101" --to "portland head light" --profile bike
linecast maps --view now
```

`--print` を付けると、静止した1フレームを出力します。weather、sunshine、moon、sky、tidesには、生データを出す `--json` と、ステータスバー用の `--oneline` もあります。`linecast weather --prose` は予報の文章を出力し、`--oneline` を加えると、その前に現在の天気を1行で添えます。

シェル起動時の表示には、例えば `linecast moon --width 80 --height 20` や `linecast weather --width 100% --height 50%` を使えます。サイズは文字の列数・行数、または端末サイズに対する割合で指定し、`--print` も有効にします。詳しくは[表示サイズの設定](docs/configuration.md#print-sizing)（英語）をご覧ください。

`weather` では `v` で予報、月表示、年表示を切り替えます。月表示は今月から始まり、縦に日、横に時刻を並べて、1時間ごとの気温と日の出・日の入りを描きます。`m` で過去10年の平均との比較に切り替え、ポインタを合わせると数値を確認できます。矢印キーやスクロールで過去10年と今年をたどり、スペースか `n` で今月に戻ります。詳しくは[月表示の説明](docs/weather-month.md)（英語）をご覧ください。

`linecast weather --month` で気温の月表示、`--month-departure` で平均との比較を直接開けます。`--year` は各日の最高・最低気温と月ごとの降水量を過去10年と比較し、`c` で配色を切り替えます。月・年表示や潮汐の `--makeup` は `--print` と併用できますが、`--json`、`--oneline`、`--prose` には対応していません。

radarでは `c` で気温、`W` で風を重ねます。地図にポインタを合わせると、その地点の気温と風速を確認できます。

moon、sunshine、mapsでは `t` で周囲の文字を隠し、`--no-text` でその状態から開けます。sunshineは場所と時刻を残し、mapsは十字マークも隠します。`linecast maps --view now` は昼夜と雲を映した地球儀を、文字と地名を隠してゆっくり回します。`r` で回転を止めたり再開したりできます。地上まで拡大すると文字と地名は自然に戻り、昼夜と雲は大陸の縮尺を越えて拡大するにつれて消えていきます。

linecastは色をターミナルの配色から取ります。アプリを開いたまま配色を変えると、アプリは新しい色で描き直されます。これは同じデスクトップを、Omarchyの10のテーマで順に表示したものです:

![同じデスクトップを、明るいものと暗いものを含むOmarchyの10のテーマで。テーマが変わるたびに、各アプリが新しい色で描き直される](screenshots/themes.gif)

配色はOmarchyのテーマでなくてもかまいません。これは、ターミナルアプリ[Herdr](https://herdr.dev)をMac OS 9の見た目にする[Sosumi](https://github.com/ashuttl/sosumi)の中のlinecastです:

![Mac OS 9のウィンドウに並んだ3つのペイン。メイン州ウェストブルックの天気、ポートランドの潮汐、日の出。プラチナのグレーとビットマップフォントで、上にメニューバー、横にスペースとエージェントのパレットがある](screenshots/sosumi.png)

tmuxの中では、tmux 3.6以降が必要です。それより古いtmuxはターミナルの色を中継しないため、linecastは組み込みの固定パレットを使います。また、配色の変更がtmuxを通って届くのは、ターミナルがその変更をtmuxに知らせる場合だけです。知らせないターミナルでは、デタッチしてアタッチし直すと新しい色になります。どちらのパレットが使われているかは、`linecast doctor` で確かめられます。

各アプリのスクリーンショットは[英語版README](README.md#the-apps)に、それぞれのアプリのさまざまな状態は[docs/gallery.md](docs/gallery.md)にあります。

## 日本語で

ターミナルの言語が日本語なら、linecastは日本語で話します。そうでないときは、次のいずれかで日本語にできます:

```sh
linecast language ja            # 既定を日本語に
linecast weather --lang ja      # 今回だけ
export LINECAST_LANG=ja         # 環境変数で。保存した設定より優先されます
```

日本語では、風速を気象庁と同じm/sで表示します（ヤード・ポンド法ではmph）。`linecast wind` で `km/h`、`mph`、ノット（`kn`）にも変えられます。

日本では、`weather` の警報も `tides` の潮位表も気象庁から届きます。潮汐は `v` でひと月、一年、その場所の潮を動かすものへと切り替わり、`--month`、`--year`、`--makeup` で直接開けます。ひと月の表示では昼間の最も低い潮を探せます。一年と潮を動かすものの表示には、通年の予測がある観測点が必要です。

`moon` は月相に旧暦の日付を添え、その夜を十六夜、立待月、居待月、寝待月、更待月などの名で呼びます。今の二十四節気、次の節気を迎える日、次の十五夜までの日数も示します。`v` を押すか `--month` で開くと、ひと月の月相と十五夜などの行事を暦で見られます。`sunshine --hours japanese` は、通常の時刻のとなりに江戸の不定時法を表示します。

<p align="center">
  <img src="screenshots/weather-kyoto.png" width="49%" alt="京都の天気、日本語で">
  <img src="screenshots/moon-okinawa.png" width="49%" alt="沖縄の月、日本語で。十六夜、旧暦八月十六日">
</p>

![2026年9月の月の暦を日本語で。25日に十五夜があり、ポインタをその日に置いている](screenshots/moon-calendar.png)

![東京の潮を動かすものを日本語で。1日2回の潮と1日1回の潮を、2026年10月、2026年、2016年から2034年にわたって示している](screenshots/tides-makeup-tokyo.png)

## 設定

設定コマンドは、引数なしで現在の値を表示し、値を渡すと保存し、`auto` で既定に戻します。

| 設定 | 値 | 今回だけ |
| --- | --- | --- |
| `linecast location` | `set "Kyoto"`、`set 35.01,135.77`、`search 地名` | `--location` |
| `linecast language` | [対応言語](docs/languages.md)のいずれか | `--lang` |
| `linecast units` | `metric`、`imperial` | `--metric`、`--imperial` |
| `linecast wind` | `km/h`、`m/s`、`mph`、`kn` | `--wind-units` |
| `linecast clock` | `12`、`24` | `--12h`、`--24h` |
| `linecast dewpoint` | `off`、`on` | `--dewpoint` |
| `linecast week` | `monday`、`sunday`、`saturday` | `--week-start` |
| `linecast calendar` | `japanese`、`chinese`、`hebrew`、… | `--calendar` |
| `linecast culture` | `chinese`、`hawaiian`、`norse`、… | `--culture` |
| `linecast hours` | `japanese`、`halachic`、`roman`、… | `--hours` |
| `linecast icons` | `nerd`、`emoji`、`plain` | `--icons` |
| `linecast dates` | `gregorian`、`solar-hijri` | |
| `linecast digits` | `latin`、`native` | |

ほかの言語や伝統で見たアプリ。モントリオールの天気はカナダのフランス語で、レイキャビクの10月はアイスランドの暦で、ヒロの月はハワイの暦で、沖縄の月は日本語で、1月の空はハワイの星の名前と、地平線に沿ったスター・コンパスで表示しています:

![もう一つのデスクトップ。カナダのフランス語で表示したモントリオールの天気、ポインタをFyrsti vetrardagur（冬の最初の日）に置いたアイスランド語の2026年10月、アクアの夜のヒロの月、十六夜の沖縄の月、そして南を向き、地平線にハワイのスター・コンパスを並べた空](screenshots/languages.png)

場所を保存しないと、linecastはIPアドレスから場所を推定します。VPNやSSH越しでは大きくずれることがあります。

ペルシア語（`fa`）、ウルドゥー語（`ur`）、ヘブライ語（`he`）、アラビア語（`ar`）、アムハラ語（`am`）は試験的で、母語話者による確認を待っています。ペルシア語はGhostty、Alacritty、footで確認済みですが、macOSのターミナルとiTerm2ではうまく表示されません。ウルドゥー語、ヘブライ語、アラビア語は、各ターミナルでの確認も必要です。詳しくは[言語の説明](docs/languages.md#persian-and-right-to-left-text)（英語）をご覧ください。

暦は[docs/calendars.md](docs/calendars.md)、時刻法は[docs/hours.md](docs/hours.md)、星空の伝統は[docs/cultures.md](docs/cultures.md)、環境変数は[docs/configuration.md](docs/configuration.md)、データの出典とクレジットは[docs/sources.md](docs/sources.md)にあります（いずれも英語）。

## 貢献するには

質問、要望、アイデアは[Discussions](https://github.com/ashuttl/linecast/discussions)へ。プルリクエストも歓迎です。どんな変更が合うか、どのブランチから始めるか、テストの実行方法は[CONTRIBUTING.md](CONTRIBUTING.md)（英語）にあります。この日本語訳への修正も歓迎します。

## 系譜

<p align="center">
  <img src="screenshots/minitel-terminatel-258.jpg" width="380" alt="3615 LINECAST">
</p>

<p align="center"><em>先行技術。</em></p>

Telic-Alcatelのビデオテックス端末が天気を描いています。1990年ごろ。写真は[minitel-alcatel.fr](https://www.minitel-alcatel.fr/)の収蔵品から。

## ライセンス

[MIT](LICENSE)
