# ヨーロッパの世界遺産と世界ジオパーク

高校生向けの学習教材です。ヨーロッパの世界遺産（458件）とユネスコ世界ジオパーク（115地域）を、地図・国・時代・種類・テーマから探せます。精選物件（世界遺産97件、ジオパーク50地域）には、解説・見どころ・行き方の目安・写真・関連リンクがあります。

公開ページ：https://ma-jin-kun.github.io/euroheritage/

## ファイル

- `index.html` … 教材のページ本体
- `data/sites.js` … 物件のデータ（名前、位置、分類、概要、解説、行き方、リンク、写真の情報）
- `data/map.js` … 地図の形（Natural Earth をもとに作成）
- `flags/` … 国旗（flag-icons、MITライセンス）
- `photos/` … 写真（Wikimedia Commons）。`photos/list.json` に一覧があります
- `tools/fetch_photos.py` と `.github/workflows/photos.yml` … 写真を Wikimedia Commons から取得して `photos/` に保存する仕組み

## 写真について

写真は Wikimedia Commons の自由なライセンス（クリエイティブ・コモンズ、パブリックドメインなど）のものです。撮影者とライセンスは、ページの各写真の下に表示しています。`photos/` にファイルがないときは、Wikimedia Commons から直接表示します。

## データの時点

- 世界遺産：2026年7月の第48回世界遺産委員会まで
- 世界ジオパーク：2026年4月時点
- 行き方の所要時間、リンク：2026年12月に作成・確認
