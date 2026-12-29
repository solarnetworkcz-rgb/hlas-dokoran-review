/* G3 recovered self-hosted media build. Vercel: node build-with-media.js; output dist/. */
const fs=require('node:fs'),crypto=require('node:crypto'),zlib=require('node:zlib');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const PIN='93d376a8ac6a5357e4ab12557962d3a52953c0c77d7ad0d582a49f26fd1c6360';
const MEDIA_PIN='161bc147820da3a4f40adffaf56dc4c8b1a9c29679758e4d6975e2287531e1b8';
const SNAP='https://hlas-dokoran-zakaznicky-navrh-izpuq5mel-solarnetworkcz-4760.vercel.app';
const REPO='https://raw.githubusercontent.com/solarnetworkcz-rgb/hlas-dokoran-review/7ab161c22327dcd677e28b9e6475048755d1679a/';
const HOSTS=new Set(['blogger.googleusercontent.com','static.xx.fbcdn.net','email.seznam.cz','magazin.maitrea.cz','raw.githubusercontent.com','hlas-dokoran-zakaznicky-navrh-izpuq5mel-solarnetworkcz-4760.vercel.app','hlas-dokoran-zakaznicky-navrh-kt2xsvqqb-solarnetworkcz-4760.vercel.app']);
async function get(url,timeout=30000){const c=new AbortController(),t=setTimeout(()=>c.abort(),timeout);try{const u=new URL(url);if(u.protocol!=='https:'||!HOSTS.has(u.hostname))throw Error('source not allowed');const r=await fetch(url,{signal:c.signal});if(!r.ok||!HOSTS.has(new URL(r.url).hostname))throw Error('source unavailable or unsafe redirect');return Buffer.from(await r.arrayBuffer())}finally{clearTimeout(t)}}
(async()=>{
 fs.mkdirSync('dist/assets',{recursive:true});
 const [content,sourceManifest,encoded,html,css,app]=await Promise.all([
  get(SNAP+'/content.json'),get(SNAP+'/manifest.json'),get(REPO+'docs/audit/media-asset-manifest.json.gz.base64'),
  get(REPO+'customer-preview-recovery/index.html'),get(REPO+'customer-preview-recovery/style.css'),get(REPO+'customer-preview-recovery/app.js')
 ]);
 if(content.length!==3296021||sha(content)!==PIN||JSON.parse(sourceManifest).records!==63)throw Error('content integrity failed');
 const archive=JSON.parse(content);if(archive.records.length!==63||new Set(archive.records.map(x=>x.url)).size!==63)throw Error('archive parity failed');
 const raw=zlib.gunzipSync(Buffer.from(encoded.toString('utf8').trim(),'base64'));
 if(sha(raw)!==MEDIA_PIN)throw Error('media manifest integrity failed');
 const records=JSON.parse(raw).records,groups=new Map();
 for(const r of records){if(r.status!=='OK')continue;const group=groups.get(r.sha256)||[];group.push(r);groups.set(r.sha256,group)}
 const available=new Set(),failed=[];const queue=[...groups];
 async function worker(){while(queue.length){const [hash,alternates]=queue.shift();let ok=false;
  for(const r of alternates){try{const u=new URL(r.url);if(!['blogger.googleusercontent.com','static.xx.fbcdn.net','email.seznam.cz','magazin.maitrea.cz'].includes(u.hostname))throw Error('invalid image host');const data=await get(r.url);if(data.length!==r.bytes||sha(data)!==hash)throw Error('image hash mismatch');fs.writeFileSync('dist/'+r.file,data);available.add(hash);ok=true;break}catch(e){}}
  // Independent immutable Vercel deployment contains 128 previously SHA-verified assets.
  // Use only as a hash-checked fallback when original remote images change or disappear.
  if(!ok){const r=alternates[0];try{const d=await get('https://hlas-dokoran-zakaznicky-navrh-kt2xsvqqb-solarnetworkcz-4760.vercel.app/'+r.file);if(d.length!==r.bytes||sha(d)!==hash)throw Error('fallback hash mismatch');fs.writeFileSync('dist/'+r.file,d);available.add(hash);ok=true}catch(e){}}
  if(!ok)failed.push(hash)
 }}
 await Promise.all(Array.from({length:10},worker));
 const expectedMissing=['51515f10cf7cad828f5f0fa77bc520f4c5fc11b70febc13f49499b25068adbe0','fa094031e25ce6bcb8794c22e75d053d02ada322dd9881b5a979e289f7b7888a'];
 if(failed.some(hash=>!expectedMissing.includes(hash)))throw Error('unexpected media failures; refuse partial deployment: '+failed.join(','));
 // The original archive includes one JPEG embedded as a data: URI on two pages.
 // Extract it by exact SHA-256, store once as a static asset, and rewrite only the
 // published derivative; preserve the pinned source snapshot separately.
 const inlinePin='eb52da28877b8d89d07388a2b83856ba94114f8b223ef8422651ef329ae397eb';
 const inlinePath='/assets/'+inlinePin+'.jpg';
 const inlinePattern=new RegExp('data:image/jpeg;base64,([A-Za-z0-9+/=]+)','g');
 let inlineReferences=0;
 for(const row of archive.records){row.html=row.html.replace(inlinePattern,(original,encoded)=>{
  const data=Buffer.from(encoded,'base64');if(sha(data)!==inlinePin||data.length!==182735)throw Error('inline media SHA256/length mismatch');
  fs.writeFileSync('dist'+inlinePath,data);inlineReferences++;return inlinePath;
 })}
 if(inlineReferences!==2)throw Error('unexpected inline image count: '+inlineReferences);
 const mapping={};for(const r of records){if(r.status!=='OK'||!available.has(r.sha256))continue;for(const url of [...(r.src||[]),...(r.full||[])])mapping[url]='/'+r.file}
 // Resolve legacy full-size Blogger anchor variants only when their normalized
 // image identity has exactly one already SHA-verified local asset.
 const canonical=(url)=>{try{const u=new URL(url);if(u.hostname!=='blogger.googleusercontent.com')return null;
  if(u.pathname.startsWith('/img/a/'))return u.origin+u.pathname.replace(/=[^/]+$/,'');
  if(u.pathname.startsWith('/img/b/'))return u.origin+u.pathname.replace(new RegExp('/(s[0-9]+|w[0-9]+-h[0-9]+)/'),'/SIZE/');
 }catch(e){}return null};
 const identities=new Map();for(const [url,local] of Object.entries(mapping)){const id=canonical(url);if(!id)continue;const values=identities.get(id)||new Set();values.add(local);identities.set(id,values)}
 let inferredLinks=0;for(const row of archive.records){for(const match of row.html.matchAll(/href="(https:[^"]+)"/g)){
  const url=match[1].replace(/&amp;/g,'&');if(!url.startsWith('https://blogger.googleusercontent.com/')||mapping[url])continue;const candidates=identities.get(canonical(url));if(candidates&&candidates.size===1){mapping[url]=[...candidates][0];inferredLinks++}
 }}
 let script='let mediaMap={};'+app.toString('utf8');
 script=script.replace("if(el.tagName==='IMG'){el.setAttribute('loading','lazy');","if(el.tagName==='IMG'){const original=el.getAttribute('src');if(original&&mediaMap[original])el.setAttribute('src',mediaMap[original]);else if(original&&new URL(original,location.href).origin===location.origin&&new URL(original,location.href).pathname.startsWith('/assets/'))el.setAttribute('src',new URL(original,location.href).pathname);else if(original)el.removeAttribute('src');el.setAttribute('loading','lazy');");
 script=script.replace("'<figure><a href=\"'+esc(u)+'\" target=\"_blank\" rel=\"noopener noreferrer\"><img src=\"'+esc(u)+'\" alt=\"'+esc(t)+'\" loading=\"lazy\"></a></figure>'","mediaMap[u]?'<figure><a href=\"'+esc(mediaMap[u])+'\" target=\"_blank\" rel=\"noopener noreferrer\"><img src=\"'+esc(mediaMap[u])+'\" alt=\"'+esc(t)+'\" loading=\"lazy\"></a></figure>':''");
 script=script.replace("fetch('/content.json').then(r=>","Promise.all([fetch('/content.json'),fetch('/media-map.json').then(r=>r.json())]).then(([r,map])=>{mediaMap=map;return r}).then(r=>");
 // Normalize inherited archive markup after sanitization. Missing source images are omitted,
 // all retained images and image-only links receive accessible names, and pinned image links
 // resolve to the self-hosted copy rather than the mutable original host.
 const patch='for(const img of [...doc.body.querySelectorAll("img")]){if(!img.getAttribute("src")){img.remove();continue}if(!img.hasAttribute("alt")||!img.getAttribute("alt").trim())img.setAttribute("alt","Fotografie z původního článku")}for(const link of doc.body.querySelectorAll("a")){const original=link.getAttribute("href");if(original&&mediaMap[original])link.setAttribute("href",mediaMap[original]);if(!link.hasAttribute("href")){if(!link.textContent.trim())link.remove();continue}if(!link.textContent.trim()&&!link.getAttribute("aria-label"))link.setAttribute("aria-label",link.querySelector("img")?.getAttribute("alt")||"Otevřít odkaz z archivu")};';
 if(!script.includes('return doc.body.innerHTML'))throw Error('missing sanitizer anchor');
 script=script.replace('return doc.body.innerHTML',patch+'return doc.body.innerHTML');
 // Preserve the original untitled record while giving its navigation a clear label.
 script=script.replaceAll('esc(e.title)',"esc(e.title||'Archivní záznam bez původního názvu')");
 // Fix axe-core WCAG AA findings: small muted labels were below 4.5:1 contrast.
 const contrastFix='\n.eyebrow{color:#75552f}.tile span{color:#6e5c46}footer{color:#5d5a50}\n';
 // Historical image titles may be empty; ensure every gallery image link has an accessible name.
 script=script.replace("esc(t)","esc(t||'Archivní fotografie')");
 fs.writeFileSync('dist/index.html',html);fs.writeFileSync('dist/style.css',Buffer.concat([css,Buffer.from(contrastFix)]));fs.writeFileSync('dist/app.js',script);fs.writeFileSync('dist/content.json',JSON.stringify(archive));fs.writeFileSync('dist/content-original.json',content);fs.writeFileSync('dist/media-map.json',JSON.stringify(mapping));fs.writeFileSync('dist/robots.txt','User-agent: *\\nDisallow: /\\n');
 fs.writeFileSync('dist/manifest.json',JSON.stringify({records:63,sourceSha256:PIN,uniqueMedia:groups.size,downloadedMedia:available.size,inlineMedia:1,inlineReferences,failedMedia:failed.length,failedHashes:failed,rewrittenUrls:Object.keys(mapping).length,inferredLinks}));
 console.log('BUILD_COMPLETE',JSON.stringify({records:63,media:available.size,missing:failed.length,urls:Object.keys(mapping).length}));
})().catch(e=>{console.error(e);process.exit(1)});
