# リリースログ（バージョン・ビルド番号の履歴）

バージョン／ビルド番号が動いたら**その場で**ここに追記する。運用ルールは
グローバルスキル `release-log` を参照。新しいものが上。

- **ビルドしただけ**と**配信した**は必ず区別する
- 秘密情報（APIキー・Issuer ID・証明書）は書かない

---

## 2.4.0 (build 27) — 2026-11-30 · TestFlight（「…」を左上へ戻す・アップロード完了）

**ヘッダーの「…」を左上に戻した**（build 25 で右上へ移動、build 26 でカプセル化したが、
実機で触って「左上の方が良い」との判断）。見た目・アイコンは build 24 以前と同じ。

- ホームのヘッダー: 左=「…」（丸い `SoftIconButton`）、右=歯車。build 24 以前と同じ配置
- 使われなくなった `SoftIconPill` / `SoftPillIcon` は削除
- `SoftHeader` のタイトル配置（`CustomMultiChildLayout` で中央＋はみ出し回避）は**残す**。
  左右が同じ幅なので結果は従来どおり画面中央だが、重なり対策として有効

**配信**: App Store Connect へアップロード成功（2026-11-30、`UPLOAD SUCCEEDED`、
Delivery UUID `73ca5ed8-57e9-441c-98e8-945932910314`）。警告は build 24 と同じ SDK 90725 のみ。
**状態**: TestFlight アップロード済み。**build 27 を 2.4.0 に紐付け済み**（App Store 提出待ち）。
analyze 0 issues / 変更部分のテスト6件グリーン（soft_header_test）。

**App Store 提出の準備（2026-12-01 実施・Claude が ASC API で代行）**：
- リリースノート（whatsNew）を 2.4.0 の内容に差し替え（2.3.0 の文面が残っていた）。
  アイコン刷新・CSV 不具合修正に加え、**無料版に広告が入ったことを明記**した
  （黙って広告を入れたと受け取られないようにするため）
- 宣伝用テキストの「48種」→「**56種**」（アイコン刷新で実数が変わったため）
- **スクリーンショットを4枚に差し替え**（旧5枚は削除）。旧版は絵文字アイコンが写っており実態と違っていた。
  ホーム／分析／カレンダー／支払い履歴を新プリセットアイコンで撮り直し（1320×2868・iPhone 16 Pro Max）。
  プレミアム画面は旧版も問題なかったが、枚数を絞って差し替えた
- 撮影の一時変更（デモデータ9件・プリセットアイコン・初期タブ固定・通知バナー抑止・初回支払日を5か月前）は
  **すべて revert 済み**（`git status` クリーン・analyze 0 を確認）
- 審査連絡先・著作権表記・年齢レーティングは設定済みを確認

**審査提出（2026-12-01・Claude が ASC API で実行）**：
`POST /v1/reviewSubmissions` → `reviewSubmissionItems` に 2.4.0 を追加 → `PATCH submitted=true`。
reviewSubmission `7c96628f-d54c-476f-84f8-788c782b7663`。
**2.4.0 は WAITING_FOR_REVIEW（審査待ち）。`releaseType=AFTER_APPROVAL`（承認後に自動配信）。**
提出対象のコードは `db1f8c0`（build 27 の実体）＝タグ `v2.4.0`。

※ 提出操作は開発者ではなく Claude が行う方針（2026-12-01 に指示。自動メモリ `claude-submits-for-review` 参照）。

## 2.4.0 (build 26) — 2026-11-29 · TestFlight（ヘッダーのカプセル化・アップロード完了）

build 25 のヘッダーを見て、2つのアイコンを**1つのトラック型カプセル**（`SoftIconPill`）にまとめた。
円2つ（96pt）より狭い 80pt になり、タイトルを画面中央に戻せる余地ができた。

- `SoftIconPill` / `SoftPillIcon` を追加。影はカプセルだけが持ち、中のアイコンは平ら（各40pt幅）
- `SoftHeader` のタイトル配置を `CustomMultiChildLayout` に変更。**画面中央**に置き、
  左右スロットに当たるぶんだけ寄せる（狭い画面では左に寄り、最後は ellipsis）。
  歯車だけの他タブは従来どおり画面中央のまま
- `actions` は使わず `trailing` にカプセルを渡す形にした（build 25 で入れた `actions` は削除）

**配信**: App Store Connect へアップロード成功（2026-11-29、`UPLOAD SUCCEEDED`、
Delivery UUID `934f1e0c-468f-4d32-89a9-ad2804ed6f32`）。警告は build 24 と同じ SDK 90725 のみ。
**状態**: TestFlight アップロード済み（Apple の処理待ち）。App Store には未提出。
analyze 0 issues / 変更部分のテスト8件グリーン（soft_header_test・quick_add_sheet_test）。

## 2.4.0 (build 25) — 2026-11-29 · TestFlight（build 24 の UI 修正版・アップロード完了）

build 24 を実機で見て出た2点の UI 修正。バージョンは未提出の 2.4.0 のまま、ビルド番号だけ上げた。

- **ホームのヘッダー**：「…」メニューを左上から**右上・歯車の左隣**へ移動（ホームのみ）。
  `SoftHeader` に `actions` を追加。右側が広くなるぶん、タイトルは左右アイコンの間で中央寄せ
  （狭い画面では縮小して重ならない）。他タブのヘッダーは変更なし。
- **かんたん追加シート**：「手入力する」をボタン1個分（56pt）下げた。一覧の下端に余白を足し、
  最後の行（固定費）がボタンに隠れない位置までスクロールできるようにした。

**配信**: App Store Connect へアップロード成功（2026-11-29、`UPLOAD SUCCEEDED`、
Delivery UUID `f0a77c65-aa37-44ee-996f-dbbc0f70ed9c`）。警告は build 24 と同じ SDK 90725 のみ。
**状態**: TestFlight アップロード済み（Apple の処理待ち）。App Store には未提出。
analyze 0 issues / 変更部分のテスト4件グリーン（quick_add_sheet_test・soft_header_test）。

## 2.4.0 (build 24) — 2026-11-29 · TestFlight（アップロード完了）

**広告（AdMob）を再有効化した最初のビルド。** 無料会員のみホーム下部にバナー、プレミアムは非表示。

- **広告（AdMob）**：本番 App ID `…~3870376401` / バナー `home_banner`。広告 SDK は起動時ではなく
  **無料会員の画面にバナー枠が載った時点**で UMP 同意 → ATT → `MobileAds.initialize`。
  プレミアムは SDK を起動しない（同意画面も ATT も出ない）。`google_mobile_ads` 5.3.1 固定。
  Info.plist に `NSUserTrackingUsageDescription` と Google 推奨 `SKAdNetworkItems` 50件。
- **CSVエクスポートが無反応だった不具合を修正**：iOS 26 から iPhone でも共有シートがポップオーバーに
  なり、share_plus 10.x は `sharePositionOrigin` が無いと例外を返してシートを出さない。旧コードは
  位置を渡さず例外も捕まえていなかった（iPhone 17 / iOS 26.3 シミュレーターで再現・修正を確認）。
  アプリ内の共有4か所すべてに `shareOriginOf(context)` を適用（CSV／テンプレート／シェア／ご意見）。
- **プリセットアイコン56種を刷新**：線画スケッチ風 →「ぷっくりフラット」（平らな面＋一段濃い厚み＋白いつや）。
  サービス対応・色・ファイル名・ロゴ非使用の方針は不変なので、保存済みのアイコン設定はそのまま新しい絵になる。

**ストア側の準備（2026-11-29 完了）**：app-ads.txt 公開（`murakami-kaito-dev.github.io`）／
AdMob の GDPR 同意メッセージ公開／プライバシーポリシーに AdMob を追記／ASC「App のプライバシー」を広告込みに更新・公開／
マーケティング URL を設定（app-ads.txt の検出に必要。公開後に App Store ページへ反映）。

**配信**: App Store Connect へアップロード成功（2026-11-29 20:00 JST、`UPLOAD SUCCEEDED`、
Delivery UUID `4b8b9205-9ba6-48fb-bc81-6d507c6caebf`、40.6MB）。
`ios/scripts/upload_to_appstore.sh` 一発で完了（2.3.1 でハマった署名エラーは再発せず、
`flutter build ipa --release` がそのまま通った）。
警告1件：`SDK version issue (90725)` — iOS 26.2 SDK でのビルド。
**2027年4月以降は iOS 27 SDK（Xcode 27）以降が必須**になるという将来の予告で、今回の配信には影響しない。

**状態**: TestFlight アップロード済み（Apple の処理待ち。通常 5〜30 分で TestFlight に出る）。
**App Store には未提出**。実機で CSV エクスポートの共有シート／新アイコン／無料状態のバナー表示を
確認してから、別途提出する（提出したら `v2.4.0` タグを付けて push）。
analyze 0 issues / テスト 28件グリーン（変更部分のみ）。

## 2.3.1 (build 23) — 2026-11-19 · TestFlight のみ（期限切れの差し替え）

公開中の 2.3.0 と**同じコード**。TestFlight のビルドが 90 日で期限切れになったため上げ直し。
2.3.0 は公開済みでトレインが閉じており同じバージョンでは受け付けないため、パッチ番号だけ 2.3.1 に上げた（App Store には未提出）。

**署名の注意（今回ハマった点）**：`flutter build ipa` は「Team Provisioning Profile が署名証明書 Apple Development: Created via API を含まない」で archive 失敗。
`flutter build ios --release --config-only` → `xcodebuild archive` と `xcodebuild -exportArchive`（`destination=upload`）に
`-allowProvisioningUpdates -authenticationKeyPath/-ID/-IssuerID`（Admin の ASC API キー）を付けると、プロファイルが自動更新されて通る。

**配信**: TestFlight 内部グループ「自分のみ」（処理 VALID、IN_BETA_TESTING）
**状態**: TestFlight 配布中

## 2.3.0 (build 22) — 2026-08-20 · App Store Connect（審査中・再提出／TestFlightにも同ビルド）

**このビルドが v2.3.0 の審査対象**（build 21 は下記の手入力ボタン調整を含まないため取りやめ、
build 22 に載せ替えて再提出）。かんたん追加＋カレンダー改修に加え、以下の手入力ボタン調整を含む。

- かんたん追加シートの「手入力する」を**フローティング（ホバー様）**にして上方へ移動
- ボタンは全幅の SoftButton 形状（位置は `bottom = 画面高×0.16 − 40` に微調整）
- ボタン色を**テーマカラー（アクセント色）に追従**（従来は白固定だった）

**配信**: App Store Connect にアップロード（Delivery UUID `d2b9341b-4dd1-4524-9b5f-8b1d343600ea`）。
build 22 処理 VALID → 既存 2.3.0 バージョンに build 22 を紐付け（build 21 から差し替え）→
再提出（reviewSubmission `5102eff1…`。最終 submit が 500 で一度失敗 → 冪等に再試行し成功）。
タグ `v2.3.0`（build 22 コミットへ付け直し）
**状態**: **WAITING_FOR_REVIEW（審査中）**。`releaseType=AFTER_APPROVAL`（承認後に自動配信）。
analyze 0 / test 102件グリーン。build 21 は審査取りやめ（公式リリースには存在しない）

## 2.3.0 (build 21) — 2026-08-19 · App Store Connect（審査中・TestFlightにも同ビルド）

**このビルドが v2.3.0 の審査対象**（TestFlight にも同ビルドが載る）。build 19/20 の
カレンダー改修に、**「かんたん追加」機能**を加えたもの。

- **「＋」を「かんたん追加」シートに変更**。人気サブスク20件（公式価格つき）＋固定費8件を
  タイルで並べ、タップ→プラン選択（固定費は金額入力）→追加、で 名前・通貨(JPY)・色・
  プリセットアイコン・**通知(1日前/3日前の9:00)**・開始日(今日・変更可) まで自動設定。
  一覧に無いものは「手入力する」から従来フォームへ。上限チェックは従来どおり前段で適用
- **クイック追加カタログをサーバー配信**（GitHub 公開リポジトリ `submana-catalog` の
  catalog.json）。価格改定は JSON を push するだけで全ユーザーに反映（アプリ更新不要）。
  取得失敗時は 前回取得値→同梱アセット の二段フォールバック。詳細は
  [architecture.md](architecture.md) の「クイック追加カタログ」
- 固定費8種のスケッチ風アイコンを追加

**配信**: App Store Connect にアップロード（Delivery UUID `2bde503a-cb01-44dd-a374-ed82cbf42585`）。
build 21 処理 VALID → **旧 2.2.1 の版枠を 2.3.0 に転用**（取りやめ後の DEVELOPER_REJECTED 枠を
再利用。ASC は保留中バージョンを1つしか持てないため）→ What's New 設定＋プロモは 2.2.0 引き継ぎ →
build 21 紐付け → 審査提出（reviewSubmission `a8ab6562…`）。タグ `v2.3.0`
**状態**: **WAITING_FOR_REVIEW（審査中）**。`releaseType=AFTER_APPROVAL`（承認後に自動配信）。
analyze 0 / test 102件グリーン。TestFlight にも build 21 が載る

### ⚠️ v2.2.1 (build 18) は申請取りやめ（公式リリースには存在しない）

v2.2.1 (build 18)（セッション復元/ホイールハプティック/起動画像の色段差解消）は
2026-08-19 に**審査提出したが、同日 開発者都合で取りやめ**（この v2.3.0 に内容ごと
巻き取って一本化するため）。**App Store で公開されることはない**。
タグ `v2.2.1` はコード追跡用に**残置**するが、公式リリースには対応しない旨をここに明記
（タグ注釈にも同旨を追記済み）。2.2.1 の3機能は build 19/20/21 の系譜に含まれている。

## 2.3.0 (build 20) — 2026-08-19 · TestFlight

build 19 に、カレンダーのスクロール操作性の修正を加えたもの（バージョンは据え置き）。

- **fix**: カレンダーの上からでも画面全体を上下スクロールできるように
  （`availableGestures` を `horizontalSwipe` に限定。既定の `all` は縦スワイプを
  表示形式切替として横取りするが、月表示のみのため何も起きずスクロールを妨げていた）。
  前後月の横スワイプは従来どおり

**配信**: TestFlight にアップロード（Delivery UUID `a00cd155-d42e-4e97-a01a-1bf20e37d81e`）。
検証・アップロードとも `SUCCEEDED with no errors`
**状態**: 審査未提出（TestFlight で確認中）。analyze 0 / test 95件グリーン

## 2.3.0 (build 19) — 2026-08-19 · TestFlight

- **カレンダーの日付セルにサービス名チップを表示**（色ドットを置換）。「いつ・何が」支払われるか
  一瞥で分かるようにした。アイテム色の淡い地＋濃い文字、長い名前は末尾 `…` 省略、
  1日3件以上は2件＋「+N」。下部の選択日一覧は従来どおり。実装 `widgets/day_payment_chips.dart`
  （検証時に比較したアイコン案・週表示案は不採用として削除）

**配信**: TestFlight にアップロード（Delivery UUID `f6bbeabb-4e75-47fd-9e1f-3a0fbb3a4399`）。
検証・アップロードとも `SUCCEEDED with no errors`
**状態**: 審査未提出（TestFlight で実データ確認 → 問題なければ審査提出）。
analyze 0 / test 95件グリーン
**メモ**: 2.2.1 (build 18) が審査中のため、そのトレインに build を足さず 2.3.0 に上げた
（2.2.1 承認時にトレインが閉じ、同版の追加ビルドが使えなくなるのを避けるため）

## 2.2.1 (build 18) — 2026-08-19 · App Store Connect（審査中）

2.2.0 の直後に出す小改修（UX 3点）。

- **セッション復元**: iOS のメモリ圧力 kill（jetsam）後の再起動で、最後に開いていた
  タブと編集途中の入力（下書き）に自動復帰（30分の鮮度窓つき）。詳細は
  [architecture.md](architecture.md) の `sessionRestoreProvider`
- **ホイールに選択ハプティック**: 時刻・日前・カスタム周期の3ホイールでカリカリと振動
- **起動画像の色段差を解消**: アイコンの白背景を起動画面の背景色 #ECE9E2 に正規化

**配信**: App Store Connect にアップロード（Delivery UUID `ae467ff4-c8ae-414a-829a-b021cf588349`）。
build 18 処理 VALID → バージョン 2.2.1 作成 → What's New 設定＋プロモは 2.2.0 から引き継ぎ →
build 18 紐付け → 審査提出（reviewSubmission `49b555e1…`）。タグ `v2.2.1` = `8062058`
**状態**: **WAITING_FOR_REVIEW（審査中）**。`releaseType=AFTER_APPROVAL`（承認後に自動配信）。
analyze 0 / test 91件グリーン。購入経路コードは 2.2.0 から差分ゼロ（公開中の版と同一）

## 2.2.0 (build 17) — 2026-08-18 · App Store（公開済み・旧版）

build 16 の内容に、通知ルール上限の整理を加えて申請した版。**ユーザー向けの目玉は
「通知バッジ」＋「プリセットアイコン48種」**（アイコン48種は v2.1.0 提出後・build 16 で
初めてビルドに載ったもので、**公開中の 2.1.0 には入っていない**）。

- 通知バッジ（build 16 と同じ。[notifications.md](notifications.md) 参照）
- プリセットアイコン48種・「アイコンから選ぶ」・解約ガイドのアイコン表示（build 16 と同じ）
- **通知ルールの上限を 99 → 5 件**に変更し、`notifyRuleLimit(bool isPremium)`（引数を
  使っていない紛らわしい API）を削除して定数参照に整理。6件目はダイアログで通知
  （プレミアム制限ではない。ストア文面には記載しない方針）

**配信**: App Store Connect にアップロード（Delivery UUID `05a94f1c-ef80-447e-8098-af3db2caaf67`）。
ビルド処理 VALID → バージョン 2.2.0 作成 → What's New／プロモーションテキストを新機能向けに
差し替え（説明文・キーワード・サポートURL は 2.1.0 から引き継ぎ）→ build 17 紐付け →
審査提出（reviewSubmission `0daaf64f…`）。タグ `v2.2.0`
**状態**: **公開済み（`READY_FOR_SALE`）**。2026-08-19 に承認・自動配信を ASC API で確認 → その後 2.2.1 を提出
**⚠️ 禁忌チェック**: 購入経路コードは 2.1.0 から差分ゼロ（公開中の版と同一）。デバッグ導線は
`kDebugMode` ガード済（`settings_screen.dart`）。共有リンク `6799400490` 確認済。
analyze 0 / test 86件グリーン / プライバシーマニフェスト同梱を IPA 内で確認
**メモ**: 初回の `flutter build ipa` が `CompileAssetCatalogVariant` で失敗したが、
再実行で成功（アセット無変更・ディスク残 12GiB と逼迫気味だったための一過性と判断）

## 2.2.0 (build 16) — 2026-08-18 · TestFlight

- **アプリアイコンにバッジ（未確認リマインダー件数）を表示**（iOS）。通知が届くたびに
  1,2,3… と増え、アプリを開くと消える。仕組みは [notifications.md](notifications.md) の
  「アプリアイコンのバッジ」（発火時刻順の累積連番を `badgeNumber` に焼き込み＋
  起動/復帰/データ変更時に 0 化・振り直し。ネイティブ橋 `submana/badge`）
- fix: iOS 通知の添付画像コピーをサブスク単位→通知単位に（attachment がスケジュール時に
  ファイル所有権を奪うため、同一サブスク複数ルール時に2件目の画像が壊れる潜在バグ）
- 発火計算 `computeUpcomingReminders` を `data/models/reminder_fire.dart` へ移動し
  アプリ内バナーと OS 通知で共用

**配信**: TestFlight にアップロード（Delivery UUID `1810263f-bef4-420e-a522-f9b6dc97168d`）。
検証・アップロードとも `SUCCEEDED with no errors`
**状態**: 審査未提出
**メモ**: 当初 2.1.0+16 で上げようとしたが、**2.1.0 は承認済みのためトレインが閉鎖**
（409 Invalid Pre-Release Train）→ マーケティングバージョンを 2.2.0 に上げて解決。
教訓: **承認済みバージョンと同じ `CFBundleShortVersionString` では TestFlight にも上げられない**

## 2.1.0 (build 15) — 2026-08-16 · App Store（★現行の公開版）

build 14 の審査提出後に「正方形(small)ウィジェットは1件しか出ない」改善要望が出たため、
**build 14 の審査は取り下げ**、修正を込めて同じ 2.1.0 の build 15 として再提出した。

- **fix**: small ウィジェットでも支払い予定を最大4件表示（合計22pt化・見出し省略で4行確保）

**配信**: App Store Connect にアップロード（Delivery UUID `acd63e58-aab5-4f80-b2a7-e14f05001ab1`）。
ビルド処理 VALID → 既存バージョン 2.1.0（文面は build 14 提出時のまま）に build 15 を紐付け →
再提出（reviewSubmission `affea3c9…`）。タグ `v2.1.0` = `8a875e0`（付け直し）
**状態**: **公開済み（`READY_FOR_SALE`）＝いま App Store にある最新版はこれ**。
2026-08-16 再提出 → 審査通過（reviewSubmission `affea3c9…` = COMPLETE）→
`releaseType=AFTER_APPROVAL` により自動配信（ASC API で 2026-08-18 に確認）

## 2.1.0 (build 14) — 2026-08-16 · App Store Connect（審査取り下げ）

- **ホーム画面ウィジェット（iOS WidgetKit）を新規追加**。small=今月の合計＋次の支払い1件、
  medium=上段に今月の合計・下段に支払い日が近い順4件（名前/M月d日/あと◯日/金額を全幅表示）。
  額はメイン通貨換算・「あと◯日」はウィジェット側で毎日再計算・アクセント色はアプリの
  テーマカラーに追従。実装詳細は [architecture.md](architecture.md) の「ホーム画面ウィジェット」
- 「解約方法」の収録を **46 → 48件** に拡張（スカパー！[加入約256万件]・
  エニタイムフィットネス[会員100万人超]。いずれも公式導線を確認して収録）
- 新ターゲット `SubmanaWidget`（bundle id `com.submana.app.widget`）・App Group
  `group.com.submana.app` を導入（Developer Portal 登録は実機ビルド時に解決済み）

**配信**: App Store Connect にアップロード（Delivery UUID `9141b4db-a4dc-499a-98cc-c15ce8c5494a`）。
ビルド処理 VALID → バージョン 2.1.0 作成 → What's New（開発者確認済み文面）＋プロモ引き継ぎ →
build 14 紐付け → 審査提出（reviewSubmission `4dc2a473…`）
**状態**: **審査取り下げ（開発者都合・2026-08-16）**。small ウィジェット4件表示の修正を
込めるため。同版 2.1.0 は build 15 で再提出（上のエントリ参照）
**⚠️ 禁忌チェック**: 購入経路コードは 2.0.0 から無変更（公開中の版と同一）。デバッグ導線
`kDebugMode` ガード済・共有リンク `6799400490` 確認済

## 2.0.1 (build 13) — 2026-08-16 · App Store（公開済み・旧版）

2.0.0 公開の直後に出した小改修。2点。

- **一覧の表示額をメイン通貨に換算**して表示するよう統一（ホームタイル／カレンダー日別／
  支払い履歴／停止中一覧）。外貨アイテムは元の額（例 `$110.00`）を小さく併記。合計・分析は
  従来からメイン通貨換算なので、これで全画面が一致する。**編集画面の設定通貨表示は変更なし**。
  共通表示 `ConvertedAmount`（`lib/core/widgets/converted_amount.dart`）を新設、ウィジェットテスト追加。
- 「解約方法」タブの収録を **39 → 46件**に拡張（会員数の定量根拠に基づき DMM TV / ニコニコ
  プレミアム / LYP プレミアム / X Premium / スタディサプリ / Duolingo / chocoZAP を追加。
  新カテゴリ「学び・教育」「フィットネス・健康」）。

**配信**: App Store Connect にアップロード（Delivery UUID `33cfa679-5e3e-45f1-9e88-b7aade911e6e`）。
ビルド処理 VALID → バージョン 2.0.1 作成 → What's New 設定＋プロモーションは 2.0.0 から引き継ぎ →
build 13 紐付け → **審査提出**（reviewSubmission `9471b3ae…`）。
**状態**: 公開済み（`READY_FOR_SALE`、公開日 2026-08-16 JST。その後 2.1.0 に置き換え。現行は 2.1.0）。
審査は 2026-08-16 提出 → 即日承認・自動配信（`AFTER_APPROVAL`）。
提出前チェック: analyze 0 / test 緑、デバッグ導線 `kDebugMode` ガード済、共有リンク `6799400490` 確認済。
サブスク購入は 2.0.1 で経路コード無変更（＝公開中の 2.0.0 と同一）。タグ `v2.0.1` = `076dbea`。
**メモ**: 追加7件の解約 URL は Web 確認済・実機到達確認は未実施（次リリース前にまとめて）。

## 2.0.0 (build 12) — 2026-08-14 · App Store（公開済み・旧版）

build 8〜11 の全機能を束ねたメジャーバージョン。機能追加は無く、以下の審査用対応のみ。

- **`ios/Runner/PrivacyInfo.xcprivacy` を新規作成**（従来は**存在しなかった**）。
  トラッキング無し／データ収集無し／Required Reason API は UserDefaults(CA92.1) と
  FileTimestamp(C617.1) を申告。`project.pbxproj` の Resources ビルドフェーズにも登録した
  （登録しないとバンドルに入らない）。`Payload/Runner.app/PrivacyInfo.xcprivacy` として
  同梱されていることを確認済み
- バージョン表記を 1.3.0 → 2.0.0（設定画面フッターも同時更新）

**配信**: App Store Connect にアップロード（Delivery UUID `0967ca3f-da9a-4916-8986-f8898cf06099`）。
タグ `v2.0.0` = `c85915a`
**状態**: 公開済み（2026-08-15 JST に承認・公開 → 翌日 2.0.1 に置き換え。現行は 2.0.1）。
提出前チェック 3点（購入実機確認 / IDFA・App Privacy 見直し / 前回審査の状況）は提出前に消化済み。

## 1.3.0 (build 11) — 2026-08-14 · TestFlight

- **画像のメモリ消費を約97%削減**。`Image` は `width`/`height` を指定しても元解像度のまま
  展開されるため、表示サイズ相当の `cacheWidth` を指定するよう修正
  （アバター48pt統一 / ペイウォール110pt / 編集プレビュー72pt）。
  併せて `imageCache` の上限を 100MB・1000枚 → 16MiB・200枚に変更。
  画像アイコン8件の環境で **約52MiB → 約1.4MiB**。表示は1pxも変わらない
- **未保存の入力を破棄する前に確認ダイアログ**を表示（新規追加・編集の両方）。
  ヘッダーの戻る矢印とシステムの戻る操作の両方を `PopScope` で受ける
- **広告(AdMob)を依存ごと無効化**（削除ではなくコメントアウト。復活手順は
  `lib/services/ads/ad_service.dart` の先頭）。アプリサイズ 42.9MB → 36MB

**配信**: TestFlight にアップロード
**状態**: 審査未提出
**メモ**: 広告はもともと `kAdsEnabled = false` で動いておらず、メモリ削減効果はほぼ無し。
効いたのはアプリサイズ。「数分でOSに終了される」症状への本命は画像のデコードサイズ修正

## 1.3.0 (build 10) — 2026-08-14 · TestFlight

- iOS の最低対応バージョンを **13.0 → 15.0** に引き上げ
  （altool 警告 90068 対応。2027年春以降、15.0 未満はアップロード自体が拒否される）
- 変更箇所4つ: `ios/Podfile`（`platform` と `post_install` の全Pod強制指定）／
  `ios/Runner.xcodeproj/project.pbxproj`（Debug・Release・Profile の3構成）／
  `ios/Flutter/AppFrameworkInfo.plist`
- `pod install` 実行済み（24 pods 再構成）

**配信**: TestFlight にアップロード（Delivery UUID `63d1f426-175f-4224-ad40-2611326ee426`）
**状態**: 審査未提出
**メモ**: このビルドで警告90068 が消え、検証・アップロードとも
`SUCCEEDED with no errors`（警告0）になった

## 1.3.0 (build 9) — 2026-08-14 · TestFlight

- 「解約方法」タブの収録サービスを **23 → 39** に拡張
  - AI・仕事: Claude Pro / Max、Dropbox、Canva Pro、Notion、GitHub Copilot
  - ゲーム（新カテゴリ）: Nintendo Switch Online、PlayStation Plus、Xbox Game Pass
  - 動画: Lemino、FOD、TELASA、WOWOW
  - 音楽: LINE MUSIC
  - 読書・雑誌・生活（カテゴリ改称）: Audible、日経電子版、Uber One
- 全URLを到達確認のうえ収録

**配信**: TestFlight にアップロード（Delivery UUID `04029b91-f854-4bc0-9e02-1c4dfcb8b2de`）
**状態**: 審査未提出
**メモ**: 警告90068（MinimumOSVersion 13.0）が出た → build 10 で対応

## 1.3.0 (build 8) — 2026-08-14 · TestFlight

- **「解約方法」タブを新設**（ボトムナビ5つ目）。主要サブスク23件の公式解約ページへ
  リンク遷移するだけの静的リンク集。検索欄つき。詳細は
  [feature-cancellation-guide.md](feature-cancellation-guide.md)

**配信**: TestFlight にアップロード（Delivery UUID `17b2392d-a9ce-402a-bf8d-cb90ad82cead`）
**状態**: 審査未提出
**メモ**: build 8〜11 は **TestFlight のみで App Store には出していない**。App Store の 1.3.0 公開版は
**build 7**。これら（解約タブ 等）は v2.0.0 (build 12) に集約されている

## 1.3.0 (build 7) — 2026-08-14 · App Store（公開済み・旧版）

- 通知を「OS＋アイテム個別」の単一ソースに再設計（`06edbc1`）
- 設定画面のフッター表記も v1.3.0 に更新（`986eef7`）

**配信**: **App Store で公開中（`READY_FOR_SALE`、公開日 2026-08-14）**。タグ `v1.3.0` = `986eef7`
**状態**: 公開済み（当時の公開版・最低iOS 13.0。その後 2.0.0 → 2.0.1 に置き換え。現行は 2.0.1）
**メモ**: App Store の 1.3.0 は **build 7**。以降の build 8〜11（解約タブ拡張・iOS15引き上げ・
画像メモリ削減 等）は **TestFlight 止まりで App Store 1.3.0 には含まれない** → それらは
v2.0.0 (build 12) に集約。（タグ `v1.3.0` の注釈にも同旨を記録）

## 1.2.0 (build 6) — App Store（公開済み・旧版）

- 支払い履歴を「支払い済み／支払い予定」の2セクション表示に（`0e07420`）
- フッター表記を v1.2.0 に更新（`03062a0`）

**配信**: App Store で公開（`READY_FOR_SALE`）。タグ `v1.2.0` = `03062a0`
**状態**: 公開済み（現行は 1.3.0 のため、これは過去の公開版）

## 1.1.0 (build 5) — App Store（公開済み・旧版）

- 決済の堅牢化、デバッグ導線の Release 除外、問い合わせ／シェアの修正を同梱（`ecba2f8`）

**配信**: App Store で公開（`READY_FOR_SALE`）。タグ `v1.1.0` = `ecba2f8`
**状態**: 公開済み（現行は 1.3.0 のため、これは過去の公開版）

## 1.0.0 (build 4) — 2026-08-09 · App Store（初回公開）

- iPhone 専用化（`TARGETED_DEVICE_FAMILY=1`）（`958c1b6`）。初回申請（2026-08-09）で公開された版。

**配信**: App Store で公開（`READY_FOR_SALE`）。タグ `v1.0.0` = `958c1b6`
**状態**: 公開済み（初回公開版。build 1〜3 はこれ以前のイテレーションで、公開されたのは build 4）

## build 3 — 配信不明（git から復元）

- `NSUserTrackingUsageDescription` を削除（v1 では ATT／トラッキングを行わないため）（`e59ad77`）

**配信**: 不明（git から復元）

## build 2 — 配信不明（git から復元）

- 起動画面をブランド仕様に（ブランド背景＋アプリアイコン）（`021f020`）

**配信**: 不明（git から復元）

## build 1 — 初期

- 初回。App Store には 2026-08-09 に申請済み（Waiting for Review）だが、
  どのビルド番号で申請したかは記録が残っていない

**配信**: 不明（git から復元）
