import { readdir, readFile } from 'node:fs/promises'
import { resolve, relative, extname } from 'node:path'
import { fileURLToPath } from 'node:url'
import config from '../docs/.vitepress/config.mjs'

const root = fileURLToPath(new URL('../', import.meta.url))
const dist = resolve(root, 'site')
const base = config.base
const decode = value => value.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'")
async function walk(directory) {
  const files = []
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const path = resolve(directory, entry.name)
    if (entry.isSymbolicLink()) throw Error('Symbolic link in site')
    if (entry.isDirectory()) files.push(...await walk(path))
    else files.push(path)
  }
  return files
}
try {
  const files = new Set(await walk(dist))
  const pages = new Map()
  for (const file of files) {
    if (!file.endsWith('.html')) continue
    const html = await readFile(file, 'utf8')
    pages.set(file, { html, ids: new Set(Array.from(html.matchAll(/\bid="([^"]+)"/g), match => decode(match[1]))) })
  }
  let count = 0
  for (const [file, { html }] of pages) {
    const url = new URL(base + relative(dist, file).replaceAll('\\', '/'), 'http://local')
    for (const tag of html.matchAll(/<(?:a|link|script|img|source)\b[^>]*>/g)) {
      for (const match of tag[0].matchAll(/\b(?:href|src)="([^"]+)"/g)) {
        const href = decode(match[1])
        if (/^(?:[a-z][a-z\d+.-]*:|\/\/)/i.test(href)) continue
        const target = new URL(href, url)
        const pathname = decodeURIComponent(target.pathname)
        if (!pathname.startsWith(base)) throw Error('Local reference escapes base')
        let path = resolve(dist, pathname.slice(base.length))
        if (pathname.endsWith('/')) path = resolve(path, 'index.html')
        else if (!extname(path) && !files.has(path)) path += '.html'
        if (!files.has(path)) throw Error(`Missing local target in ${relative(dist, file)}`)
        if (target.hash && pages.has(path) && !pages.get(path).ids.has(decodeURIComponent(target.hash.slice(1)))) {
          throw Error(`Missing anchor in ${relative(dist, file)}`)
        }
        count++
      }
    }
  }
  console.log(`Links OK: ${pages.size} HTML pages; ${count} references and anchors; base=${base}`)
} catch (error) {
  console.error(error.message)
  process.exitCode = 1
}
