# 権利の状態と第三者通知

自作コードはMIT、独自技術資料・検証データはCC BY 4.0です。権利者表示はtako-chan0511。対象範囲は[権利とライセンス](../RIGHTS.md)を参照してください。第三者資材は以下の既存条件を保持します。
著作権者名や公開連絡先は通知の一部として保持しており、作業者の個人情報ではありません。
フォントは同梱せずシステムフォントを使用します。所有者が独自成果物と確認した研究本文・コード・結果を原則収録します。

| 配信するパッケージ | 固定版 | 既存ライセンスと通知 |
| --- | --- | --- |
| @docsearch/css | 3.8.2 | [MIT](../licenses/docsearch-css-3.8.2.txt) |
| @vue/reactivity | 3.5.48 | [MIT](../licenses/vue-reactivity-3.5.48.txt) |
| @vue/runtime-core | 3.5.48 | [MIT](../licenses/vue-runtime-core-3.5.48.txt) |
| @vue/runtime-dom | 3.5.48 | [MIT](../licenses/vue-runtime-dom-3.5.48.txt) |
| @vue/shared | 3.5.48 | [MIT](../licenses/vue-shared-3.5.48.txt) |
| @vueuse/core | 12.8.2 | [MIT](../licenses/vueuse-core-12.8.2.txt) |
| @vueuse/integrations | 12.8.2 | [MIT](../licenses/vueuse-integrations-12.8.2.txt) |
| @vueuse/shared | 12.8.2 | [MIT](../licenses/vueuse-shared-12.8.2.txt) |
| focus-trap | 7.8.0 | [MIT](../licenses/focus-trap-7.8.0.txt) |
| mark.js | 8.11.1 | [MIT](../licenses/mark.js-8.11.1.txt) |
| minisearch | 7.3.0 | [MIT](../licenses/minisearch-7.3.0.txt) |
| tabbable | 6.5.3 | [MIT](../licenses/tabbable-6.5.3.txt) |
| vitepress | 1.6.4 | [MIT](../licenses/vitepress-1.6.4.txt) |
| vue | 3.5.48 | [MIT](../licenses/vue-3.5.48.txt) |

この一覧はクライアントbundleのモジュールを照合して作成しています。
ビルドツールの依存関係一覧全体と、配信するコードの一覧は別です。
依存関係やテーマを変更する場合は再照合し、不明な資材が増えた場合は公開候補から除外します。

## 組込アイコン

VitePressの組込UIアイコンはLucide由来です。Feather由来部分のMITも含む[ISC・MIT通知](../licenses/lucide-feather.txt)をそのまま同梱します。
使用版VitePress 1.6.4のアイコンCSSに記載された由来と、[Lucide公式ライセンス](https://lucide.dev/license)を確認しています（確認日: 2026-12-26）。

## ツールの出力と脆弱性データ

Trivy 0.77.0のヘルプ等は[既存Apache-2.0通知](../licenses/trivy-0.77.0.txt)とともに収録します。
脆弱性の照合データの出典は各JSONのDataSource・Referencesに保持しています。GitHub Advisory Database等に由来する第三者の長文説明は省略し、CVE・対象版・判定・修正版・CVSS・参照URLを保持しています。
[GitHub Advisory Databaseと既存CC BY 4.0条件](https://github.com/github/advisory-database/blob/main/LICENSE.md)を参照してください。


## Sprint 2で収録した版固定Schema

CycloneDX Specification contributorsのCycloneDX 1.7 Schema閉包（commit `4b3f59453366e27c8073fd24e98bf21ef8892c8e`）は既存のApache-2.0条件で配布します。[公式出典](https://github.com/CycloneDX/specification/tree/4b3f59453366e27c8073fd24e98bf21ef8892c8e)・[既存ライセンス](../licenses/cyclonedx-1.7-Apache-2.0.txt)。SPDX Workgroup / SPDX Specification contributorsのSPDX 2.3 Schema（commit `aadf3b0b8dbbabdb4d880b0fc714255fea436ff7`）は配布元のCC BY 3.0条件を維持します。[公式出典](https://github.com/spdx/spdx-spec/tree/aadf3b0b8dbbabdb4d880b0fc714255fea436ff7)・[既存ライセンス](../licenses/spdx-spec-2.3-CC-BY-3.0.txt)。2026-12-28確認。公式Schemaは原文バイトを保持し、独自成果物のライセンスを適用しません。

公開コピーの管理データ・入力freeze・ファイル一覧の照合ハッシュは匿名化後のバイト列へ再計算します。実行当時のJSON内に埋め込まれたrunner/toolの原本ハッシュは当時の来歴であり、匿名化後のソースのハッシュと区別してください。原本証跡と履歴は研究側で保全しています。


## Sprint 8の脆弱性関連データ

Sprint 8では、保存済みの脆弱性情報から
CVE・CVSS・EPSS・KEV・VEXの関係を評価しました。

第三者データに独自成果物のライセンスを
一律に適用するものではありません。

| データ | 出典・帰属表示 |
| --- | --- |
| GitHub Advisory Database | GitHub Advisory Database contributors |
| CVE | CVE Program / MITRE |
| NVD | NIST National Vulnerability Database |
| Red Hat | Red Hat Security Data |
| CVSS | FIRST.Org, Inc. |
| EPSS | FIRST EPSS SIG / Empirical Security |
| KEV | CISA Known Exploited Vulnerabilities Catalog |
| VEX | OpenVEX仕様を参照した自作模擬入力 |

### 公式参照先

- [GitHub Advisory Database](https://github.com/github/advisory-database)
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [CVE Program](https://www.cve.org/)
- [NVD](https://nvd.nist.gov/)
- [Red Hat Security Data](https://access.redhat.com/security/data)
- [FIRST CVSS](https://www.first.org/cvss/)
- [FIRST EPSS](https://www.first.org/epss/)
- [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [OpenVEX](https://openvex.dev/)

EPSSの評価基準日は2026-12-31、
KEVの保存カタログ版は2026.12.31です。
公開データは検証対象に必要な範囲に限定しています。

### 公開コピーの加工

- 環境固有情報を匿名化。
- Trivy出力18ファイルから第三者由来の
  Title・Descriptionを各160箇所除外。
- CVE・対象版・修正版・CVSSスコア・
  ベクトル・出典・参照URLを保持。
- CVSS情報は研究原本との一致を確認。
- 公開コピーのSHA-256を再計算。
- 研究原本・実機検証結果・評価判定は変更しない。

公開コピーは実行時の原本バイト列とは異なります。
原本と公開コピーのハッシュは来歴情報で区別します。

- [公開用証跡マニフェスト](../results/sprint8/S8-20270101T052318796768Z/sha256sums.txt)
- [公開証跡の来歴情報](../results/sprint8/S8-20270101T052318796768Z/public-evidence-provenance.json)

第三者データには各提供元の利用条件が適用されます。
本通知は第三者データ全体の権利を保証するものではありません。
