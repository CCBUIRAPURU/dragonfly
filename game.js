// INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
// AUX 38 | dragonfly/game.js | TOP 15 apoio | estado: usado na pagina, falta registro
// Resumo: pontos e lidos do Game no navegador
// Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
// INDICE-MARCA dragonfly/game.js#P01-dgstate | parte dgState | linha 0044
//   entrada: clique concluir | saida: pontos guardados no navegador | quem chama: pagina Game
//   erro que pega: divergencia desta parte contra o esperado do TOP 15 apoio, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly/game.js#P02-dgsave | parte dgSave | linha 0046
//   entrada: clique concluir | saida: pontos guardados no navegador | quem chama: pagina Game
//   erro que pega: divergencia desta parte contra o esperado do TOP 15 apoio, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly/game.js#P03-dgcomplete | parte dgComplete | linha 0048
//   entrada: clique concluir | saida: pontos guardados no navegador | quem chama: pagina Game
//   erro que pega: divergencia desta parte contra o esperado do TOP 15 apoio, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly/game.js#P04-dglevel | parte dgLevel | linha 0053
//   entrada: clique concluir | saida: pontos guardados no navegador | quem chama: pagina Game
//   erro que pega: divergencia desta parte contra o esperado do TOP 15 apoio, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly/game.js#P05-dgbadges | parte dgBadges | linha 0055
//   entrada: clique concluir | saida: pontos guardados no navegador | quem chama: pagina Game
//   erro que pega: divergencia desta parte contra o esperado do TOP 15 apoio, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly/game.js#P06-dgshow | parte dgShow | linha 0062
//   entrada: clique concluir | saida: pontos guardados no navegador | quem chama: pagina Game
//   erro que pega: divergencia desta parte contra o esperado do TOP 15 apoio, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCAS-FIM
const DG_KEY="dragonfly-game";
// INDICE-MARCA dragonfly/game.js#P01-dgstate
function dgState(){try{return JSON.parse(localStorage.getItem(DG_KEY))||{read:{},points:0}}catch(e){return{read:{},points:0}}}
// INDICE-MARCA dragonfly/game.js#P02-dgsave
function dgSave(e){localStorage.setItem(DG_KEY,JSON.stringify(e))}
// INDICE-MARCA dragonfly/game.js#P03-dgcomplete
function dgComplete(slug,discipline){
const e=dgState(); if(e.read[slug]){dgShow(e);return}
e.read[slug]={discipline:discipline,date:new Date().toISOString()}; e.points+=100; dgSave(e); dgShow(e);
}
// INDICE-MARCA dragonfly/game.js#P04-dglevel
function dgLevel(p){const n=[0,300,700,1500,3000,6000];let i=0;n.forEach((v,j)=>{if(p>=v)i=j});return i+1}
// INDICE-MARCA dragonfly/game.js#P05-dgbadges
function dgBadges(e){
const m=[];const total=Object.keys(e.read).length;
const discs=new Set(Object.values(e.read).map(x=>x.discipline));
if(total>=1)m.push("🏅 First Flight"); if(total>=10)m.push("🏅 Reading Dragonfly");
if(discs.size>=14)m.push("All Disciplines"); return m;
}
// INDICE-MARCA dragonfly/game.js#P06-dgshow
function dgShow(e){
e=e||dgState();const el=document.getElementById("dg-score");if(!el)return;
const total=Object.keys(e.read).length;
el.innerHTML=`🎮 <strong>${e.points} points</strong> · Level ${dgLevel(e.points)} · ${total} article(s) read ${dgBadges(e).join(" ")}`;
document.querySelectorAll("[data-dg-slug]").forEach(b=>{
if(e.read[b.dataset.dgSlug]){b.textContent="✅ Mission complete (+100)";b.disabled=true}
});
}
document.addEventListener("DOMContentLoaded",()=>dgShow());
