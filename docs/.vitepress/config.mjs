import { readFileSync } from 'node:fs'
import { repositoryAssets } from './repository-assets.mjs'

// VitePress 1.6.4の追加拡張子指定。ExcelリンクをHTMLページに変換しない。
process.env.VITE_EXTRA_EXTENSIONS = [process.env.VITE_EXTRA_EXTENSIONS, 'xlsx', 'strace', 'csv'].filter(Boolean).join(',')

const evaluationData = JSON.parse(readFileSync(new URL('./components/evaluation-data.json', import.meta.url), 'utf8'))
const evaluationPlans = evaluationData.plans
const planMenu = evaluationPlans.map(p => ({ text: `計画${p.id.slice(-1)}：${p.title}`, link: `/docs/testing/plan-${p.id.slice(-1).toLowerCase()}` }))

// VitePress 1.6.4の開発配信では.xlsxのContent-Typeが空になるため、既知の1ファイルだけを補う。
const excelDownload = {
  name: 'aegis-excel-download',
  configureServer(server) {
    server.middlewares.use((req, res, next) => {
      if (!['GET', 'HEAD'].includes(req.method)) return next()
      let pathname
      try { pathname = decodeURIComponent(new URL(req.url, 'https://tako-chan0511.github.io/aegis-achernar-lab/').pathname) }
      catch { return next() }
      if (pathname !== `${server.config.base}downloads/achernar-tests.xlsx`) return next()
      try {
        const body = readFileSync(new URL('../../public/downloads/achernar-tests.xlsx', import.meta.url))
        res.setHeader('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        res.setHeader('Content-Disposition', 'attachment; filename="achernar-tests.xlsx"')
        res.setHeader('Content-Length', body.length)
        res.setHeader('X-Content-Type-Options', 'nosniff')
        res.setHeader('Cache-Control', 'no-store')
        res.end(req.method === 'HEAD' ? undefined : body)
      } catch (error) { next(error) }
    })
  }
}

export default {
  lang: 'ja-JP',
  title: 'Project AEGIS',
  description: 'Achernar｜Evidence-Driven AI Engineering｜自律・信頼・可視化。独立した汎用技術研究とPoCの記録。',
  // 元の../../results等のリンクを保つため、リポジトリとURLの階層をそろえる。
  srcDir: '..',
  base: '/aegis-achernar-lab/',
  outDir: '../site',
  // 公式原本の独自構文・元リポジトリ相対リンクを保持し、該当行はsources.jsonから参照する。
  srcExclude: ['.exchange/**', '**/node_modules/**', '**/.*/**', 'results/sprint1/**', 'site/**',
    'results/sprint4/official/trivy-0.77.0/python.md',
    'results/sprint4/official/trivy-0.77.0/nodejs.md'],
  ignoreDeadLinks: false,
  cleanUrls: false,
  markdown: {
    lineNumbers: true,
    config(md) {
      const render = md.renderer.rules.link_open
      md.renderer.rules.link_open = (tokens, index, options, env, self) => {
        // VitePress標準では.py/.log等をHTMLページ扱いするため、生の証跡として開く。
        const token = tokens[index]
        if (/\.(?:log|py|mjs)(?:[?#]|$)/i.test(token.attrGet('href') || '')) {
          token.attrSet('target', '_blank')
          token.attrSet('rel', 'noopener noreferrer')
        }
        return render(tokens, index, options, env, self)
      }
    }
  },
  vite: {
    plugins: [repositoryAssets(), excelDownload],
    server: { strictPort: true, watch: { ignored: ['**/.cache/**'] } },
    preview: { strictPort: true }
  },
  themeConfig: {
    nav: [
      { text: "専門用語集", link: "/docs/glossary.html" },
      { text: 'ホーム', link: '/' },
      { text: '総合テスト計画・評価', link: '/docs/testing/' },
      { text: '技術調査資料', link: '/docs/research/' },
      { text: 'Sprint活動記録', link: '/docs/sprints/' },
      { text: '開発環境・検証標準', link: '/docs/guide/' },
      { text: 'プロジェクト情報', link: '/docs/architecture/' }
    ],
    sidebar: [
      { text: "専門用語集", link: "/docs/glossary.html" },
      { text: '計画A 最終研究報告書', link: '/docs/verification/plan-a-final-report' },
      { text: 'ホーム', link: '/' },
      { text: '総合テスト計画・評価', link: '/docs/testing/', items: [
        ...planMenu,
        { text: '全課題・技術Tips', link: '/docs/testing/issues' },
        { text: '旧ID・過去判定との対応', link: '/docs/testing/migration' }
      ] },
      { text: '技術調査資料', collapsed: true, items: [
        { text: '調査資料一覧', link: '/docs/research/' },
        { text: 'SBOM関連技術の基礎', link: '/docs/research/01-sbom-basics' },
        { text: '方式比較の構想', link: '/docs/comparison/' }
      ] },
      { text: 'Sprint活動記録', collapsed: true, items: [
        { text: 'Sprint一覧', link: '/docs/sprints/' },
        { text: 'Sprint 1：SBOM・Trivy', link: '/docs/sprints/sprint-01' },
        ...evaluationData.preparations.map(p => ({ text: p.sprint + '：' + p.status, link: '/docs/sprints/sprint-' + p.sprint.split(' ').at(-1).padStart(2, '0') })),
        { text: 'Sprintとテスト計画の対応', link: '/docs/testing/sprints' },
        { text: '実機検証・過去記録一覧', link: '/docs/verification/' },
        ...evaluationData.preparations.filter(p => p.report_link).map(p => ({ text: p.sprint + '：実機結果・利用条件', link: p.report_link.replace('../', '/docs/').replace('.md', '') })),
        { text: '原本証跡の読み方', link: '/results/README' }
      ] },
      { text: '開発環境・検証標準', collapsed: true, items: [
        { text: 'ガイド一覧', link: '/docs/guide/' },
        { text: '開発環境・環境記録', link: '/docs/guide/environment-baseline' },
        { text: 'PoC検証標準', link: '/docs/guide/poc-verification' },
        { text: 'Excel・Wiki共通管理', link: '/docs/guide/test-management' },
        { text: '検証テンプレート', link: '/docs/guide/templates/' },
        { text: 'Wikiの起動・更新', link: '/docs/guide/documentation' },
        { text: '情報設計・整合検査・導線レビュー', link: '/docs/guide/wiki-usability-review' }
      ] },
      { text: 'プロジェクト情報', collapsed: true, items: [
        { text: 'プロジェクト概要', link: '/README' },
        { text: '研究方針・正式名称', link: '/docs/architecture/project-identity' },
        { text: 'ロードマップ', link: '/docs/architecture/research-roadmap' },
        { text: '設計・計画一覧', link: '/docs/architecture/' },
        { text: '共同作業ルール', link: '/AGENTS' },
        { text: '従来のホーム案内（履歴）', link: '/docs/guide/wiki-home-history' }
      ] }
    ],
    search: {
      provider: 'local',
      options: {
        miniSearch: { options: {
          tokenize: (text) => Array.from(new Intl.Segmenter('ja', { granularity: 'word' }).segment(text))
            .filter((part) => part.isWordLike).map((part) => part.segment)
        } },
        locales: { root: { translations: {
          button: { buttonText: '検索', buttonAriaLabel: 'ドキュメントを検索' },
          modal: {
            displayDetails: '詳細を表示', resetButtonTitle: '検索をクリア',
            backButtonTitle: '検索を閉じる', noResultsText: '見つかりませんでした',
            footer: { selectText: '選択', navigateText: '移動', closeText: '閉じる' }
          }
        } } }
      }
    },
    outline: { label: 'このページの内容', level: [2, 3] },
    docFooter: { prev: '前のページ', next: '次のページ' },
    sidebarMenuLabel: '目次', returnToTopLabel: 'ページ先頭へ',
    darkModeSwitchLabel: '表示テーマ',
    footer: { message: 'Project AEGIS · Achernar｜Evidence-Driven AI Engineering｜自律・信頼・可視化' }
  }
}
