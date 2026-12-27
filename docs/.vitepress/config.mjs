import { repositoryAssets } from './repository-assets.mjs'


export default {
  lang: 'ja-JP',
  title: 'Project AEGIS',
  description: 'Achernar｜Evidence-Driven AI Engineering｜自律・信頼・可視化。独立した汎用技術研究とPoCの記録。',
  // 元の../../results等のリンクを保つため、リポジトリとURLの階層をそろえる。
  srcDir: '..',
  base: '/aegis-achernar-lab/',
  outDir: '../site',
  srcExclude: ['**/node_modules/**', '**/.*/**', 'results/sprint1/**', 'site/**'],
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
    plugins: [repositoryAssets()],
    server: { strictPort: true, watch: { ignored: ['**/.cache/**'] } },
    preview: { strictPort: true }
  },
  themeConfig: {
    nav: [
      { text: 'ホーム', link: '/' },
      { text: '技術調査', link: '/docs/research/' },
      { text: '実機検証', link: '/docs/verification/' },
      { text: '設計・計画', items: [
        { text: 'アーキテクチャ', link: '/docs/architecture/' },
        { text: 'ロードマップ', link: '/docs/architecture/research-roadmap' },
        { text: '方式比較', link: '/docs/comparison/' }
      ] },
      { text: 'Sprint', link: '/docs/sprints/' },
      { text: '公開方針', link: '/docs/publication' }
    ],
    sidebar: [
      { text: 'はじめに', items: [
        { text: 'Wikiトップ', link: '/' },
        { text: 'プロジェクト概要', link: '/README' },
        { text: 'プロジェクト方針・名称', link: '/docs/architecture/project-identity' },
        { text: '共同作業ルール', link: '/AGENTS' },
        { text: '資料の管理・更新', link: '/docs/guide/documentation' },
        { text: '公開方針', link: '/docs/publication' },
        { text: '第三者通知', link: '/docs/third-party-notices' }
      ] },
      { text: '技術調査', items: [
        { text: '調査資料一覧', link: '/docs/research/' },
        { text: 'SBOM関連技術の基礎', link: '/docs/research/01-sbom-basics' }
      ] },
      { text: '実機検証', items: [
        { text: '検証資料一覧', link: '/docs/verification/' },
        { text: 'Sprint 1：Trivy検証', link: '/docs/verification/sprint1-trivy' },
        { text: 'Sprint 1：完了報告', link: '/docs/verification/sprint1-report' },
        { text: 'Wiki構築・検証記録', link: '/docs/verification/vitepress-setup' },
        { text: 'Project AEGISへの名称変更', link: '/docs/verification/project-aegis-renaming' },
        { text: '実行証跡の読み方', link: '/results/README' }
      ] },
      { text: '設計・計画', items: [
        { text: 'アーキテクチャ', link: '/docs/architecture/' },
        { text: '技術調査ロードマップ', link: '/docs/architecture/research-roadmap' },
        { text: '方式比較', link: '/docs/comparison/' }
      ] },
      { text: 'Sprint別の記録', items: [
        { text: 'Sprint一覧', link: '/docs/sprints/' },
        { text: 'Sprint 1：SBOM・Trivy', link: '/docs/sprints/sprint-01' },
        { text: 'Sprint 2：予定・未着手', link: '/docs/sprints/sprint-02' }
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
