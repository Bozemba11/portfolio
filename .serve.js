const http=require('http'),fs=require('fs'),path=require('path');
const types={'.html':'text/html','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.pdf':'application/pdf'};
http.createServer((req,res)=>{
  let p=decodeURIComponent(req.url.split('?')[0]);
  if(p==='/')p='/index.html';
  const f=path.join(process.cwd(),p);
  fs.readFile(f,(e,d)=>{
    if(e){res.writeHead(404);return res.end('nf');}
    res.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});
    res.end(d);
  });
}).listen(8765,()=>console.log('up'));
