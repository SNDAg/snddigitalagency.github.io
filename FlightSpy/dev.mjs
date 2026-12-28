import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { resolve, extname, sep } from 'node:path';
import { handle } from './src/worker.js';
const root = resolve('public');
let env = { ...process.env };
try {
    let contents = await readFile('.dev.vars', 'utf8');
    for (let line of contents.split('\n')) {
        let m = line.match(/^([A-Z_]+)=(.*)$/); if (m) env[m[1]] = m[2].trim();
    }
}
catch { } const types =
    { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.css': 'text/css' };
let server = http.createServer(async (req, res) => {
    try {
        let u = new URL(req.url, 'http://localhost'); if (u.pathname.startsWith('/api/')) {
            let r = await handle(new Request(u, { method: req.method, headers: req.headers }), env);
            res.writeHead(r.status, Object.fromEntries(r.headers));
            res.end(Buffer.from(await r.arrayBuffer())); return;
        }
        let f = resolve(root, '.' + decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname)); if (!f.startsWith(root + sep)) { res.writeHead(403).end(); return; } let bytes = await readFile(f); res.writeHead(200, { 'Content-Type': types[extname(f)] || 'application/octet-stream' }); res.end(bytes);
    } catch { res.writeHead(404).end('Not found'); }
}); server.listen(Number(process.env.PORT) || 8787, '127.0.0.1', () => console.log('FlightSpy: http://localhost:' + server.address().port));
