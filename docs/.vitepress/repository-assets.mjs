import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { resolve, extname } from 'node:path'

const root = fileURLToPath(new URL('../../', import.meta.url))

export function repositoryAssets() {
  let ssr = false
  const load = () => JSON.parse(readFileSync(resolve(root, 'PUBLIC_FILES.json'), 'utf8')).files.filter(entry => entry.site_path)
  return {
    name: 'approved-wiki-assets',
    configResolved(config) { ssr = Boolean(config.build.ssr) },
    configureServer(server) {
      server.middlewares.use((req, res, next) => {
        let pathname
        try { pathname = decodeURIComponent(new URL(req.url, 'http://local').pathname) }
        catch { return next() }
        const base = server.config.base
        if (!pathname.startsWith(base)) return next()
        const entry = load().find(entry => entry.site_path === pathname.slice(base.length))
        if (!entry) return next()
        const type = extname(entry.site_path) === '.json' ? 'application/json' : 'text/plain'
        res.setHeader('Content-Type', `${type}; charset=utf-8`)
        res.setHeader('X-Content-Type-Options', 'nosniff')
        res.end(readFileSync(resolve(root, entry.path)))
      })
    },
    generateBundle() {
      if (ssr) return
      for (const entry of load()) this.emitFile({ type: 'asset', fileName: entry.site_path, source: readFileSync(resolve(root, entry.path)) })
    }
  }
}
