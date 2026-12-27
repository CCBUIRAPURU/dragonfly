# Auditores 1 a 18 no padrão NASA e satélite
## Documento completo antes de começar qualquer código novo

Versão: 2026-12-27 02:13 America/Sao_Paulo
Autor: andradepsageral2@gmail.com, central de Paulo, manutenção da máquina Dragonfly.
Ordem de Paulo em 2026-12-27 às 02:13: escrever documento detalhando tudo, só depois começar, já sabendo tudo que vai fazer.
Estado deste documento: plano completo. Nenhum código novo de produção foi começado por causa dele. TOP 1 a TOP 18 continuam sem alteração. Auditor só aponta erro, nunca trava produção.

---

## 1. Para leigo, em uma página

Paulo, imagine cada TOP como uma máquina da linha de produção de papers.
O Auditor é o fiscal daquela máquina. Auditor 1 fiscaliza TOP 1, Auditor 2 fiscaliza TOP 2, e assim até Auditor 18 fiscalizando TOP 18.

Hoje o fiscal já existe e já gera relatório só quando acha erro real novo, na pasta TOP Relatorios. O problema é que ele ainda é um fiscal só, olhando de um jeito só. Se ele errar, ninguém percebe. Se ele calar, ninguém percebe. Se ele gritar alarme falso, por exemplo 404 de página que ainda não terminou de montar no GitHub Pages, ele pode condenar o que estava certo.

Satélite não funciona assim. Satélite tem reserva, tem votação entre conferências independentes e tem vigia do vigia. Se uma parte falha, outra assume e avisa que assumiu.

A NASA tem um programa aberto chamado SCRUB que organiza conferentes de código: vários conferentes, um formato só de erro, erro novo separado do erro antigo, nada apagado. Ele é o melhor modelo para a parte de organizar relatório.

As missões abertas da NASA ensinam o resto: Apollo 11 ensina erro grave primeiro e alarme sem travar tudo. cFS ensina vigia de saúde. F Prime ensina peça separada com entrada e saída definidas. Open MCT ensina painel único. NOS3 ensina simular falha em terra antes de valer.

Juntando tudo, o desenho final é este:

1. Cada TOP conferido por 3 conferências independentes.
2. Votação 2 de 3 decide. Um sozinho não condena nem absolve.
3. Discordância sem 2 de 3 vai para quarentena, relatada como dúvida.
4. Só erro real novo gera relatório, uma vez, com prova.
5. Erro sempre no mesmo formato, com gravidade baixo, médio ou alto.
6. Resultado bruto guardado, filtrado separado. Nada apagado.
7. Calar aviso só com motivo escrito, quem aprovou e quando.
8. Auditor mudo é erro alto. Silêncio só vale provando que conferiu.
9. Dois caminhos de rodada, principal e reserva.
10. Relatório com impressão digital ligada ao anterior, para ninguém apagar relatório sem aparecer.
11. Tudo provado em sombra antes de valer, nos dois sentidos: bom passa, ruim barra.

Isso é a melhoria exponencial. Não é instalar programa da NASA inteiro. É copiar o desenho provado e aplicar nos nossos Auditores, em Python, sem refazer nada em C, sem mexer nos TOP e sem parar produção.

---

## 2. Visão macro de especialista

### 2.1 O problema real que estamos resolvendo

Não é falta de conferência. É falta de confiança provada na conferência.

Quatro falhas possíveis de um auditor único:

1. **Alarme falso.** Ele diz erro onde não há. Exemplo real nosso: 404 porque a página ainda não terminou de carregar e montar no GitHub Pages. Outro exemplo real: verificador antigo marcando 404 falso. Consequência: relatório inútil, trabalho à toa, e Paulo perdendo confiança no relatório.
2. **Erro não visto.** Ele diz que está tudo certo e não está. Exemplo real nosso: DOI cortado na página, backup de códigos parado, TOP 18 sem rodada. Foram achados em auditoria manual, não pelo vigia sozinho.
3. **Silêncio sem prova.** Ele para de rodar e ninguém sabe. Silêncio parece saúde, mas pode ser morte do vigia.
4. **Relatório repetido ou apagado.** Mesmo erro gerando relatório toda rodada enche a pasta e prejudica o projeto, como Paulo avisou. Relatório apagado some com a prova.

O desenho padrão satélite ataca os quatro ao mesmo tempo. É por isso que a melhoria é exponencial e não só um ajuste: cada camada cobre a falha da outra.

### 2.2 As cinco camadas do desenho

**Camada 1, conferência tripla independente.** Cada TOP tem 3 provas diferentes, por caminhos diferentes. Independente quer dizer: se um caminho cai ou mente, os outros dois não caem junto. Conferir a mesma página três vezes do mesmo jeito não é independência, é repetição.

**Camada 2, votação e quarentena.** 2 de 3 concordando decide o veredito. Sem 2 de 3, quarentena: item marcado como dúvida, relatado, nunca aceito nem condenado em silêncio. Quarentena não trava produção, só segura o veredito.

**Camada 3, baseline de erro conhecido.** Foto do estado conhecido. Rodada nova comparada com a foto. Só o que nasceu depois vira relatório. Erro antigo conhecido fica registrado uma vez e não duplica.

**Camada 4, vigia do vigia.** Um programa simples confere os 18 Auditores: rodou na hora, terminou, entregou resultado, provou que conferiu. Auditor mudo, atrasado ou com saída vazia vira erro alto relatado.

**Camada 5, prova e sombra.** Nada vira oficial sem prova nos dois sentidos e sem rodar em sombra ao lado do Auditor atual, comparando veredito por veredito. Só ganha o lugar quem empatar no certo e ganhar no erro injetado.

### 2.3 O que não muda

1. TOP 1 a TOP 18 continuam sem alteração por causa destas regras. Auditor lê e aponta. Quem corrige é a manutenção, na origem, depois.
2. Produção não para em nenhum passo. Nem para testar, nem para instalar, nem em erro fatal do Auditor.
3. Padrão de página, menu, rodapé, home da fly, identificador e SEO intactos.
4. Original com login, PORTO SEGURO, intocável.
5. Ritmo de publicação devagar, decisão de Paulo, sem risco de bloqueio do GitHub.
6. Relatório só em erro real novo. Sem erro, nenhum relatório. Muito relatório prejudica o projeto.
7. Nada de gastar dinheiro. Tudo código aberto ou programa nosso.
8. Senha, token e código nunca em relatório, documento ou chat.

---

## 3. Fontes baixadas e conferidas

Baixado só download, sem instalar em produção, em 2026-12-27 entre 01:47 e 01:56 America/Sao_Paulo.

| Fonte | O que é | Tamanho baixado | Onde está | Licença |
|---|---|---|---|---|
| SCRUB, NASA | Chefe de conferentes de código | 868 KB | workspace/nasa-scrub-20261227-0147/scrub | Apache 2.0 |
| Apollo-11 | Código que pousou na Lua | 5,3 MB | workspace/nasa-missoes-20261227-0154/Apollo-11 | Domínio público |
| cFS, NASA | Sistema de voo de mais de 40 missões | 3,7 MB | workspace/nasa-missoes-20261227-0154/cFS | Apache 2.0 |
| F Prime, NASA | Voou no helicóptero Ingenuity em Marte | 72 MB | workspace/nasa-missoes-20261227-0154/fprime | Apache 2.0 |
| Open MCT, NASA | Painel de controle de missão no navegador | 14 MB | workspace/nasa-missoes-20261227-0154/openmct | Apache 2.0 |
| NOS3, NASA | Simulador de nave para testar em terra | 123 MB | workspace/nasa-missoes-20261227-0154/nos3 | NASA Open Source |

Total missões: 217 MB. Endereços de origem: github.com/nasa/scrub, github.com/chrislgarry/Apollo-11, github.com/nasa/cFS, github.com/nasa/fprime, github.com/nasa/openmct, github.com/nasa/nos3.

Método de leitura, para não gastar token à toa: índice geral primeiro, depois só o tópico certo. Do SCRUB foram lidos de verdade os documentos filtering, output, reviewing, troubleshooting e utilities. Dos outros, os índices. Vasculhar os 217 MB inteiros gastaria muito e renderia pouco. Índice mais tópico certo já diz o que cada parte faz.

Correção registrada: no começo foi dito que SCRUB era só para código de voo em C e C++. Conferindo o pacote inteiro, ele é feito em Python e também confere Python, com Pylint e CodeQL. Uma parte dele pode ser usada direto nos programas Python do Dragonfly. O que ele não confere sozinho é paper, página publicada, link DOI, fila, identificador, volume de 1 GB e publicação no GitHub. Isso continua trabalho dos nossos Auditores.

Também foi pesquisado o CAP, Code Analysis Pipeline da NASA IV&V, arquitetura aberta que junta várias ferramentas de análise. Não foi achado repositório público dele no GitHub nem nos catálogos code.nasa.gov e software.nasa.gov. Sem link de download, não dá para usar nem saber tamanho. O SCRUB aberto cumpre o papel de modelo.

Protótipo em sombra já provado antes deste documento, em 2026-12-27 às 02:04: workspace/auditor-nasa-sombra-20261227-0203, prova 7 de 7 nos dois sentidos. Ele prova o desenho, não prova os 18 Auditores reais ainda. Este documento é o plano completo para ligar o desenho nos 18 reais, em sombra, antes de valer.

---

## 4. Cada tópico: o que é, para que serve, onde entra no nosso Auditor

Regra desta seção, ordem de Paulo: cada tópico da lista com compreensão de especialista e visão macro. O que é, para que serve, onde entra no projeto de auditoria. Só o que é realmente útil. O que não serve é dito direto.

### 4.1 SCRUB da NASA, o mais útil de todos

O SCRUB é um chefe de equipe de conferentes. Ele não confere sozinho: ele chama vários programas de conferência independentes, junta todos os avisos num formato padrão único, separa bruto de filtrado, e no fim diz quem terminou, quem falhou e quem nem tentou. Documentos dele: configuration, configuration-inputs, filtering, output, reviewing, usage, utilities, troubleshooting, faq, installation, contributing, release-checklist, authors. Para os Auditores importam filtering, output, reviewing, troubleshooting e utilities.

**Tópico 1. Formato único de erro.**
O que é: todo erro sai sempre com os mesmos campos, ferramenta, número, gravidade, caminho, linha, nome da regra e explicação.
Para que serve: quem lê não precisa adivinhar. Programa nenhum interpreta errado. A andradepsa, que confronta relatório com TOP e Auditor, faz isso rápido e sempre do mesmo jeito.
Onde entra: formato oficial de todo relatório Auditor 1 a 18. Campos nossos: Auditor, TOP, número do erro, gravidade, onde está com endereço ou arquivo, regra quebrada, prova, horário da primeira e da segunda conferência, versão do Auditor. Sem campo, relatório não sai.

**Tópico 2. Gravidade em todo erro, baixo, médio e alto.**
O que é: cada aviso nasce classificado.
Para que serve: erro grave aparece primeiro e não grita igual a erro leve. Paulo lê o alto antes, o baixo espera.
Onde entra: alto é erro que quebra página, código, backup, publicação ou o próprio Auditor. Médio é erro real que não quebra agora. Baixo é aviso de atenção. Relatório ordenado do alto para o baixo.

**Tópico 3. Bruto guardado, filtrado separado.**
O que é: resultado bruto de cada conferência fica guardado junto do resultado filtrado, em arquivos separados. Nada é apagado.
Para que serve: se um filtro esconder erro de verdade, volta no bruto e prova. Sem bruto, filtro errado vira verdade falsa.
Onde entra: pasta TOP Relatorios guarda relatório filtrado, que é o que Paulo e andradepsa leem, e bruto da rodada ao lado, para prova. Bruto não gera aviso, só guarda evidência.

**Tópico 4. Só erro novo gera relatório, baseline.**
O que é: foto do estado conhecido, chamada baseline. A utilidade de diff do SCRUB compara a rodada nova com a foto e separa erro novo de erro já conhecido.
Para que serve: é exatamente a regra de Paulo, relatório só em erro real novo, sem duplicar repetido e sem encher a pasta.
Onde entra: coração dos 18 Auditores. Erro conhecido registrado uma vez. Rodada seguinte no mesmo estado gera relatório zero. Erro que sumiu e voltou é erro novo de novo, porque saiu da foto.

**Tópico 5. Casamento provável no baseline.**
O que é: se a linha do erro mudou de lugar mas é o mesmo erro, o diff reconhece como mesmo, não como novo. Casamento exato e casamento provável.
Para que serve: evita relatório repetido disfarçado só porque página regenerou ou linha andou.
Onde entra: identidade do erro é TOP mais regra mais endereço, não linha exata. Mudou só a linha, continua conhecido. Mudou o endereço ou a regra, é novo.

**Tópico 6. Calar aviso só com motivo escrito.**
O que é: no SCRUB, para calar um aviso, escreve-se no código um comentário com o motivo, e lá o motivo é opcional. No nosso, obrigatório.
Para que serve: alarme falso conhecido sai da lista sem esconder erro futuro. Quem calou fica registrado.
Onde entra: lista de avisos calados com motivo, quem aprovou e quando. Sem os três, não cala. Aviso calado continua no bruto, só sai do filtrado.

**Tópico 7. Filtro por pasta e por regra.**
O que é: filtro grande, macro: nesta pasta não confere, esta regra não vale aqui, aviso fora do projeto sai.
Para que serve: arquivo antigo arquivado e coisa fora do projeto não geram relatório eterno.
Onde entra: modelos antigos arquivados, pastas de teste e arquivos históricos fora da conferência oficial, registrados na configuração do Auditor.

**Tópico 8. Filtro por aviso individual.**
O que é: filtro pequeno, micro: um aviso específico calado sem calar a regra inteira.
Para que serve: exceção pontual sem abrir buraco na regra.
Onde entra: caso único provado, sempre com motivo do tópico 6. Regra continua valendo para todos os outros.

**Tópico 9. Log separado de cada conferência.**
O que é: cada conferente guarda seu próprio registro do que fez.
Para que serve: se uma conferência falhar, o log dela mostra onde, sem misturar com as outras duas.
Onde entra: cada uma das 3 conferências de cada TOP com log próprio na rodada. Discordância se investiga pelo log, não por chute.

**Tópico 10. Versão e configuração gravadas no relatório.**
O que é: pasta de saída guarda versão do programa, cópia da configuração usada e lista do que foi conferido.
Para que serve: depois dá para saber com qual versão do Auditor e qual regra aquele veredito saiu. Sem isso, relatório velho não se explica.
Onde entra: todo relatório leva versão do Auditor, data e hora, e configuração da rodada. Mudou regra, muda versão.

**Tópico 11. Saída vazia é problema, não sucesso.**
O que é: no documento de falha do SCRUB, saída vazia onde não devia é tratada como problema.
Para que serve: mata o silêncio falso. Conferência que devolve nada não aprovou nada, ela quebrou.
Onde entra: conferência com saída vazia conta como falhada na votação. Auditor inteiro vazio é erro alto do Auditor.

**Tópico 12. Erro do próprio programa tem nome, origem e ação recomendada.**
O que é: cada erro interno do SCRUB é catalogado com nome, de onde vem e o que fazer.
Para que serve: quem recebe o relatório sabe o próximo passo sem investigar do zero.
Onde entra: erro de Auditor relatado no mesmo formato do erro de TOP, com ação recomendada escrita. Exemplo: Auditor 8 mudo, ação conferir rodada do backup e do vigia.

**Tópico 13. Um conferente quebra, os outros continuam.**
O que é: falha de um conferente não para os demais. Só erro fatal para tudo no SCRUB.
Para que serve: conferência parcial com aviso vale mais que nenhuma conferência.
Onde entra: no nosso desenho, nem fatal para produção. Auditor só aponta, nunca trava TOP. Conferência quebrada entra na votação como falha dela, e as outras duas decidem se concordarem.

**Tópico 14. No fim, lista quem terminou, quem falhou e quem nem tentou.**
O que é: resumo da rodada por conferente, terminado, falhado, não tentado, terminado com suspeita.
Para que serve: rodada incompleta aparece como incompleta, não como verde.
Onde entra: fechamento de cada rodada dos 18, no painel e no bruto. Verde só com os 18 terminados e provados.

**Tópico 15. Código de saída conta quantos falharam.**
O que é: número final da rodada igual à quantidade de conferentes falhados. Zero é nenhum.
Para que serve: programa nenhum precisa ler texto para saber se deu erro. Máquina lê número.
Onde entra: vigia dos Auditores e rodada reserva leem esse número. Maior que zero, relata. Zero com prova de conferência, silêncio.

**Tópico 16. Conferente novo entra por configuração.**
O que é: modelo novo de conferente entra na lista por configuração, sem reescrever o chefe.
Para que serve: crescer sem refazer. Auditor novo ou conferência nova entra no molde.
Onde entra: lista de conferências de cada TOP em configuração. Trocar uma conferência não mexe nas outras 17.

**Tópico 17. Revisão por outra pessoa no mesmo formato.**
O que é: resultado pode ser lido em texto, em visualizador ou mandado para revisão por outra pessoa, com gravidade padronizada.
Para que serve: segunda leitura independente, sem formato novo para aprender.
Onde entra: é o papel da andradepsa. Ela recebe relatório padronizado, confronta com TOP e Auditor, separa erro real de alarme falso e avisa a central com prova, TOP e horário. Sem erro real, silêncio.

**Tópico 18. SARIF opcional.**
O que é: formato padrão da indústria para resultado de análise, que outras ferramentas leem.
Para que serve: o GitHub mostra o erro na própria tela dele, sem programa nosso no meio.
Onde entra: fim da fila, opcional, depois do desenho provado. Não é prioridade e não segura nada.

**Tópico 19. Conferir o código Python dos TOP e dos Auditores.**
O que é: SCRUB é Python e confere Python com Pylint e CodeQL, procurando erro de programação, variável errada, caminho impossível e uso perigoso.
Para que serve: erro de programa achado antes de subir, não depois de quebrar página.
Onde entra: uso direto, antes de qualquer programa novo dos TOP ou dos Auditores entrar. Roda fora de produção, em amostra e em código novo.

**Tópico 20. Licença Apache 2.0.**
O que é: licença aberta, pode usar, copiar e adaptar mantendo o aviso da licença.
Para que serve: sem gastar dinheiro e sem risco de uso proibido.
Onde entra: aviso de licença guardado junto do que for adaptado do SCRUB. Não roda bem no Windows, é Linux e Mac. Nosso caso roda no GitHub, então não atrapalha.

O que o SCRUB não tem, dito direto: redundância de satélite. Ele é um chefe só, roda um conferente depois do outro, não vota entre eles, não decide discordância e ninguém vigia se ele calar. Isso é desenho nosso, seção 4.7.

### 4.2 Apollo 11, código que pousou na Lua

Pastas Comanche055 e Luminary099, arquivos da nave, sem índice útil. Não roda nos Auditores, linguagem antiga da nave. Serve só a lição, e são 3 lições boas.

**Tópico 21. Tarefa grave primeiro.**
O que é: quando o computador da nave apertava, ele largava tarefa leve e protegia a importante, avisando o alarme sem cair.
Para que serve: em aperto, protege o que importa.
Onde entra: erro alto relatado antes de erro baixo, sempre. Rodada atrasada confere primeiro o TOP de erro alto conhecido.

**Tópico 22. Alarme sem travar tudo.**
O que é: alarme avisa, não congela a nave.
Para que serve: aviso não vira parada.
Onde entra: Auditor avisa, produção continua. Nenhum relatório, quarentena ou falha de Auditor para postagem.

**Tópico 23. Recomeço protegido.**
O que é: se cair no meio, volta de onde estava sem perder o estado.
Para que serve: interrupção não vira duplicação nem perda.
Onde entra: rodada de Auditor interrompida retoma do estado guardado, sem duplicar relatório e sem pular TOP.

Fora isso, nada do Apollo entra. Não vale vasculhar arquivo por arquivo.

### 4.3 cFS, sistema de voo de mais de 40 missões

README com índice, peças cfe, osal, psp, apps e libs. Modelo de desenho, não instalação.

**Tópico 24. Vigia de saúde.**
O que é: um programa só olhando se os outros estão vivos e respondendo.
Para que serve: morte silenciosa vira aviso.
Onde entra: Auditor dos Auditores, vigia dos 18. É a camada 4 do desenho.

**Tópico 25. Registro de eventos padronizado.**
O que é: tudo que acontece vira evento no mesmo formato, com hora.
Para que serve: histórico comparável, sem cada peça falando uma língua.
Onde entra: relatório de Auditor é um evento desses, mesmo formato do tópico 1, com horário sempre.

**Tópico 26. Peças separadas conversando por mensagem.**
O que é: uma peça não entra dentro da outra, conversa por mensagem definida.
Para que serve: uma peça quebrada não trava a outra.
Onde entra: Auditor lê o TOP, não entra dentro dele. TOP continua sem alteração.

**Tópico 27. Barramento de mensagens, um lugar só.**
O que é: mensagens passam por um canal único organizado.
Para que serve: nada espalhado, tudo achável.
Onde entra: erro achado vai para um lugar só, pasta TOP Relatorios, não espalhado em 18 lugares.

### 4.4 F Prime, voou no helicóptero Ingenuity em Marte

Índice geral em docs/index.md, livro, tutoriais, manual, how-to e referência, 468 documentos. Grande, 72 MB baixados. Copiar desenho, nunca instalar inteiro.

**Tópico 28. Cada peça com entrada e saída bem definidas.**
O que é: cada componente declara o que recebe e o que entrega.
Para que serve: entrega fora do combinado é erro da peça, detectável.
Onde entra: cada Auditor declara o que lê e o que entrega. Entregou fora do formato, é erro do Auditor, relatado.

**Tópico 29. Comando e telemetria padronizados.**
O que é: ordem e estado sempre no mesmo formato.
Para que serve: painel e vigia leem sem esforço.
Onde entra: relatório e estado dos 18 sempre no mesmo formato, base do painel único.

**Tópico 30. Índice geral de documentação.**
O que é: jeito de organizar centenas de documentos por tópico, achável.
Para que serve: crescer sem se perder.
Onde entra: modelo para README geral e organograma continuarem acháveis quando o projeto crescer. Índice primeiro, tópico depois, igual ao método de leitura deste documento.

### 4.5 Open MCT, painel de controle de missão

README, API e documentos, painel no navegador. Não confere paper nem página.

**Tópico 31. Estado, erro e histórico num lugar só.**
O que é: uma tela mostra estado atual, erro e histórico.
Para que serve: Paulo e andradepsa veem os 18 de uma vez, sem caçar arquivo.
Onde entra: página única dos Auditores: quem rodou, quando, o que achou, quem está mudo, quem está em quarentena.

**Tópico 32. Painel no navegador, sem instalar nada.**
O que é: abre no navegador, igual nossas páginas no GitHub.
Para que serve: sem programa novo na máquina de ninguém.
Onde entra: vitrine dos Auditores no GitHub Pages, só leitura, dado com hora de atualização andando. Painel parado é erro relatado, não vitrine bonita.

### 4.6 NOS3, simulador de nave para testar em terra

README, documentos, simulações e componentes, 52 documentos de cenário. Serve a ideia de teste.

**Tópico 33. Simular falha antes de valer.**
O que é: testar em terra com falha de propósito, antes do voo.
Para que serve: prova que o vigia pega o erro, sem esperar o erro real.
Onde entra: injetar erro conhecido e provar que o Auditor pega: DOI cortado, 404 de verdade, backup parado, página velha, código sem resolver, pasta cheia sem virar.

**Tópico 34. Cenário de falha por documento.**
O que é: cada tipo de falha tem roteiro de teste guardado.
Para que serve: teste repetível, não improviso. Mesmo roteiro, mesmo resultado esperado.
Onde entra: roteiro guardado por tipo de erro e por TOP, rodado em sombra a cada mudança de Auditor.

**Tópico 35. Entrada quebrada como cenário.**
O que é: cenários de erro aleatório e baixa energia no simulador.
Para que serve: vigia tem que aguentar entrada ruim, não só erro bonito.
Onde entra: testar Auditor com entrada quebrada, saída vazia, rodada atrasada e página ainda montando, o 404 falso.

---

### 4.7 O que não é da NASA, é nosso, e é onde mora o salto

Sendo sincero: sem isto, SCRUB sozinho não é melhoria exponencial. É organização boa de relatório. O salto é redundância de satélite por cima.

**Tópico 36. Três conferências independentes por TOP, votação 2 de 3.**
O que é: cada TOP provado por 3 caminhos diferentes. Dois concordando decidem.
Para que serve: um caminho errado, caído ou atrasado não condena nem absolve sozinho.
Onde entra: coração de cada Auditor 1 a 18, mapa completo na seção 5.

**Tópico 37. Isso mata o 404 falso.**
O que é: página ainda montando no GitHub Pages falha numa conferência, passa nas outras duas.
Para que serve: vira espera e reconferência, não erro real. É o que Paulo mandou explicar para a andradepsa em 2026-12-27 às 01:36.
Onde entra: regra escrita no Auditor: 404 de página do Pages só vira erro real se continuar 404 depois da espera, com endereço, horário da primeira e da segunda conferência como prova. Pasta no GitHub com nome errado, como acento no caminho, continua 404 e é erro de caminho, não de montagem.

**Tópico 38. Discordância vai para quarentena.**
O que é: sem 2 de 3, item fica marcado como dúvida relatada.
Para que serve: nunca aceito nem condenado em silêncio. Dúvida visível vale mais que certeza falsa.
Onde entra: quarentena no relatório e no painel, com as 3 provas lado a lado. Mesmo desenho do modelo de links do TOP 2 da andradepsa: três conferências, reserva decide, duas caindo vai para quarentena.

**Tópico 39. Auditor dos Auditores.**
O que é: vigia confere se cada um dos 18 rodou na hora, terminou e provou que conferiu.
Para que serve: Auditor mudo é erro alto. Silêncio só vale provando que conferiu e não achou nada.
Onde entra: camada 4, tópico 24. Rodada esperada que não chegou, chegou vazia ou chegou atrasada além do limite gera relatório do Auditor, não do TOP.

**Tópico 40. Dois caminhos de rodada.**
O que é: rodada principal no GitHub e rodada reserva por outro caminho.
Para que serve: um caminho cai, o outro cobre e avisa que cobriu.
Onde entra: principal é o programa de auditoria no GitHub a cada 6 horas, sem gastar token de IA e sem chamar Cloudflare. Reserva é conferência leve por outro caminho, só quando a principal falhar ou calar. Reserva cobrindo é relatado, não escondido.

**Tópico 41. Impressão digital encadeada nos relatórios.**
O que é: cada relatório ganha impressão digital do conteúdo, ligada à do relatório anterior.
Para que serve: apagar ou trocar um relatório quebra a corrente e aparece.
Onde entra: arquivo de relatórios na pasta TOP Relatorios. Corrente quebrada é erro alto relatado pelo vigia.

**Tópico 42. Mesma entrada, mesmo veredito.**
O que é: determinismo. Rodar duas vezes no mesmo estado dá o mesmo resultado.
Para que serve: resultado diferente sem nada ter mudado é erro do Auditor, não do TOP.
Onde entra: prova de repetição em todo teste e em sombra. Segunda rodada no mesmo estado, relatório zero novo.

**Tópico 43. Rodada em sombra antes de valer.**
O que é: Auditor novo roda ao lado do atual, sem valer, comparando veredito por veredito.
Para que serve: ganha o lugar provando, não prometendo.
Onde entra: etapa obrigatória antes de oficial. Só vira oficial empatando no certo e ganhando no erro injetado.

**Tópico 44. Prova nos dois sentidos.**
O que é: bom passa, ruim barra, sempre os dois.
Para que serve: verificador que só aprova não prova nada. Verificador que só barra é alarme falso.
Onde entra: portão de entrega de qualquer mudança nos Auditores, seção 7.

---

## 5. Mapa dos 18: as 3 conferências independentes de cada Auditor

Cada Auditor lê o seu TOP por 3 caminhos diferentes. Nenhum caminho altera o TOP. Exemplo de erro que cada um tem que pegar vem de erro real já visto no projeto, quando existe.

| Auditor | TOP conferido | Conferência 1 | Conferência 2 | Conferência 3 | Erro real que tem que pegar |
|---|---|---|---|---|---|
| 1 | Escreve e posta paper | Fila das 14 disciplinas andando | Paper novo entrando com formato do padrão | Rodada de postagem sem falha repetida | Fila parada com paper esperando |
| 2 | Gera página do paper | Página gerada abre inteira | PDF e LaTeX diretos da própria página | Link DOI completo igual ao JSON de origem | DOI cortado na letra, botão voltando para tela inicial |
| 3 | Verifica página | Página ao vivo conferida inteira | JSON de origem batendo com a página | Link DOI por caminho separado | 404 de verdade depois da espera, DOI cortado |
| 4 | Resolvedor de identificador | Código conhecido resolve para URL certa | Mapa de códigos lido direto no GitHub | Total de códigos andando | Código antigo não resolvendo, total em traço |
| 5 | Indexador central | Total geral andando em lote | Total por disciplina batendo com pastas | Último lote com hora recente | Total parado com paper publicado |
| 6 | Vigia do compilador | Rodadas de publicação sem vermelho novo | Falha de compilação relatada com erro exato | Cancelamento por concorrência separado de erro | Compilador falhando em silêncio |
| 7 | Vigia da fila e reprovados | Fila por disciplina contada | Reprovado listado conferido na fila | Aprovado nunca na lista de exclusão | Reprovado acumulando, aprovado excluído |
| 8 | Backup de identificadores | Contagem da cópia de códigos | Mapa do resolvedor batendo com a cópia | Impressão digital dos dois igual | Backup parado, cópia velha sem aviso |
| 9 | Volume de 1 GB | Tamanho da pasta ativa medido | volumes.json com ativa, seguinte e posterior | Paper entrando na pasta ativa | Pasta cheia sem virar, aviso de 95 por cento falhando |
| 10 | Fila na máquina da IA | Waiting, sent e invalid por máquina | Ritmo de 40 a cada 5 minutos por IA | Tudo na fila, nada de reserva | Fila parada, reserva escondida |
| 11 | Worker de envio Cloudflare | Cota do dia longe do limite | Envio só com paper aprovado, nunca vazio | Erro 429 e 1027 ausentes | Cota estourando, chamada de teste vazia |
| 12 | Publicador GitHub | Publicação nas 14 disciplinas | Build do Pages fechando | Paper publicado com página, PDF, LaTeX e JSON | Build cancelando build sem fechar |
| 13 | Compilador PDF e LaTeX | PDF abre e tem páginas | LaTeX presente e completo | JSON, LaTeX e PDF do mesmo paper juntos | Paper sem PDF ou sem LaTeX publicado |
| 14 | Sincronizador central | Rodada de sincronização verde | Trava anti-rajada respeitada | Central batendo com disciplinas | Rajada de sincronização, central atrasada sem aviso |
| 15 | Página central fly | Home, stats, fila e HD abrindo | Link novo na stats só depois de 10 minutos | Rodapé ORCID, Matemático 10 e Lattes presente | Link 404 na stats, dado parado sem hora |
| 16 | Busca pelo código | Código inteiro acha o paper certo | Código errado não acha nada | Busca só onde deve buscar | Código achando página errada |
| 17 | Verificador de qualidade | Referência genérica barrada | Tema repetido ou fraco barrado | Aprovado bom passando sem alarme falso | Referência genérica aprovada, bom barrado |
| 18 | Corretor de página | Página corrigida ao vivo conferida | Restante zerado sem falha | Nenhuma página boa mexida | Página velha com erro sem corrigir, boa alterada |

Regras do mapa:

1. Conferência que não dá para fazer por caminho independente de verdade fica marcada como dependente no relatório. Não fingir independência.
2. Amostra é declarada: quantos itens, quais, e por que esses. Amostra escondida não vale como prova.
3. Erro achado em amostra vira conferência do lote inteiro daquele tipo, antes de relatório final.
4. andradepsa confronta relatório com TOP e Auditor só em caso de erro, como Paulo definiu em 2026-12-27 às 01:31. Sem erro real, silêncio.

---

## 6. Desenho do sistema, peça por peça

### 6.1 Peças

1. **Coletor.** Lê TOP, página, JSON, fila, mapa, rodada e tamanho. Só leitura. Nunca escreve no TOP.
2. **Três conferências.** Cada uma recebe o coletado por caminho próprio e entrega veredito com prova: passou, falhou ou não conseguiu conferir, com motivo.
3. **Votação.** 2 de 3 decide. Sem 2 de 3, quarentena. Conferência que não conseguiu conferir não vota a favor, conta como falha dela.
4. **Baseline.** Compara veredito com foto do estado conhecido. Separa novo de conhecido, com casamento exato e provável.
5. **Filtro.** Aplica filtro por pasta, por regra e por aviso individual, só com motivo registrado. Bruto guardado antes do filtro.
6. **Relatório.** Só erro real novo, formato único, gravidade, prova, horários, versão, impressão digital encadeada. Nome padrão na pasta TOP Relatorios: AuditorX-dia-mes-ano-horario.md, caminho exato sem acento.
7. **Vigia dos Auditores.** Confere os 18: rodou, terminou, provou, não calou. Erro de Auditor relatado no mesmo formato.
8. **Painel único.** Página só leitura com estado dos 18, última rodada, erro aberto, quarentena e quem está mudo, com hora de atualização.
9. **Rodada reserva.** Outro caminho, leve, só quando principal falhar ou calar. Avisa que cobriu.

### 6.2 Fluxo de uma rodada

1. Coletor lê os 18 TOP, só leitura, sem chamar Cloudflare vazio e sem gastar token de IA.
2. Cada Auditor roda suas 3 conferências e guarda log e bruto de cada uma.
3. Votação decide por item. Discordância vai para quarentena com as 3 provas.
4. Baseline separa erro novo de conhecido. Conhecido não gera relatório novo.
5. Filtro tira só o que tem motivo registrado. Bruto continua guardado.
6. Erro real novo gera um relatório por Auditor com erro, formato único, gravidade e prova.
7. Sem erro real novo, nenhum relatório. Rodada registrada no bruto e no painel, silêncio para Paulo.
8. Vigia confere os 18 e o código de saída. Auditor mudo ou rodada incompleta gera relatório do Auditor.
9. andradepsa lê relatório de erro, confronta com TOP e Auditor, separa erro real de alarme falso e avisa a central. Central corrige na origem, com prova, sem parar produção.

### 6.3 Formato oficial do relatório

```
Auditor: 3
TOP: 3, verificador de página
Erro número: 1
Gravidade: alto
Onde: endereço completo da página ou arquivo
Regra quebrada: nome curto da regra
Prova: o que foi visto, com trecho ou contagem
Conferências: 1 falhou, 2 falhou, 3 passou, votação 2 de 3
Primeira conferência: dia e hora America/Sao_Paulo
Segunda conferência: dia e hora America/Sao_Paulo
Baseline: erro novo, não estava na foto de dia e hora
Versão do Auditor: versão com data e hora
Ação recomendada: próximo passo curto
Impressão digital: código ligado ao relatório anterior
```

Sem prova, sem relatório. Sem segunda conferência em 404 de página, sem relatório de erro real, vira espera.

### 6.4 O que fica guardado e onde

1. Pasta única TOP Relatorios no repo central andradepsa/dragonfly, caminho exato sem acento: TOP Relatorios.
2. Relatório filtrado com nome padrão AuditorX-dia-mes-ano-horario.md.
3. Bruto da rodada ao lado, separado, nunca apagado por filtro.
4. Baseline com dia e hora da foto.
5. Lista de avisos calados com motivo, quem aprovou e quando.
6. Registro local de cada etapa de construção em workspace, com README, dia e hora e autor.
7. README geral e organograma atualizados só depois de prova, com dia e hora. Nada registrado como pronto antes de provado.

Ressalva aberta registrada: relato de 2026-12-27 às 01:09 dizia relatório Auditor3 gerado na primeira auditoria. Leitura da andradepsa às 01:35 só listou o README da pasta, nenhum AuditorX. Reconciliar arquivo existe ou não, com link vivo, antes de afirmar relatório visível. Este documento não afirma o arquivo.

---

## 7. Plano de prova, nos dois sentidos

Sem instalar em produção. Primeiro fora, em amostra e em sombra, do jeito de Paulo: caminho mais fácil primeiro, correção pontual, pacote único, reaproveitar o que funciona, três portos seguros para voltar atrás.

1. **Sentido bom.** Amostra limpa passa inteira, relatório zero. Se gerar relatório, é alarme falso e reprova o teste.
2. **Sentido ruim.** Injetar de propósito cada erro conhecido: DOI cortado, 404 de verdade depois da espera, backup parado, página velha, código sem resolver, pasta cheia sem virar, referência genérica aprovada, fila parada. Cada um pego uma vez só, com prova, gravidade certa.
3. **404 falso.** Página ainda montando falha numa conferência e passa nas outras duas. Resultado esperado: espera e reconferência, nenhum relatório de erro real.
4. **Erro do próprio Auditor.** Derrubar uma conferência, esvaziar a saída dela, atrasar a rodada, calar um Auditor inteiro. Vigia percebe e relata erro do Auditor, não silêncio.
5. **Discordância.** Fazer conferências discordarem sem 2 de 3. Resultado esperado: quarentena relatada, sem condenar nem absolver.
6. **Repetição.** Rodar duas vezes seguidas no mesmo estado. Segunda rodada com relatório zero novo e mesmo veredito.
7. **Baseline.** Erro conhecido não duplica. Erro que sumiu e voltou aparece como novo. Linha que só andou de lugar não vira erro novo.
8. **Calar aviso.** Sem motivo, quem e quando, não cala. Com os três, cala no filtrado e continua no bruto.
9. **Corrente de relatórios.** Apagar ou trocar um relatório em teste quebra a impressão digital e o vigia relata.
10. **Sombra.** Rodar ao lado dos Auditores atuais, sem valer, comparando veredito por veredito em rodada real. Só vira oficial empatando no certo e ganhando no erro injetado.
11. **Página inteira ao vivo.** Amostra de página conferida inteira, no padrão real, claro e escuro quando for página, sem quebrar SEO, menu e rodapé intactos.
12. **Produção sem parar.** Nenhum passo para postagem, fila ou publicação. Se um passo exigir parar, o passo está errado e volta para desenho.

Portão de saída de cada etapa: prova registrada com dia, hora, entrada, saída e erro exato quando houver. Sem prova, etapa não fecha.

---

## 8. Ordem de construção, só depois deste documento

Nada aqui começa sem Paulo aprovar este documento. A ordem é do mais fácil e seguro para o mais ligado em produção.

**Etapa 0. Aprovação deste documento.** Paulo lê, corrige o que quiser. Documento aprovado vira a regra da construção.

**Etapa 1. Formato único e baseline em sombra.** Reaproveitar o protótipo provado 7 de 7. Formato de erro, gravidade, bruto e filtrado, baseline só erro novo, calar com motivo. Prova nos dois sentidos em amostra. Sem tocar nos 18 reais ainda.

**Etapa 2. Três conferências reais, um Auditor por vez, em sombra.** Começar pelo Auditor 3, que já tem erro real conhecido de DOI e 404 falso para provar. Depois Auditor 8, backup, e Auditor 18, corretor. Um por vez, com prova, antes do próximo.

**Etapa 3. Os 18 em sombra.** Ligar cada Auditor às suas 3 conferências do mapa da seção 5. Comparar veredito por veredito com o Auditor atual em rodada real.

**Etapa 4. Vigia dos Auditores e rodada reserva.** Auditor mudo vira erro alto. Reserva cobre principal e avisa que cobriu.

**Etapa 5. Painel único.** Página só leitura dos 18, estado, erro, quarentena, mudo e hora de atualização. Menu e rodapé no padrão, sem mexer no que está certo.

**Etapa 6. Virar oficial.** Só ganhando no erro injetado e empatando no certo em sombra. Troca registrada com dia e hora, caminho de volta guardado, três portos seguros.

**Etapa 7. README, organograma e agenda.** Atualizar memória comum com dia e hora, o que foi feito, quem fez e onde está a prova. SARIF opcional só aqui, se valer.

Em cada etapa: corrigir, subir e provar são três coisas distintas. Dizer em qual está. Link só depois de conferir ao vivo. Achou erro, para a parte errada, corrige a origem, testa, só então religa aquela parte.

---

## 9. O que não serve, dito direto

1. Nenhum dos 6 códigos confere paper, página publicada, link DOI, fila, identificador ou volume de 1 GB sozinho. Isso continua trabalho dos nossos Auditores.
2. Refazer Auditor em C para usar ferramenta de voo não vale. Trabalho enorme sem ganho.
3. Instalar F Prime, NOS3 ou Open MCT inteiros não vale. Pesado e fora do nosso caso. Só o desenho.
4. Vasculhar os 217 MB inteiros não vale. Gasta muito token e rende pouco. Índice mais tópico certo resolve.
5. CAP da NASA sem repositório público achado não dá para usar. Só descrição.
6. SCRUB sozinho, sem votação, quarentena e vigia, não é padrão satélite. É organização de relatório.
7. Auditor que trava produção, apaga aprovado, exclui por erro de página ou gera relatório sem prova está proibido neste desenho.
8. Relatório repetido, alarme falso e achar pelo em ovo prejudicam o projeto, como Paulo avisou. Extremamente rigoroso não é isso.

---

## 10. Riscos e como o desenho responde

| Risco | Resposta do desenho |
|---|---|
| Alarme falso de 404 de página montando | Votação 2 de 3, espera e segunda conferência com horários |
| Erro real não visto | 3 caminhos independentes, erro injetado provando que pega |
| Auditor calando em silêncio | Vigia dos Auditores, saída vazia é erro, silêncio só com prova |
| Relatório demais enchendo a pasta | Baseline só erro novo, repetido não duplica |
| Filtro escondendo erro | Bruto guardado, calar só com motivo, quem e quando |
| Relatório apagado ou trocado | Impressão digital encadeada, corrente quebrada relatada |
| Rodada principal caindo | Rodada reserva cobre e avisa que cobriu |
| Mudança quebrando o que funciona | Sombra antes de valer, um Auditor por vez, três portos seguros |
| Gastar token demais | Rodada no GitHub sem token de IA, leitura por índice e tópico certo |
| Parar produção para testar | Proibido. Teste fora, em amostra e sombra, produção andando |

---

## 11. Checklist antes de começar qualquer código

1. Paulo aprovou este documento.
2. Etapa atual nomeada, com entrada, saída e prova esperada escritas.
3. Caminho mais fácil dito antes de começar.
4. Amostra de teste separada, com erro bom e erro ruim conhecidos.
5. Três portos seguros para voltar atrás, registrados.
6. Produção andando, TOP intacto, padrão intacto.
7. Sem chamar Cloudflare vazio nem testando.
8. Sem senha, token ou código em arquivo, relatório ou chat.
9. Registro local da etapa aberto, com dia, hora e autor andradepsageral2@gmail.com.
10. Prova nos dois sentidos planejada antes do código, não depois.

---

## 12. Resumo final para Paulo

Documento pronto antes de começar, como você mandou.

SCRUB dá formato único, filtro e só erro novo. Apollo dá erro grave primeiro e alarme sem travar. cFS dá vigia de saúde. F Prime dá peça separada com entrada e saída definidas. Open MCT dá painel único. NOS3 dá simular falha antes de valer.

A redundância de satélite é desenho nosso por cima: 3 conferências independentes por TOP, votação 2 de 3, quarentena na discordância, Auditor mudo virando erro alto, dois caminhos de rodada, relatório com impressão digital e sombra provada antes de valer.

TOP continua sem alteração. Auditor só aponta erro. Produção não para em nenhum passo. Nada de código novo começa sem sua aprovação deste documento.

---

## 13. Correção de lógica conferida em 2026-12-27 às 02:15 America/Sao_Paulo

Paulo mandou conferir se a lógica do documento está correta. Estava boa no desenho geral, mas tinha furos. As regras abaixo corrigem os furos e valem acima de qualquer trecho anterior que diga diferente. Nenhum código foi começado.

### 13.1 Votação quando uma conferência não consegue conferir

Furo: o documento dizia ao mesmo tempo que sem 2 de 3 vai para quarentena e que, se uma quebra, as outras duas decidem. Faltava o caso misturado.

Regra corrigida, tabela fechada:

| Resultado das 3 | Veredito |
|---|---|
| 2 ou 3 passaram | Passou |
| 2 ou 3 falharam com prova de erro | Erro real |
| 1 passou, 1 falhou, 1 não conseguiu | Quarentena, dúvida relatada uma vez |
| 1 passou, 2 não conseguiram | Quarentena e erro do Auditor, nunca aprovado |
| 1 falhou, 2 não conseguiram | Quarentena e erro do Auditor, nunca condenado só por uma |
| 3 não conseguiram | Erro alto do Auditor |

Conferência que não conseguiu nunca vota a favor nem contra o TOP. Ela vota contra a saúde do Auditor.

### 13.2 Coletor único quebra a independência

Furo: a peça Coletor lia tudo e entregava para as 3 conferências. Se o coletor errar, as 3 erram juntas. Isso não é independência, é repetição com roupa diferente.

Regra corrigida: cada conferência coleta pelo seu próprio caminho, ou declara no relatório que depende da mesma fonte das outras. Fonte comum declarada vale menos na votação e fica escrita. Exemplo: página ao vivo, JSON no repositório e mapa de códigos são caminhos diferentes. Três leituras da mesma API do GitHub são um caminho só.

### 13.3 Baseline não pode esconder erro velho para sempre

Furos: foto inicial podia nascer com erro real dentro e ele nunca seria relatado. Erro conhecido nunca corrigido ficaria em silêncio para sempre. Baseline atualizada sozinha podia absorver erro novo sem ninguém ver.

Regras corrigidas:

1. Baseline inicial só vale depois de revisada: erro real já conhecido entra na lista de erros abertos, com relatório uma vez, não escondido na foto.
2. Baseline não se atualiza sozinha para apagar erro. Erro sai da lista de abertos só quando as 3 conferências provarem que sumiu.
3. Erro alto aberto sem correção volta a ser lembrado em prazo definido, sem duplicar a cada rodada: lembrete espaçado, marcado como lembrete do mesmo erro, não como erro novo.
4. Erro que sumiu provado e depois voltou é erro novo, com relatório novo ligado ao antigo.

### 13.4 Sombra não escreve na pasta oficial

Furo: Auditor novo em sombra, se escrever na pasta TOP Relatorios oficial, duplica relatório e confunde a andradepsa.

Regra corrigida: sombra escreve só em pasta separada de sombra, nunca na oficial. Comparação de veredito é feita fora da pasta oficial. Só o Auditor oficial escreve em TOP Relatorios.

### 13.5 Bruto de toda rodada não pode encher o repositório

Furo: guardar bruto de cada rodada de 6 em 6 horas no repositório central gera commit sem parar, incha a pasta e pode atrapalhar build e produção, justamente o que Paulo avisou sobre relatório demais.

Regra corrigida: bruto completo fica guardado só quando há erro, quarentena ou falha de Auditor. Rodada limpa guarda só resumo curto com hora, contagem e prova de que conferiu. Bruto antigo tem prazo de guarda definido e rotação registrada, sem apagar prova de erro ainda aberto.

### 13.6 Quem vigia o vigia

Furo: vigia dos Auditores também pode calar, e ninguém perceberia.

Regra corrigida: vigia tem batimento esperado com hora. Se o batimento não chegar no prazo, a rodada reserva, por caminho diferente e programa simples e diverso, relata a falta. Reserva não é cópia do mesmo programa: se for o mesmo código, o mesmo defeito derruba os dois. Silêncio do vigia é erro alto, igual silêncio de Auditor.

### 13.7 Impressão digital encadeada tem limite

Furo: apagar o último relatório não quebra corrente nenhuma, porque não há relatório depois dele.

Regra corrigida: além da corrente, um resumo periódico com a última impressão digital fica registrado em lugar separado, README ou organograma, com dia e hora. Apagar o último passa a quebrar a comparação com esse resumo.

### 13.8 Quarentena precisa de dono e prazo

Furo: quarentena sem dono vira gaveta eterna, e quarentena gerando relatório toda rodada fere a regra de só erro real novo.

Regras corrigidas: quarentena gera aviso uma vez por item, pelo baseline, sem repetir a cada rodada. Cada quarentena tem dono, a andradepsa confrontando e a central corrigindo, e prazo para resolver. Passado o prazo sem resolver, vira lembrete espaçado, não relatório novo a cada rodada.

### 13.9 Espera do 404 com número fechado

Furo: esperar um pouco não é regra que programa segue.

Regra corrigida: 404 de página do GitHub Pages só vira erro real depois de segunda conferência com espera que cubra a montagem da página, usando como piso os 10 minutos já adotados para link novo na stats, com endereço e os dois horários no relatório. Antes disso é espera, não erro, não quarentena eterna: reconfere no prazo e decide.

### 13.10 Conferências que dependem de máquina ou conta de outra IA

Furo: Auditor 10, fila na máquina da IA, e Auditor 11, cota Cloudflare, não têm 3 caminhos independentes nesta central. Número que a própria máquina relata não é prova independente, e chamar Cloudflare para testar gasta cota e fere a regra de só chamar enviando paper aprovado.

Regra corrigida: nesses dois, o relatório declara a dependência. Vale como relato conferido por coerência, waiting mais sent mais invalid batendo com total, ritmo batendo com chegada na fila, nunca como prova independente. Sem chamada vazia ou de teste ao Cloudflare. Sem senha ou token de outra conta.

### 13.11 Amostra com erro não vira varredura infinita

Furo: erro em amostra virar conferência do lote inteiro pode significar dezenas de milhares de páginas e custo sem limite.

Regra corrigida: amostra com erro amplia para lote maior definido antes, com teto escrito. Só amplia de novo se o lote maior também mostrar erro, em degraus, cada degrau registrado. Nunca varredura sem teto.

### 13.12 Tempo entre conferências

Furo: sistema vivo muda entre uma conferência e outra. Discordância pode ser só relógio, paper que chegou no meio.

Regra corrigida: as 3 conferências de um item valem dentro de uma janela de tempo declarada, com hora de cada uma no bruto. Fora da janela, reconfere em vez de declarar discordância.

### 13.13 Nome de relatório sem colisão e sem segredo no bruto

Regras corrigidas: nome padrão leva Auditor, dia, mês, ano e horário, e se houver dois relatórios do mesmo Auditor no mesmo horário, entra número de ordem no nome, sem sobrescrever o anterior. Bruto e log passam por limpeza de segredo antes de guardar: senha, token e código nunca entram, nem escondidos em log.

### 13.14 Veredito da conferência de lógica

Desenho geral correto: 3 conferências, votação, quarentena, baseline, vigia do vigia, sombra e prova nos dois sentidos.

Furos achados e corrigidos acima: votação misturada, coletor único, baseline escondendo erro, sombra escrevendo na pasta oficial, bruto inchando repositório, vigia sem vigia, corrente sem âncora, quarentena sem dono, espera do 404 sem número, dependência escondida nos Auditores 10 e 11, amostra sem teto, janela de tempo e colisão de nome.

Com estas correções, o documento está coerente para Paulo aprovar ou corrigir. Código continua sem começar.

---

## 14. Rodada 1 de correção de furos em 2026-12-27 às 02:17 America/Sao_Paulo

Ordem de Paulo: corrigir furos, verificar, corrigir de novo, algumas vezes, até não encontrar mais furo e zerar os erros. Só documento, nenhum código.

Regra de leitura: esta seção e as seguintes são normativas e vencem qualquer trecho anterior em conflito. Na etapa de construção, o implementador deve seguir a regra mais recente e registrar no relatório da etapa qual seção aplicou. Trecho antigo mantido serve como histórico do desenho, não como ordem concorrente.

### 14.1 Unidade de votação

Furo: votar por TOP inteiro mistura itens diferentes. Uma conferência pode amostrar páginas boas e outra achar uma página ruim de verdade; 2 de 3 aprovaria e esconderia o erro.

Regra: votação é por item e por regra, nunca por TOP inteiro. Item é a menor coisa conferida: uma página, um código, um paper, uma fila, um volume, uma rodada. As 3 conferências do mesmo item usam o mesmo identificador de item. Amostras diferentes geram vereditos de itens diferentes e não votam entre si. O resumo do TOP é contagem de itens: passaram, erro real, quarentena, não conseguiu. Um único item em erro real alto não é apagado por maioria de itens bons.

### 14.2 Identidade do erro

Furo: TOP mais regra mais endereço não basta. Contagem parada, total errado e erro sem endereço ficariam sem identidade estável ou colidiriam.

Regra: identidade do erro é impressão digital determinística de campos declarados por tipo de regra: Auditor, TOP, regra, identificador do item, campo conferido e valor esperado resumido. Linha, hora da rodada, texto livre da prova e ordem na lista ficam fora da identidade. Se o valor observado mudar sem o erro sumir, continua o mesmo erro aberto, com prova atualizada no bruto. Se a gravidade subir, é o mesmo erro com escalada registrada e lembrete imediato agrupado. Se a regra mudar de versão, a identidade leva a versão da regra e a transição é tratada na seção 14.16.

### 14.3 Independência e causa comum

Furo: três caminhos podem depender do mesmo GitHub, da mesma rede, do mesmo relógio ou do mesmo arquivo. Falha comum derruba os três e simula concordância.

Regra: cada conferência declara suas dependências: fonte, serviço, rede, relógio e arquivo. Conferências que compartilham a dependência que falhou contam como uma só para aquele item. Se restar menos de 2 caminhos independentes, o veredito é quarentena ou erro do Auditor, nunca aprovação. O mapa da seção 5 deve ganhar, na construção, a coluna de dependências de cada conferência. Dependência nova descoberta em sombra entra no mapa antes de virar oficial.

### 14.4 Relógio e fuso

Furo: horário sem relógio comum mistura UTC, America/Sao_Paulo, atraso de agendamento e ordem de relatório.

Regra: todo instante é guardado em UTC no formato ano-mês-diaThora:minuto:segundoZ e mostrado a Paulo em America/Sao_Paulo. Nome de arquivo usa America/Sao_Paulo para leitura humana e leva também número de ordem da rodada. Comparação de prazo usa UTC. Diferença de relógio maior que 5 minutos entre fonte e rodada marca a conferência como não conseguiu, com prova dos dois horários.

### 14.5 Concorrência, trava e escrita única

Furo: rodada principal e reserva podem escrever ao mesmo tempo, duplicar relatório e corromper baseline.

Regra: só um escritor por vez na pasta oficial e na baseline. A rodada adquire trava com prazo de 45 minutos e número de cerca crescente. Quem perdeu a trava não escreve, só registra no bruto de sombra ou espera. A reserva só escreve na pasta oficial se o batimento da principal faltar além da graça da seção 14.20 e ela adquirir a trava. Relatório tem identificador determinístico da rodada e do erro; escrever o mesmo relatório duas vezes produz o mesmo arquivo, sem duplicar. Baseline é gravada de forma atômica: escreve arquivo novo completo, confere impressão digital, só então troca pelo antigo. Gravação interrompida mantém a baseline antiga íntegra.

### 14.6 Baseline corrompida ou perdida

Furo: baseline quebrada podia zerar a memória e gerar enxurrada de relatório repetido, ou aprovar tudo.

Regra: baseline tem versão, impressão digital própria e cópia anterior guardada. Se a atual não conferir, o Auditor não aprova nem relata erro de TOP: relata erro alto do Auditor, usa a cópia anterior só para leitura e entra em quarentena de rodada até a central restaurar. Restaurar baseline exige prova de qual cópia é a boa e registro de quem restaurou e quando. Baseline inicial revisada leva assinatura de revisão da central e da andradepsa no registro da etapa.

### 14.7 Ciclo de vida do erro

Furo: aberto, conhecido, calado, quarentena, resolvido e reaberto não tinham transições fechadas.

Regra, estados e transições permitidas:

| De | Para | Condição |
|---|---|---|
| novo | aberto | votação de erro real e fora da baseline |
| novo | quarentena | sem 2 de 3 independentes |
| quarentena | aberto | nova conferência fecha 2 de 3 de erro |
| quarentena | resolvido | nova conferência fecha 2 de 3 de passou |
| aberto | resolvido | 2 de 3 independentes provam que sumiu |
| aberto | calado | motivo, quem aprovou, quando e prazo de validade |
| calado | aberto | prazo venceu ou prova mudou |
| resolvido | aberto reaberto | mesmo erro volta depois de resolvido provado |
| qualquer | erro do Auditor | conferência não conseguiu por falha do próprio Auditor |

Nenhuma transição apaga histórico. Estado atual é derivado do histórico, não sobrescrito sem registro.

### 14.8 Prazos fechados

Furo: prazo definido, lembrete espaçado e quarentena com prazo não tinham número.

Regras: quarentena tem dono andradepsa para confrontar e central para corrigir, prazo de 24 horas para primeira decisão e reconferência automática a cada rodada até decidir. Erro alto aberto gera lembrete agrupado a cada 24 horas. Erro médio aberto, a cada 7 dias. Erro baixo aberto, a cada 30 dias. Lembrete é um resumo agrupado por Auditor, nunca um relatório por erro por rodada. Aviso calado vale no máximo 90 dias e volta para aberto se não for revalidado com motivo novo. Filtro por pasta ou regra vale no máximo 90 dias sem revalidação registrada.

### 14.9 Amostra, teto e custo

Furo: amostra sem desenho vira viés, e ampliar sem teto vira custo e carga no GitHub.

Regras: amostra inicial declarada de até 25 itens por Auditor por rodada, misturando itens recentes e sorteio com semente registrada da rodada. Erro em amostra amplia em degraus de 100, 500 e 2.000 itens, mas com teto de 300 buscas de página e 500 chamadas de API por rodada inteira dos 18. Atingido o teto, o restante continua na rodada seguinte e o relatório diz cobertura parcial com números. Nunca varredura sem teto. Chamada de API respeita limite informado pelo GitHub: se restar menos de 10 por cento da cota, para de chamar e marca não conseguiu, sem insistir. Paginação incompleta é dado incompleto, nunca total.

### 14.10 Tempo de rodada e tentativas

Furo: 18 Auditores vezes 3 conferências sem limite de tempo podiam passar do intervalo de 6 horas e empilhar rodada.

Regras: cada conferência tem limite de 60 segundos. No máximo 6 conferências ao mesmo tempo. Rodada inteira tem limite de 30 minutos. Falha de rede transitória tem no máximo 2 novas tentativas com espera crescente registrada. Estourou limite, vira não conseguiu com prova, não fica pendurado. Rodada nova não começa se a anterior ainda tiver a trava válida.

### 14.11 Espera do 404 fechada por completo

Furo: piso de 10 minutos não dizia de quando contar, nem o que fazer se a montagem falhar de verdade.

Regra: o relógio conta do maior entre horário de publicação do paper e primeira vez que o link foi visto. Segunda conferência só depois de 10 minutos desse marco. Se o estado da montagem do GitHub Pages estiver disponível e mostrar erro de montagem, isso é prova de erro real sem esperar novo ciclo. Se passar de 60 minutos do marco e continuar 404 nas conferências independentes, é erro real. Se o endereço estiver fora do padrão esperado, com acento, caixa trocada ou caminho errado, é erro de caminho imediato, não espera de montagem.

### 14.12 Prova reproduzível e segurança do relatório

Furo: prova só com endereço muda depois e não se reproduz. Título ou endereço malicioso podia quebrar o relatório ou injetar marcação. Log podia vazar segredo ou dado pessoal.

Regras: prova guarda campos capturados, contagens, trechos curtos necessários e impressão digital do conteúdo conferido, com hora UTC. Relatório escapa marcação de título, endereço e trecho antes de gravar. Nome de arquivo usa só letras, números, hífen e sublinhado de lista permitida; qualquer outro caractere é removido ou codificado, sem caminho de pasta vindo de dado externo. Bruto e log guardam só campos de lista permitida: nunca cabeçalho de autorização, ambiente, senha, token, código, IP de pessoa ou dado pessoal. Limpeza de segredo é segunda barreira, não a primeira: o que não está na lista permitida nem é coletado.

### 14.13 Impressão digital sem circularidade

Furo: impressão digital do relatório não pode incluir ela mesma, e âncora diária no README geraria commit demais.

Regras: impressão digital é SHA-256 do conteúdo canônico do relatório sem o campo da própria impressão, junto com a impressão do relatório anterior. Primeiro relatório usa valor inicial declarado chamado gênese, registrado na etapa de construção. Âncora é arquivo separado de âncoras, uma linha por dia com data UTC, última impressão e contagem de relatórios. README e organograma recebem só resumo semanal ou em mudança de etapa, sem commit diário de âncora. Quem tem escrita no repositório pode forjar corrente e âncora juntas; esse risco residual é declarado na seção 16 e mitigado por permissão mínima e revisão da andradepsa.

### 14.14 Painel que também pode mentir

Furo: painel parado ou com cache velho parece saúde.

Regras: painel mostra hora UTC e America/Sao_Paulo da última rodada completa e da última atualização do dado. Dado com mais de 7 horas sem rodada completa mostra aviso visível de dado velho. Cache de dado do painel no máximo 5 minutos. Auditor 15 confere o painel como item: abriu, hora andando, contagem batendo com a pasta de relatórios. Painel errado é erro do TOP 15 relatado, não vitrine silenciosa.

### 14.15 Auditores 10 e 11, relato não é prova

Furo: número relatado pela própria máquina pode estar velho ou errado e a coerência aritmética pode ser fabricada.

Regras: relato de máquina leva hora UTC de medição e idade máxima de 30 minutos para valer na rodada; relato velho é não conseguiu. Coerência exigida: waiting mais sent mais invalid igual ao total declarado, sent não diminui entre rodadas sem explicação registrada, waiting não some sem sent subir ou invalid subir. Quebra de coerência é quarentena com prova dos números, nunca aprovação. Cota Cloudflare só por leitura já existente e permitida, sem chamada vazia, sem chamada de teste e sem token de outra conta. Sem leitura permitida, declara dependência e não inventa número.

### 14.16 Mudança de regra sem enxurrada

Furo: regra nova acha erro antigo em massa e enche a pasta, ou baseline velha esconde o que a regra nova deveria achar.

Regras: regra nova ou mudada entra primeiro em sombra, com versão nova. Erros que só a regra nova acha em item antigo entram agrupados em um relatório por regra e por Auditor, com contagem e amostra, não um relatório por item. Baseline guarda a versão da regra de cada erro. Troca de regra não apaga erro aberto da regra anterior sem prova de que sumiu. Configuração inválida reprova a rodada como erro do Auditor, nunca como aprovação: configuração é validada por esquema fechado antes de conferir qualquer TOP.

### 14.17 Calar aviso sem autoaprovação

Furo: quem criou o alarme falso podia calar o próprio aviso e esconder erro.

Regras: quem propõe calar não aprova sozinho. Aprovação é da central ou da andradepsa, diferente de quem propôs, com motivo, quando e validade de no máximo 90 dias. Aviso calado continua contado no painel como calado, visível, não some. Mudança da prova reabre mesmo dentro da validade.

### 14.18 Sombra com critério de saída numérico

Furo: empatar no certo e ganhar no injetado não tinha duração, contagem nem quem decide discordância contra o Auditor atual, que também erra.

Regras: sombra mínima de 7 dias e 28 rodadas completas, mais todos os cenários injetados da seção 7. Critério: zero alarme falso em item limpo adjudicado, todos os erros injetados altos pegos uma vez, nenhum erro injetado médio ou baixo perdido sem quarentena, relatório repetido zero na repetição. Discordância entre sombra e Auditor atual é adjudicada pela andradepsa confrontando a prova e, persistindo, pela central, com decisão registrada por item. Auditor atual não é verdade de referência: a prova do item é a referência.

### 14.19 Métricas para provar melhoria

Furo: melhoria exponencial era afirmação sem medida.

Regras: medir antes e depois, por Auditor e no conjunto: alarme falso adjudicado por rodada, erro injetado pego por gravidade, tempo entre erro nascer e relatório, relatório repetido, quarentena resolvida dentro do prazo, Auditor mudo detectado e cobertura de itens conferidos. Sem linha de base medida do Auditor atual em sombra, não se afirma número de melhoria; afirma-se só o desenho e o resultado dos cenários injetados.

### 14.20 Agendamento que falha e permissões

Furo: agendamento do GitHub pode atrasar, ser pulado ou desligado, e permissão ou token pode vencer em silêncio.

Regras: rodada esperada a cada 6 horas com graça de 30 minutos. Batimento da principal e da reserva com hora UTC. Reserva roda deslocada 3 horas da principal, em programa simples e diverso, e só relata falta ou cobre com trava. Permissão mínima: leitura dos TOP e escrita só na pasta de relatórios, baseline, âncoras e painel. Validade de credencial, quando existir, é item conferido pelo vigia com aviso 30 dias antes de vencer, sem mostrar valor. Workflow desligado ou sem rodada no prazo é erro alto do Auditor, detectado pelo batimento que faltou.

### 14.21 Três portos seguros nomeados

Furo: três portos seguros era frase sem conteúdo.

Regras, portos obrigatórios antes de virar oficial: primeiro, versão anterior do Auditor guardada e executável em sombra. Segundo, cópia da baseline e da lista de calados de antes da troca, com impressão digital. Terceiro, pasta de sombra separada mantida por 30 dias depois da troca para comparar e voltar. Voltar atrás é trocar a versão oficial pela anterior e restaurar baseline da cópia, registrando dia, hora, quem e motivo. Voltar atrás não apaga relatório gerado pela versão nova: ele fica marcado como daquela versão.

### 14.22 Cópia de segurança dos relatórios

Furo: perder o repositório central perdia relatório, baseline e corrente.

Regras: cópia semanal de relatórios, baseline, âncoras e lista de calados em arquivo compactado com impressão digital, guardada fora da pasta oficial, sem segredo e sem dado pessoal. Restauração é testada em sombra a cada troca de etapa: abrir a cópia, conferir impressão e contar relatórios. Cópia não testada não conta como porto seguro.

### 14.23 Injeção de erro sem contaminar produção

Furo: erro injetado podia entrar na baseline oficial ou gerar relatório oficial falso.

Regras: injeção só em sombra, com identificador sintético marcado, pasta separada e baseline de sombra separada. Item sintético nunca entra na pasta oficial, no painel oficial nem na baseline oficial. Ao fim do cenário, a sombra registra o que injetou, o que o Auditor achou e a limpeza do sintético.

### 14.24 Dependência de programa e licença

Furo: adaptar SCRUB e usar ações do GitHub sem fixar versão traz mudança surpresa e risco de licença.

Regras: versão de qualquer programa adaptado ou ação usada é fixada e registrada com origem. Aviso de licença Apache 2.0 acompanha o que for adaptado do SCRUB, cFS ou F Prime. Atualizar dependência é mudança de regra: sombra e prova nos dois sentidos antes de oficial. Nenhum código de missão é instalado inteiro por este plano.


---

## 15. Rodada 2 de correção de furos em 2026-12-27 às 02:17 America/Sao_Paulo

Verificação da rodada 1 procurando furo novo criado pela própria correção e furo que ela não fechou. Só documento, nenhum código.

### 15.1 Trava com prazo pode expirar com rodada viva

Furo: rodada lenta passa de 45 minutos, trava expira, reserva entra e os dois escrevem.

Regra: limite de rodada é 30 minutos e trava é 45, mas quem escreve confere o número de cerca imediatamente antes de cada escrita oficial. Se o número de cerca mudou, a rodada velha para de escrever na hora, mesmo que ainda esteja rodando. Escrita oficial sem cerca atual é proibida. Rodada que estourou 30 minutos é encerrada como incompleta e relatada como erro do Auditor, não continua escrevendo.

### 15.2 Teto de chamadas pode virar cegueira permanente

Furo: teto de 300 buscas e 500 chamadas, sempre gasto nos mesmos primeiros Auditores, deixaria os últimos sem conferência para sempre.

Regra: orçamento da rodada é repartido por Auditor antes de começar, com reserva para erro alto e quarentena vencendo. Item não conferido por teto entra em fila de cobertura com idade registrada e tem prioridade na rodada seguinte. Painel mostra cobertura por Auditor e idade do item mais velho sem conferir. Cobertura parcial repetida no mesmo Auditor por 4 rodadas seguidas é erro médio do Auditor.

### 15.3 Semente de amostra pode ser escolhida para esconder erro

Furo: sorteio com semente registrada ainda permite escolher semente boa para quem quer esconder.

Regra: semente deriva de dado público posterior ao fechamento da lista de itens, por exemplo impressão digital da lista ordenada de identificadores mais data UTC da rodada. Lista de itens elegíveis é fechada e sua impressão guardada antes do sorteio. Trocar item sorteado exige motivo registrado e o item trocado continua elegível na rodada seguinte.

### 15.4 Lembrete agrupado pode esconder escalada

Furo: agrupar lembrete por Auditor pode enterrar erro que piorou dentro do resumo.

Regra: lembrete agrupado lista primeiro os que escalaram de gravidade ou passaram do prazo de quarentena, um por linha, com idade em dias. Resumo sem lista nominal não vale para erro alto. Contagem total e contagem nova desde o último lembrete aparecem no topo.

### 15.5 Âncora diária ainda é escrita que pode falhar

Furo: se a âncora do dia não for gravada, apagar último relatório volta a não aparecer.

Regra: falta de âncora do dia anterior é erro médio do Auditor detectado pelo vigia na rodada seguinte. Âncora leva contagem de relatórios e última impressão; divergência de contagem sem relatório novo registrado é erro alto. Âncora é gravada pela mesma trava e cerca da rodada, nunca por escritor paralelo.

### 15.6 Reserva diversa pode virar segundo sistema sem dono

Furo: programa reserva simples e diverso, sem manutenção, apodrece e falha junto quando chamado.

Regra: reserva tem dono nomeado, central, versão registrada e teste mensal em sombra: simular falta da principal e provar que a reserva relata e, com trava, cobre sem duplicar. Teste da reserva vencido há mais de 35 dias é erro médio do Auditor. Reserva não ganha função nova sem entrar no mesmo portão de sombra.

### 15.7 Adjudicação pode travar por falta de gente

Furo: andradepsa e central são administração e economizam token; quarentena e discordância de sombra podem esperar sem fim.

Regra: adjudicação é por prova registrada, não por conversa nova a cada item. Item com prova completa e votação fechada não espera adjudicação. Só discordância sem 2 de 3 e discordância de sombra esperam, agrupadas em um pacote por dia no máximo, ordenado por gravidade e idade. Passadas 72 horas sem adjudicação, o item continua em quarentena visível e o painel marca adjudicação vencida; nunca vira aprovação por cansaço.

### 15.8 Relato de máquina com hora pode ser repetido

Furo: máquina pode reenviar relato velho com hora nova, ou repetir os mesmos números com paper parado.

Regra: relato leva número de sequência crescente por máquina e impressão digital do conteúdo. Sequência repetida ou andando para trás é quarentena. Números idênticos por mais de 24 horas com fila maior que zero e chegada nova na fila do GitHub é suspeita de postador parado, relatada como quarentena do Auditor 10, não como saúde.

### 15.9 DOI completo pode ser DOI errado

Furo: conferir link DOI igual ao JSON prova cópia fiel, não prova que o DOI é da referência certa.

Regra: conferência de DOI tem três partes declaradas: forma válida, igualdade com a fonte JSON e, em amostra semanal separada e com teto, existência resolvendo para destino coerente com título ou periódico quando houver leitura pública permitida. Sem leitura externa permitida, o relatório declara que existência não foi conferida; não afirma referência verdadeira. Referência sem DOI não é erro por si só se a regra do TOP 17 aceitar a referência estruturada.

### 15.10 Erro agrupado de regra nova pode esconder item grave

Furo: um relatório agrupado por regra nova pode enterrar um item alto no meio de muitos baixos.

Regra: agrupamento de regra nova separa por gravidade e lista nominalmente todos os itens altos, com amostra declarada dos demais e contagem total. Item alto agrupado continua erro aberto individual na baseline, só o relatório é agrupado.

### 15.11 Cópia semanal pode guardar segredo que entrou por engano

Furo: cópia de segurança espalha o vazamento se bruto contiver segredo.

Regra: antes de copiar, a cópia passa pela mesma lista permitida de campos e pela limpeza de segredo. Se achar segredo, a cópia não é feita, o achado é erro alto do Auditor e a central trata a origem. Cópia guarda impressão digital e lista de arquivos, sem conteúdo fora da lista permitida.

### 15.12 Voltar atrás pode reabrir erro já resolvido

Furo: restaurar baseline antiga pode ressuscitar erro resolvido depois dela e gerar relatório repetido.

Regra: voltar atrás restaura programa e baseline, mas aplica por cima o histórico de transições posterior à cópia: resolvido provado continua resolvido, calado válido continua calado, quarentena continua com idade original. Divergência entre baseline restaurada e histórico vira quarentena de rodada, não relatório em massa.

### 15.13 Painel é item do Auditor 15 e também vitrine dos 18

Furo: se o painel quebra, some a vitrine e o próprio aviso pode ficar só no painel quebrado.

Regra: erro de painel gera relatório na pasta oficial como qualquer erro, independente do painel. Painel é vitrine, nunca única fonte. Fonte oficial continua sendo relatório, baseline e âncoras na pasta TOP Relatorios.

### 15.14 Cobertura dos 18 pode falhar em silêncio parcial

Furo: rodada completa com 17 Auditores e um faltando podia ser contada como completa.

Regra: rodada completa exige os 18 com estado final registrado: passou, erro, quarentena ou não conseguiu. Faltando qualquer um, rodada é incompleta, painel mostra incompleta e vigia relata o faltante pelo nome. Código de saída maior que zero quando houver Auditor falhado ou faltante.

### 15.15 Gravidade subjetiva entre Auditores

Furo: mesmo tipo de erro classificado alto num Auditor e baixo noutro quebra prioridade e lembrete.

Regra: matriz de gravidade por tipo de erro fica na configuração versionada, com exemplos de erro real do projeto: página quebrada, código sem resolver, backup parado e Auditor mudo são altos; dado atrasado sem quebra é médio; aviso de atenção sem erro provado é baixo e não gera relatório sozinho. Mudança de matriz é mudança de regra, com sombra. Discordância de gravidade entre conferências usa a maior até adjudicação, registrada.

### 15.16 Janela de tempo das 3 conferências

Furo: janela declarada sem número permitia comparar estados distantes.

Regra: as 3 conferências do mesmo item acontecem dentro de 15 minutos uma da outra, salvo espera de 404 da seção 14.11, que declara as duas fases. Item que mudou de versão no meio, por exemplo página regenerada, é reconferido como item novo de versão, sem declarar discordância contra a versão velha.


---

## 16. Rodada 3 de correção de furos em 2026-12-27 às 02:17 America/Sao_Paulo

Verificação de consistência do documento inteiro depois das rodadas 1 e 2: contagem, contradição, termo sem número, risco residual e critério de parada. Só documento, nenhum código.

### 16.1 Contagens conferidas

44 tópicos numerados de 1 a 44 sem buraco e sem repetição. Mapa da seção 5 com 18 linhas, Auditor 1 a 18, sem buraco. Caminhos das fontes baixadas conferidos existentes em workspace. Travessão: zero ocorrência no documento. Termo pendente de definição: zero ocorrência. As ocorrências antigas de prazo definido e esperar um pouco estão só nos trechos históricos e foram substituídas pelos números das seções 13.9, 14.8 e 14.11, que vencem em conflito pela regra de leitura da seção 14.

### 16.2 SARIF sem critério

Furo: SARIF opcional se valer não dizia quando vale.

Regra: SARIF só entra depois de oficial estável por 30 dias, se o GitHub mostrar o erro sem gerar relatório duplicado em teste de sombra e sem custo novo. Não atendendo qualquer uma das três, não entra e não faz falta ao desenho.

### 16.3 Erro baixo e relatório

Furo: baixo definido como aviso de atenção e, na rodada 2, como não gerando relatório sozinho, podia conflitar com relatório só em erro real novo.

Regra: baixo só existe como item dentro de relatório agrupado ou no painel e no bruto. Erro real novo baixo isolado não gera arquivo novo; entra no próximo lembrete agrupado de 30 dias ou junto de erro médio ou alto do mesmo Auditor. Médio e alto novos geram relatório na rodada.

### 16.4 Aprovação amarrada à versão do documento

Furo: Paulo aprovar o documento e depois o documento mudar deixaria dúvida sobre o que foi aprovado.

Regra: aprovação registra dia, hora America/Sao_Paulo e impressão digital SHA-256 do arquivo aprovado. Mudança posterior em regra normativa exige nova aprovação registrada antes de construir a parte mudada. Correção de grafia sem mudança de regra é registrada como errata e não exige nova aprovação.

### 16.5 Etapa por Auditor e sombra dos 18

Furo: etapa 2 um Auditor por vez e etapa 3 os 18 em sombra podiam ser lidos como sombra curta por Auditor e depois oficial sem os 7 dias.

Regra: o critério da seção 14.18 vale para o conjunto oficial. Auditor individual em sombra pode avançar de etapa com cenários injetados dele aprovados, mas nenhum vira oficial antes de o conjunto cumprir 7 dias e 28 rodadas completas em sombra, salvo decisão nova registrada de Paulo.

### 16.6 Riscos residuais declarados, não escondidos

Estes riscos não zeram com documento e ficam declarados para Paulo decidir sabendo:

1. Quem tem escrita no repositório pode forjar relatório, corrente e âncora juntos. Mitigação: permissão mínima, revisão da andradepsa e cópia semanal fora da pasta oficial. Não é prova absoluta contra dono da escrita.
2. GitHub fora do ar derruba principal, reserva no mesmo serviço e painel juntos. Mitigação: batimento que falta vira erro quando voltar, produção de papers também depende do GitHub e ritmo devagar continua. Não há caminho fora do GitHub neste plano sem gastar dinheiro.
3. Erro real que nenhuma das 3 conferências sabe procurar continua não visto. Mitigação: cenário injetado cresce com cada erro real novo achado por Paulo, andradepsa ou auditoria manual, que vira cenário obrigatório antes da próxima troca oficial.
4. Relato de máquina de outra IA continua sendo relato, não prova independente, nos Auditores 10 e 11. Mitigação: coerência, sequência, idade máxima e declaração de dependência.
5. Documento coerente não prova programa correto. Prova é sombra, injeção e rodada real das seções 7 e 14.18.

### 16.7 Erro real novo vira cenário obrigatório

Furo: desenho podia ficar parado no que já se conhece.

Regra: todo erro real novo achado fora dos Auditores, por Paulo, andradepsa ou auditoria manual, entra como cenário injetado obrigatório do Auditor daquele TOP antes da próxima troca oficial. Cenário leva descrição, prova do erro real e resultado esperado. Sem cenário, a troca não fecha.

---

## 17. Rodada 4, verificação final em 2026-12-27 às 02:17 America/Sao_Paulo

Verificação depois da rodada 3, procurando furo restante no documento inteiro.

Conferido:

1. Votação fechada para todas as combinações de passou, falhou e não conseguiu, por item, com causa comum declarada.
2. Baseline com nascimento revisado, corrupção, restauração, regra nova, calado com validade e voltar atrás sem ressuscitar resolvido.
3. Escrita única com trava, cerca, identificador determinístico, sombra fora da pasta oficial e reserva com dono e teste.
4. Prazos todos com número: 404, quarentena, lembrete por gravidade, calado, filtro, adjudicação, batimento, graça, idade de relato, janela das conferências e sombra.
5. Custo com teto, repartição por Auditor, fila de cobertura e limite de API respeitado.
6. Segurança com lista permitida de campos, escape de marcação, nome de arquivo fechado e cópia sem segredo.
7. Painel com dado velho visível e erro de painel relatado fora do painel.
8. Métrica e critério numérico de sombra, sem afirmar melhoria sem linha de base.
9. Contagens: 44 tópicos, 18 Auditores, caminhos existentes, zero travessão, zero termo pendente de definição.
10. Riscos que documento não zera declarados na seção 16.6, sem promessa falsa.

Resultado desta rodada: nenhum furo novo encontrado no documento. Erros conhecidos do documento: zero.

Significado exato do zero: zero furo conhecido depois de 4 rodadas de corrigir e verificar, sendo a rodada da seção 13 mais as rodadas 1, 2 e 3 das seções 14, 15 e 16 e esta verificação final. Não significa programa provado, porque nenhum código novo foi começado. Não significa risco zero no mundo, pelos riscos residuais declarados. Se Paulo, andradepsa ou a sombra acharem furo novo, ele entra como rodada nova neste documento antes de construir a parte afetada.

Estado final: documento coerente para aprovação de Paulo, com impressão digital a registrar na aprovação conforme seção 16.4. Código continua sem começar. TOP 1 a TOP 18 sem alteração. Produção sem parar.

## 18. TOP 19 a 22 e Auditor 19 a 22, melhoria recursiva, 2026-12-27 09:09 a 09:11 America/Sao_Paulo

Ordem de Paulo: planejar, melhoria recursiva ate nao ter mais erro no
planejamento, corrigir verificar corrigir ate zerar erro conhecido,
depois codigo mesmo metodo. Documento atualizado, nenhum documento novo
solto como fonte: este continua sendo o documento dos Auditores.

Lista numerada: TOP 19 arquivos do paper, Auditor 19 confere pasta
completa. TOP 20 corretor dedicado, recebe erro real, corrige so a parte
errada na origem, prova ao vivo. TOP 21 paginas dos papers, Auditor 21
confere de fora com 10 nucleos, sem mexer na pagina padrao. TOP 22
estatisticas e HD, Auditor 22 confere stats, Latest 10 com atraso de 10
minutos, fila, diagnostico e HD, menu e rodape intactos. Auditor 20
vigia os Auditores 1 a 22 e roda por ultimo, depois do corretor.

Rodada recursiva 1, furos achados e corrigidos: codigo resolvendo para
fly/articles com 404 em 23.977 registros, causa nos programas que
gravavam pagina central inexistente; mapa lido pelo Pages velho gerava
alarme depois da correcao, leitura passou para o arquivo bruto do repo;
ordem corretor antes do vigia para o vigia conferir todos; nucleo
compartilhar pegava a palavra shared no texto do paper, alarme falso,
nucleo passou a procurar botao de compartilhar e trofeu, nao palavra.

Rodada recursiva 2, verificacao: bom passa e ruim barra em pasta, codigo,
pagina nos 10 nucleos, stats e HD; ja certo nao mexe; disciplina
desconhecida nao mexe; Auditor mudo barra; nenhum furo novo encontrado.

Resultado: erros conhecidos do planejamento e do codigo novo: zero.
Significado exato: zero furo conhecido depois das rodadas acima, nao
risco zero. Erro real restante de outra frente continua relatado, sem
ser escondido: Auditor 3 rodada vermelha e Auditor 12 Pages sem build
fechado, da rodada de 09:02.

Quem fez: andradepsageral2@gmail.com.

## 19. Logica, falhas e lacunas nao pedidas, 2026-12-27 09:12 America/Sao_Paulo

Ordem de Paulo: conferir logica, falhas, erros, bugs e lacunas, inclusive
coisas que ele nao mandou e que precisa, corrigir recursivo ate zerar
conhecido, depois codigo.

Achados e correcao: palavra scoreboard no texto do paper gerava alarme
falso no nucleo compartilhar, nucleo agora so botao e trofeu visual;
verificador de publicacao e importador central ainda esperavam canonical
no fly, corrigidos para a pagina da disciplina; mapa de codigos lido pelo
Pages velho, leitura pelo arquivo bruto; corretor so corrige erro com
correcao segura conhecida, resto continua relatado com prova, nunca
mexido no escuro; Latest 10, amostra de paginas e pastas sao amostra
declarada, nao prova de todas, cobertura gira pelos mais recentes;
copias do resolvedor publico atualizam pelo sincronizador proprio e
podem atrasar, codigo no mapa central ja resolve para a disciplina;
canonical antigo dentro de JSON ja publicado nao troca identificador e
nao e reescrito em massa sem ordem, pagina nova nasce certa.

Verificacao recursiva depois da correcao: teste dois sentidos verde,
rodada dos Auditores verde, Auditor 19, 21 e 22 verdes na amostra,
Auditor 20 vigiando 1 a 22. Erros conhecidos desta frente: zero.
Restante fora desta frente, relatado e nao escondido: rodada vermelha
antiga do verificador TOP 3 apontada pelo Auditor 3.

Quem fez: andradepsageral2@gmail.com.

## 20. TOP 23 pasta dos codigos identificador, 2026-12-27 09:14 America/Sao_Paulo

Ordem de Paulo: auditoria na pasta dos codigos identificador.
Planejamento neste documento primeiro, depois codigo.

TOP 23 pasta dos codigos identificador. Auditor 23 confere os mapas
resolver-map.json e resolve-map.json e a pasta data do resolvedor:
codigo e URL juntos, mesmo codigo mesma URL, sem URL duplicada com
codigos diferentes, sem paper orfao num mapa so, sem destino
fly/articles com 404, resolvendo certo na amostra ao vivo e backup de
codigos batendo com o mapa. Codigo de link registrado fora de paper,
presente so no resolver-map, nao e orfao. Auditor 20 vigia ate 23.
Teste dois sentidos: bom passa, duplicado, orfao, destino errado e
backup divergente barram.

Quem fez: andradepsageral2@gmail.com.

Analise profunda da pasta dos identificadores, 2026-12-27 09:15: erros
possiveis conferidos um por um. Codigo malformado, campo code diferente
da chave, URL sem https, slug da URL diferente do registro, disciplina
diferente do repositorio de destino, destino fly/articles, URL duplicada,
paper orfao num mapa so, backup divergente ou velho, copia do resolvedor
publico atrasada, codigo legado sem destino, titulo ou disciplina vazios.
Correcao recursiva: Auditor 23 barra formato, campo, slug, disciplina e
destino errados com prova; backup velho se regenera pelo programa do
TOP 8, nunca na mao; copia publica atrasada e atraso declarado, nao erro
do mapa central; registro de link fora de paper nao e orfao. Verificacao
depois: bom passa, cada ruim barra, rodada verde. Erros conhecidos desta
pasta: zero depois do backup regenerado.

## 21. Nivel administrador, TOP 24 a 34 e Auditor 24 a 34, planejamento 2026-12-27 09:22 America/Sao_Paulo

Ordem de Paulo: analise completa do Auditor nivel administrador deste
projeto Dragonfly, tudo que falta, planejamento escrito primeiro neste
documento, melhoria recursiva de logica, falhas, bugs e lacunas ate zerar
erro conhecido, depois codigo um por vez, teste nos dois sentidos, subir,
provar rodada verde, README e organograma. Sem parar producao, sem mexer
padrao, home da fly nem PORTO SEGURO.

Regra dura de Paulo: Auditor nao pode gastar a cota do Cloudflare, limite
de 100 mil. Nenhuma chamada a endereco pages.dev ou workers.dev, nenhuma
chamada vazia, de teste ou de consulta codigo por codigo. Auditor le
arquivo pronto no GitHub, pagina github.io e API do GitHub com teto. A
propria regra vira conferencia: o codigo do Auditor nao pode conter
endereco Cloudflare chamavel. Endereco Cloudflare citado em texto de
documentacao nao e chamada; o que se proibe e buscar esse endereco.

Lista numerada na ordem, Auditor N confere TOP N, Auditor 20 vigia todos
os outros e roda por ultimo:

TOP 24 fila de entrada: caixa article-inbox das 14 disciplinas legivel,
nome de arquivo no padrao slug.json, sem duplicado entre disciplinas,
total sem rajada que arrisque bloqueio do GitHub. Fila esperando em ritmo
devagar nao e erro; fila ilegivel, nome quebrado, duplicado e rajada sao.

TOP 25 documentacao: README completo e organograma publicados contem a
lista TOP e Auditor ate o ultimo numero, com data; README da pasta TOP
Relatorios idem. Documento velho dizendo numero menor e erro real, porque
a equipe le o documento para trabalhar.

TOP 26 cache e endereco Cloudflare: configuracao de cache lida dos
arquivos _headers no GitHub, pagina principal curta de 600 segundos, dado
que muda curto de 300, estatico forte; pagina github.io com cache de 600;
e a trava dura, nenhuma chamada Cloudflare no Auditor. Cache forte em dado
novo e erro; cache curto em estatico e so desperdicio, nao erro.

TOP 27 temas repetidos: slug duplicado no mapa inteiro de codigos, titulo
duplicado ou quase igual entre os mais recentes, e contagem de shards
batendo com o total do indice. Amostra declarada para titulo; slug e
contagem sao do conjunto inteiro, sem baixar 11 MB de shards a cada rodada.

TOP 28 equilibrio das disciplinas: as 14 com total maior que zero, menor
e maior nomeadas, razao maior sobre menor com teto declarado, e nenhuma
disciplina com publicacao vermelha aberta escondida atras do total.

TOP 29 chave vencendo: segredo nunca lido, nunca mostrado, valor nenhum
no relatorio. Confere nome e data de atualizacao dos segredos quando a API
permite, documento de token presente, e nenhum valor de chave escrito nos
programas. Sem permissao para listar nome e data: quarentena declarada,
nunca ok silencioso. Chave com validade nao provada continua declarada.

TOP 30 limite do GitHub: cota da API restante pelo endpoint que nao gasta
cota, tamanho do repositorio central abaixo de 1 GB, e builds do Pages
fechando. Cota baixa e erro antes de virar bloqueio; ritmo devagar de
Paulo nao se acelera por causa deste Auditor.

TOP 31 programa velho sem uso: workflow com agendamento e sem rodada no
prazo e erro; workflow manual antigo e programa sem referencia sao
quarentena nomeada para decisao, nunca apagados pelo Auditor, porque
apagar o que pode afetar o que funciona e proibido. Programa citado por
workflow e sumido do repo e erro real.

TOP 32 SEO, sitemap, feed e OAI: sitemap, feed Atom, OAI e robots
abrindo no endereco onde existem, robots apontando o sitemap certo, e
link de sitemap, feed ou OAI dentro de pagina publicada resolvendo sem
404. Achado da analise de 09:22: a stats da fly aponta feed.xml, oai.xml
e sitemap.xml relativos a fly, que dao 404; os arquivos existem na
central dragonfly. Isso e erro real para relatar e corrigir na origem do
link, nao no arquivo.

TOP 33 rodape e perfis perenes: rodape da stats e da HD com ORCID, Lattes
e Matematico 10 no GitHub Pages, sem rede social e sem endereco pago no
rodape. Link de rodape quebrado e erro real.

TOP 34 home unica e pagina padrao unica: home da fly e uma so, com aviso
no codigo para IA nao criar outra; gerador da pagina do paper e um so,
com aviso de pagina padrao unica; modelo antigo arquivado nao volta a
gerar pagina. Duas homes ou dois geradores ativos e erro real.

## 22. Melhoria recursiva do planejamento nivel administrador

Rodada 1, furos achados e corrigidos no planejamento: conferir cache
buscando o endereco Cloudflare gastaria a cota que Paulo mandou proteger,
corrigido para ler _headers no GitHub e so pagina github.io; listar
segredo em rodada do GitHub pode nao ter permissao, corrigido para
quarentena declarada em vez de erro ou ok falso; titulo repetido no
conjunto inteiro exigiria baixar todos os shards a cada rodada, corrigido
para slug no mapa inteiro mais titulo na amostra declarada; programa sem
referencia pode ser ferramenta manual legitima, corrigido para quarentena
nomeada e nunca apagar; equilibrio sem teto viraria opiniao, corrigido
com razao maior sobre menor e teto declarado; documentacao conferindo a
si mesma pode passar velha se o numero esperado nao subir junto, corrigido
amarrando o numero esperado a lista do proprio programa.

Rodada 2, verificacao: cada TOP novo tem 3 conferencias, bom passa e ruim
barra em teste, sem prova vira quarentena, Auditor 20 vigia ate 34 e roda
por ultimo, TOP 20 corretor continua antes do vigia, nenhum endereco
Cloudflare chamavel no codigo, producao sem parar, padrao, home e PORTO
SEGURO intactos. Nenhum furo novo encontrado nesta rodada.

Resultado: erros conhecidos do planejamento: zero. Significado exato:
zero furo conhecido depois das rodadas acima, nao risco zero. Erro real
achado na analise e relatado sem esconder: link feed, OAI e sitemap da
stats da fly dando 404, e rodada vermelha antiga do verificador TOP 3.

Quem fez: andradepsageral2@gmail.com.

## 23. Todos os Auditores no documento e indice do codigo, 2026-12-27 09:28 America/Sao_Paulo

Ordem de Paulo: todos os Auditores neste documento, melhoria recursiva de
estrutura e logica, e no inicio do codigo um indice do Auditor para as IAs
saberem o que cada parte faz, com resumo e detalhamento de cada parte.

Indice no inicio de program/auditoria_top.py, em 10 partes: 1 cabecalho e
constantes, 2 leitura somente, 3 coletores compartilhados, 4 Auditor 1 a
18, 5 Auditor 19 e TOP 20 corretor, 6 Auditor 20 vigia, 7 Auditor 21 a
23, 8 Auditor 24 a 34 nivel administrador, 9 motor com baseline e
relatorio, 10 prova com self-test e main. Quem mexer mantem indice,
documento, README e organograma juntos. Numero novo entra no fim da
lista, nunca trocar numero existente.

Lista completa, Auditor N confere TOP N com 3 conferencias proprias,
Auditor 20 vigia todos e roda por ultimo, TOP 20 e corretor dedicado:

1 escreve e posta. 2 gerador da pagina do paper. 3 verificador de pagina.
4 resolvedor de identificador. 5 indexador central. 6 vigia do
compilador. 7 vigia da fila e reprovados. 8 backup de identificadores.
9 volume de 1 GB. 10 fila de envio na maquina da IA, dependente declarado.
11 Worker de envio, dependente declarado, sem chamada Cloudflare.
12 publicador GitHub. 13 compilador PDF e LaTeX. 14 sincronizador
central. 15 pagina central fly. 16 busca pelo codigo. 17 verificador de
qualidade. 18 corretor automatico de pagina, reenvio desativado.
19 arquivos do paper. 20 auditor dos Auditores. 21 paginas dos papers,
10 nucleos de fora. 22 estatisticas e HD. 23 pasta dos codigos
identificador. 24 fila de entrada. 25 documentacao README e organograma.
26 cache e endereco Cloudflare, sem gastar cota de 100 mil. 27 temas
repetidos. 28 equilibrio das disciplinas. 29 chave vencendo, sem valor.
30 limite do GitHub. 31 programa velho sem uso, sem apagar sozinho.
32 SEO, sitemap, feed e OAI. 33 rodape ORCID e Lattes perene. 34 home
unica e pagina padrao unica.

Melhoria recursiva de estrutura e logica, rodada 1: coletor compartilhado
nao decide, veredito puro decide, para teste nos dois sentidos sem rede;
leitura com cache para a mesma entrada dar o mesmo veredito; corretor
antes do vigia para o vigia conferir o resultado final; numero esperado
da documentacao amarrado a lista do programa, documento velho nao passa;
falta de leitura vira quarentena, nunca erro nem ok silencioso, corrigido
no cache onde leitura transitória virava erro; shards do indice sao lista,
nao numero, corrigido na contagem de temas; rodape conferido so no rodape,
dominio pago no JSON-LD da stats fica achado separado relatado, sem
alarme falso no rodape.

Rodada 2, verificacao: indice bate com as funcoes do codigo parte por
parte, lista 1 a 34 sem buraco e sem repeticao, cada Auditor entrega 3
vereditos, Auditor 20 vigia 1 a 34 menos ele mesmo, self-test bom passa e
ruim barra em cada veredito novo, nenhuma chamada Cloudflare no codigo.
Nenhum furo novo encontrado nesta rodada. Erros conhecidos de estrutura e
logica: zero, no significado exato de zero furo conhecido depois das
rodadas, nao risco zero.

Quem fez: andradepsageral2@gmail.com.

## 24. Indice profundo no inicio do codigo, 2026-12-27 09:30 America/Sao_Paulo

Ordem de Paulo: analise profunda de tudo que precisa no indice no inicio
do codigo do Auditor, e depois TOP a TOP com linha, entrada, saida, quem
chama, erro que pega, teste, dependencia, proibicao Cloudflare e cota, e
volta atras.

Feito no inicio de program/auditoria_top.py: proibicao geral e volta
atras geral, partes 1 a 10, quem chama geral pelo workflow a cada 6 horas,
e cada TOP 1 a 34 mais o corretor TOP 20 com linha exata da funcao,
entrada, saida com os nomes das 3 conferencias, quem chama, erro que
pega, teste, dependencia, proibicao de chamar Cloudflare com cota de 100
mil e volta atras sem apagar relatorio. Linha do indice conferida contra
a linha real da funcao, sem diferenca. Melhoria recursiva: indice gerado
a partir das funcoes reais do codigo, nao de memoria, para nao apodrecer;
se funcao mudar de linha, indice se regenera e confere de novo.

Quem fez: andradepsageral2@gmail.com.

## 25. TOP programas identificados um por um e Auditor 35, 2026-12-27 09:31 America/Sao_Paulo

Ordem de Paulo: TOP programas identificar um por um, todos os programas
com o mesmo padrao de indice no inicio, depois Auditor.

Feito: 36 programas Python em program/, mais worker.js do TOP 11 e
estenotipia/esteno.py, cada um com indice no inicio no mesmo padrao do
Auditor: programa e TOP identificado, resumo, partes e funcoes com linha
exata, entrada, saida, quem chama, erro que pega ou evita, teste,
dependencia, proibicao de chamar Cloudflare com cota de 100 mil e volta
atras. Excecoes declaradas: github_direct.py e PORTO SEGURO intocavel,
nao foi mexido; vendor e codigo de terceiro. Auditor 35 confere TOP 35
programas identificados um por um: todos com indice, excecoes declaradas
e indice completo. Auditor 20 vigia 1 a 35.

Quem fez: andradepsageral2@gmail.com.

## 26. Centralizar documentacao em um local so, 2026-12-27 09:39 America/Sao_Paulo

Ordem de Paulo: centralizar a documentacao para atualizar em apenas um
local. Planejamento escrito primeiro, neste documento existente, melhoria
recursiva, depois codigo, teste, subir e provar ao vivo.

Desenho: README completo em relatorios/README-COMPLETO.md do repo
andradepsa/MATEMATICO10 e a fonte unica. Toda IA atualiza so ele, com dia,
hora e quem fez. Organograma em relatorios/index.html nao guarda texto
duplicado: ele busca o README completo na mesma pasta, mostra, monta
arvore de titulos e busca dentro dele, com sinonimos. Historico antigo do
organograma nao se apaga: fica no historico do GitHub e nos arquivos
historico da pasta relatorios. Sem chamar Cloudflare, cota de 100 mil
intacta. Producao sem parar. Sem apagar historico.

Entra no README completo, secao nova no fim, sem reescrever o resto:
regra da fonte unica, levantamento de programas auxiliares 98 um por um
com repo, arquivo, TOP dono, funcao, entrada, saida, quem chama e estado
ativo, inativo, pausado, desativado, teste ou guardado, numeros da falta
antes da centralizacao, organograma 39, README 25, nos dois 21, e o
indice padrao de programas com linha, entrada, saida, quem chama, erro
que pega, teste, dependencia, proibicao Cloudflare e volta atras, com
excecoes PORTO SEGURO intocavel e vendor de terceiro.

Melhoria recursiva do planejamento, rodada 1: risco de organograma vazio
se busca falhar, corrigido com aviso e link direto para o README completo
na propria pagina; risco de busca so no texto cru sem acento, corrigido
normalizando acento e sinonimo; risco de HTML do README virar injecao,
corrigido escapando texto antes de montar, link so http e https; risco
de cache velho esconder atualizacao, corrigido buscando com versao de
hora e mostrando data da fonte; risco de duplicar de novo, corrigido com
aviso no topo do organograma e regra no README, atualizar so o README.

Rodada 2, verificacao do planejamento: fonte unica nomeada com endereco
exato, organograma sem texto duplicado de projeto, busca e arvore vindas
da fonte, historico preservado, nenhum Cloudflare, producao intacta,
teste bom passa e ruim barra, prova ao vivo depois de subir. Nenhum furo
novo conhecido nesta rodada. Zero furo conhecido nao e risco zero:
GitHub Pages fora do ar derruba fonte e organograma juntos, e IA que
editar o organograma na mao volta a duplicar, Auditor 25 documentacao
pega numero e nome faltando.

Quem fez: andradepsageral2@gmail.com.

## 27. Conferencia completa da documentacao e AUX, 2026-12-27 09:42 America/Sao_Paulo

Ordem de Paulo: conferir toda a documentacao se falta alguma coisa,
auxiliares AUX 1 em diante, atualizar organograma a partir da fonte unica.
Planejamento: conferir TOP 1 a 35, Auditor 1 a 35, 98 auxiliares, 14
disciplinas, dgfly, Central, ORCID, Lattes, PORTO SEGURO, 1 GB, cota
Cloudflare 100 mil sem chamar, cache, livros, TikTok, Chat K10, Udemy,
ENEM, Hibernar, fila de um milhao, stats, HD, fila, diagnostico, sitemap,
OAI, feed, robots, nojekyll, queue_guard, refunil desativado, vendor e
indice padrao. Falta achada entra so no README completo. Auxiliar ganha
numero AUX na ordem da tabela, AUX 1 em diante, numero nunca troca.
Organograma continua viewer, so versao e sinonimo AUX. Melhoria recursiva:
numero AUX repetido ou buraco reprova no teste, nome de auxiliar faltando
reprova, TOP ou Auditor sem nome explicito reprova.

Quem fez: andradepsageral2@gmail.com.

## 28. Pastas velhas de documentacao arquivadas, 2026-12-27 09:44 America/Sao_Paulo

Ordem de Paulo: ver se tem alguma coisa na pasta documentacao das IAs,
documentacao da equipe e Conversas IA, incluir na centralizacao, arquivar
velha com aviso sem apagar. Achado: documentacao-equipe local, conversas-ia
do pacote do projeto, documento Conversa IA no Drive e historico da pasta
relatorios. Tudo entra registrado na fonte unica como arquivado historico,
com aviso nas pastas locais, nada apagado, regra vigente so no README
completo. Conteudo velho nao vira ordem nova.

Quem fez: andradepsageral2@gmail.com.

## 29. Aviso em todas as pastas de relatorio, 2026-12-27 09:47 America/Sao_Paulo

Ordem de Paulo: ver todas as pastas de relatorio e colocar aviso
documentacao centralizada, central de relatorio e organograma, arquivar
velha sem apagar. Pastas: relatorios do MATEMATICO10, historico dela,
TOP Relatorios do dragonfly vigente para erro real novo, copias locais
velhas do organograma. Aviso em cada uma, nada apagado.

Quem fez: andradepsageral2@gmail.com.

## 30. Indice impecavel de todo o projeto, 2026-12-27 09:50 America/Sao_Paulo

Ordem de Paulo: criar indice impecavel de todo o projeto, tudo nele, facil
de expandir, centralizando relatorios, onde encontrar a informacao.
Indice no topo da fonte unica, categorias fixas, item novo entra no fim da
categoria com numero novo, nunca troca numero, secao detalhada no fim do
README com dia, hora e quem fez, organograma mostra e busca o indice.

Quem fez: andradepsageral2@gmail.com.

## 31. Indice com marca unica em cada programa, 2026-12-27 09:53 America/Sao_Paulo

Ordem de Paulo: no topo de cada programa um indice, e na parte do
codigo uma identificacao que leva do indice direto para aquela parte.
Padrao para todo o projeto, TOP, AUX e Auditor. Melhorar a ideia:
marca unica buscavel, linha, entrada, saida, quem chama, erro, teste,
dependencia, proibicao e volta atras, com conferencia automatica do
indice contra o codigo. Planejamento escrito primeiro neste documento
existente, melhoria recursiva, depois codigo um por vez, teste nos
dois sentidos, subir e provar. Sem chamar Cloudflare, cota de 100 mil
intacta. Producao sem parar. PORTO SEGURO intocavel, excecao declarada.

Desenho da marca: cada parte do codigo ganha marca unica no formato
INDICE-MARCA repo/caminho#Pnn-nome-da-parte, por exemplo
INDICE-MARCA dragonfly/program/common.py#P01-norm. A mesma marca
aparece duas vezes e so duas: uma na entrada do indice no topo do
arquivo, com linha exata da parte, entrada, saida, quem chama, erro
que pega, teste, dependencia, proibicao Cloudflare e volta atras; e
outra em comentario colado imediatamente acima da parte no codigo.
Buscar a marca no arquivo leva do indice direto a parte e da parte de
volta ao indice. Parte e funcao, classe, guarda main, funcao JS ou
job de workflow. Arquivo sem parte nomeada ganha parte unica P01 com
marca no comeco do corpo. Numero Pnn nunca troca; parte nova entra
no fim com numero novo, parte apagada deixa buraco declarado.

Conferencia automatica indice contra codigo, programa novo
program/conferir_indice_marcas.py no repo central, AUX novo no fim da
tabela da fonte unica, chamado pelo Auditor 35: marca do indice sem
par no codigo reprova, marca no codigo sem entrada no indice reprova,
marca duplicada reprova, linha do indice diferente da linha real da
parte reprova, parte sem marca reprova, arquivo de programa sem
indice reprova, excecao so PORTO SEGURO e vendor declarados. Bom
passa e ruim barra no teste nos dois sentidos, com marca removida,
linha trocada e marca duplicada injetadas em copia de teste.

Melhoria recursiva do planejamento, rodada 1: risco de marca virar
texto solto que apodrece, corrigido com conferencia automatica toda
rodada do Auditor 35; risco de linha mudar e indice mentir, corrigido
conferindo linha real e regenerando indice a partir das partes reais;
risco de comentario quebrar YAML, JS ou Python, corrigido usando
comentario da linguagem de cada arquivo e compilando tudo depois;
risco de mexer em programa que funciona, corrigido so comentario no
topo e acima da parte, nenhuma linha de codigo alterada, prova por
comparacao removendo comentarios; risco de gastar cota Cloudflare,
corrigido nenhuma chamada, so arquivo no GitHub; risco de marca
igual em repos diferentes, corrigido marca com repo e caminho.

Rodada 2, verificacao do planejamento: marca unica buscavel com par
indice e parte, linha exata conferida, entrada saida quem chama erro
teste dependencia proibicao volta atras em cada entrada, conferencia
automatica reprova divergencia, excecao PORTO SEGURO declarada,
producao intacta, teste bom passa ruim barra, prova ao vivo depois
de subir. Nenhum furo novo conhecido nesta rodada. Zero furo
conhecido nao e risco zero: IA que apagar a conferencia automatica
volta a deixar indice apodrecer, Auditor 35 pega conferencia sumida.

Quem fez: andradepsageral2@gmail.com.
