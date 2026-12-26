const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = process.env.PORT || 30011;
const ROOT = __dirname;

const MIME = {
  '.html':'text/html; charset=utf-8',
  '.json':'application/json; charset=utf-8',
  '.js':'application/javascript; charset=utf-8',
  '.css':'text/css; charset=utf-8',
  '.jpg':'image/jpeg',
  '.jpeg':'image/jpeg',
  '.png':'image/png',
  '.mp3':'audio/mpeg',
  '.txt':'text/plain; charset=utf-8'
};

function send(res, status, body, type) {
  res.writeHead(status, { 'Content-Type': type || 'text/plain', 'Access-Control-Allow-Origin': '*' });
  res.end(body);
}

const server = http.createServer((req, res) => {
  if (req.method === 'OPTIONS') { res.writeHead(204, {'Access-Control-Allow-Origin':'*','Access-Control-Allow-Methods':'GET,POST,OPTIONS','Access-Control-Allow-Headers':'Content-Type'}); res.end(); return; }

  if (req.url === '/api/comment' && req.method === 'POST') {
    let data = '';
    req.on('data', c => data += c);
    req.on('end', () => {
      try {
        const comment = JSON.parse(data);
        comment.date = comment.date || new Date().toLocaleDateString('id-ID');
        const file = path.join(ROOT, 'comments.json');
        let arr = [];
        try { arr = JSON.parse(fs.readFileSync(file, 'utf8')); } catch (e) {}
        arr.unshift(comment);
        fs.writeFileSync(file, JSON.stringify(arr, null, 2), 'utf8');
        send(res, 200, JSON.stringify({ ok: true }), 'application/json');
      } catch (e) {
        send(res, 400, JSON.stringify({ ok: false, error: e.message }), 'application/json');
      }
    });
    return;
  }

  // static files
  let urlPath = req.url.split('?')[0];
  if (urlPath === '/') urlPath = '/index.html';
  const filePath = path.join(ROOT, urlPath);
  if (!filePath.startsWith(ROOT)) { send(res, 403, 'Forbidden'); return; }
  fs.readFile(filePath, (err, content) => {
    if (err) { send(res, 404, 'Not found'); return; }
    const ext = path.extname(filePath).toLowerCase();
    send(res, 200, content, MIME[ext] || 'application/octet-stream');
  });
});

server.listen(PORT, () => {
  console.log('Wedding invitation server running at http://localhost:' + PORT);
  console.log('Comments are saved to comments.json');
});