// INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
// AUX 96 | dragonfly/sw.js | TOP 15 apoio | estado: usado na pagina, falta registro
// Resumo: service worker instalar e cache
// Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
// INDICE-MARCA dragonfly/sw.js#P01-arquivo | parte arquivo | linha 0013
//   entrada: pedido GET | saida: pagina guardada sem rede | quem chama: navegador
//   erro que pega: divergencia desta parte contra o esperado do TOP 15 apoio, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCAS-FIM
// INDICE-MARCA dragonfly/sw.js#P01-arquivo
const C='dragonfly-v3';self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(['/instalar.html','/manifest.webmanifest','/icon.svg'])));self.skipWaiting()});self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>clients.claim())));self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).catch(()=>caches.match(e.request)))});
