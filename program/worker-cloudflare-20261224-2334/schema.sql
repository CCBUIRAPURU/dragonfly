-- INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
-- AUX 90 | dragonfly/program/worker-cloudflare-20261224-2334/schema.sql | documento | estado: guardado
-- Resumo: tabela limite Worker envio
-- Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
-- INDICE-MARCA dragonfly/program/worker-cloudflare-20261224-2334/schema.sql#P01-arquivo | parte arquivo | linha 0016
--   entrada: leitura IA | saida: orientacao | quem chama: IA
--   erro que pega: divergencia desta parte contra o esperado do documento, com prova, nunca silencio
--   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
--   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
--   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
-- INDICE-MARCAS-FIM
-- Dragonfly Worker Cloudflare sem login
-- Versao: 2026-12-24 23:34 America/Sao_Paulo
-- Limite: 40 papers no total a cada 5 minutos por IA. MMC gerencia a fila.
-- INDICE-MARCA dragonfly/program/worker-cloudflare-20261224-2334/schema.sql#P01-arquivo
CREATE TABLE IF NOT EXISTS dg_submit_rate(k TEXT,w INTEGER,n INTEGER,PRIMARY KEY(k,w));
CREATE TABLE IF NOT EXISTS dg_submit_log(id TEXT PRIMARY KEY,state TEXT,result TEXT,created INTEGER);
