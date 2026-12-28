import { readFile, readdir } from 'node:fs/promises'
import { resolve, relative, extname, sep } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('../', import.meta.url))
const dist = resolve(root, 'site')
const base = '/aegis-achernar-lab/'
async function walk(directory) {
  const files = []
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const path = resolve(directory, entry.name)
    if (entry.isDirectory()) files.push(...await walk(path))
    else if (entry.isFile()) files.push(path)
  }
  return files
}
const decode = (value) => value.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>')

try {
  const paths = await walk(dist)
  const files = new Set(paths)
  const pages = new Map()
  for (const file of paths.filter((path) => path.endsWith('.html'))) {
    const html = await readFile(file, 'utf8')
    pages.set(file, { html, ids: new Set(Array.from(html.matchAll(/\bid="([^"]+)"/g), (match) => decode(match[1]))) })
  }
  const errors = []
  let checked = 0
  for (const [file, { html }] of pages) {
    const pageUrl = 'http://local' + base + relative(dist, file).split(sep).join('/')
    for (const tag of html.matchAll(/<(?:a|link|script|img|source)\b[^>]*>/g)) {
      for (const match of tag[0].matchAll(/\b(?:href|src)="([^"]+)"/g)) {
        const href = decode(match[1])
        if (/^(?:[a-z][a-z\d+.-]*:|\/\/)/i.test(href)) continue
        const url = new URL(href, pageUrl)
        let target = resolve(dist, decodeURIComponent(url.pathname).slice(base.length))
        if (url.pathname.endsWith('/')) target = resolve(target, 'index.html')
        else if (!extname(target) && !files.has(target)) target += '.html'
        checked++
        if (!files.has(target)) {
          errors.push(`${relative(dist, file)}: 参照先なし ${href}`)
        } else if (url.hash && pages.has(target)) {
          const id = decodeURIComponent(url.hash.slice(1))
          if (!pages.get(target).ids.has(id)) errors.push(`${relative(dist, file)}: アンカーなし ${href}`)
        }
      }
    }
  }
  let artifacts = 0
  for (const file of paths) {
    const name = relative(dist, file).split(sep).join('/')
    if (!/^(results|samples|scripts|tests)\//.test(name) || file.endsWith('.html')) continue
    const source = resolve(root, name)
    const [built, original] = await Promise.all([readFile(file), readFile(source)])
    if (!built.equals(original)) errors.push(`証跡の内容不一致: ${name}`)
    artifacts++
  }
  if (errors.length) throw new Error(errors.join('\n'))
  console.log(`docs:check OK: ${pages.size} HTMLページ、${checked} ローカル参照・アンカー、${artifacts} 元ファイル一致`)
} catch (error) {
  console.error('docs:check FAILED:', error.message)
  console.error('先にnpm run docs:buildで生成し、リンク先とアンカーを確認してください。')
  process.exitCode = 1
}
