BITCON MAP JAPAN
# Bitcoin Map Japan

日本国内の **ビットコイン決済対応店舗** を地図上で探せる Web アプリケーションです。  
新しく店舗情報を登録したユーザーは、店舗が承認されると **Lightning Network 経由で sats（サトシ）による報酬** を受け取ることができます。

> ※ sats（サトシ）は、Bitcoin の最小単位です（1 BTC = 100,000,000 sats）。

---

## 目次

- [概要](#概要)
- [コンセプト](#コンセプト)
- [主な機能](#主な機能)
- [システム構成 / Tech Stack](#システム構成--tech-stack)
- [ディレクトリ構成（例）](#ディレクトリ構成例)
- [インストールとセットアップ](#インストールとセットアップ)
  - [前提条件](#前提条件)
  - [環境変数](#環境変数)
  - [セットアップ手順](#セットアップ手順)
- [開発用サーバの起動](#開発用サーバの起動)
- [Lightning 報酬フロー](#lightning-報酬フロー)
- [セキュリティと注意事項](#セキュリティと注意事項)
- [今後のロードマップ](#今後のロードマップ)
- [ライセンス](#ライセンス)

---

## 概要

**Bitcoin Map Japan** は、日本でビットコイン決済が利用できる店舗・サービスを  
地図ベースで直感的に探せる Web アプリケーションです。

- 「近くでビットコインが使えるお店を知りたい」
- 「自分の店が Bitcoin / Lightning 対応なので、もっと知ってほしい」
- 「Bitcoin / Lightning ユーザーに向けたプロモーションがしたい」

といったニーズに応えることを目的としています。

---

## コンセプト

1. **Bitcoin 決済に対応している店舗情報を整理して見える化**
2. **ユーザー参加型（店舗情報の投稿・更新・フィードバック）**
3. 店舗情報の投稿・更新へのインセンティブとして  
   **Lightning Network で sats 報酬を付与**

特に「店舗情報を登録してくれた人」がモチベーションを維持できるよう、  
**承認された投稿に対して Lightning で少額の sats を送る仕組み**を持っています。

---

## 主な機能

- 日本地図上での **ビットコイン決済対応店舗のピン表示**
- **都道府県 / カテゴリ / キーワード** によるフィルタリング
- 店舗詳細ページ
  - 店舗名
  - 住所 / アクセス情報
  - 営業時間（任意）
  - 取り扱い決済手段（On-chain / Lightning / 両方 など）
  - 店舗オーナーからのコメント
- ユーザーによる **新規店舗の投稿フォーム**
- 投稿された店舗情報の **運営側による審査・承認フロー**
- 承認完了後、投稿ユーザーへ **Lightning Network で sats 報酬を送金**
  - ユーザーは Lightning アドレス または LNURL / インボイスを登録

※一部機能は実装状況に応じて有効 / 準備中となります。

---

## システム構成 / Tech Stack

実装想定（Flask ベース）の例です。実際の構成に合わせて調整してください。

- **Backend**
  - Python 3.x
  - Flask（Web フレームワーク）
  - Jinja2（テンプレートエンジン）

- **Frontend**
  - HTML / CSS / JavaScript
  - 地図ライブラリ（Leaflet.js など）  
    ※Google Maps / OpenStreetMap 等と組み合わせて利用可能

- **Database**
  - 開発環境: SQLite（`example.db` など）
  - 本番環境: PostgreSQL / MySQL などへの移行を想定

- **Bitcoin / Lightning**
  - Lightning Network ノードまたは Lightning サービスへの接続
  - ユーザーの Lightning アドレス / LNURL / Invoice への送金処理

---

## ディレクトリ構成（例）

実際のプロジェクト構成に合わせて更新してください。

```text
bitcoin-map-japan/
  ├─ app.py                 # Flask アプリ本体（エントリーポイント）
  ├─ requirements.txt       # Python 依存パッケージ一覧
  ├─ README.md              # このファイル
  ├─ .gitignore
  ├─ example.db             # 開発用 SQLite DB（本番では別 DB を使用）
  ├─ templates/             # HTML + Jinja2 テンプレート
  │    ├─ base.html         # 共通レイアウト
  │    ├─ index.html        # トップ / 地図画面
  │    └─ detail.html       # 店舗詳細
  └─ static/                # 静的ファイル
       ├─ css/
       │    └─ style.css
       ├─ js/
       │    └─ main.js
       └─ img/
            └─ ...          # アイコン / ロゴなど

