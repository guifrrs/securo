# Port do upstream

Acompanha o que entra na fork vindo de [securo-finance/securo](https://github.com/securo-finance/securo) desde que a fork parou de fazer merge do upstream (2026-11-27). Cada item é trazido à mão, por cherry-pick ou reescrita.

- **Base:** último sync em `04614400` (2026-11-26, #1892).
- **Upstream lido até:** `6de3d913` (2026-12-07, #2333).
- **Fora da lista:** o que só serve para instância gerenciada (operator, quotas, limite de módulos, assistente por workspace, trava de configurações, link de assinatura e o ADR de quotas).
- **Commits:** 233 (47 features, 169 fixes e perfs, 17 outros).

## Legenda

**Dificuldade:** conflitos ao aplicar o commit sozinho sobre a fork, sem contar `locales/*.json`, `docs/adr/README.md` e `backend/tests/api_contract/baseline.json` (esses conflitam só por ordem e somem quando os commits entram em sequência). Parte dos conflitos também vem de commits anteriores do upstream que ainda não entraram.

- 🟢 Limpo: sem conflito.
- 🟡 Leve: 1 ou 2 arquivos.
- 🟠 Médio: 3 a 8 arquivos.
- 🔴 Pesado: mais de 8 arquivos.
- ⚪ Ignorar: release, helm ou CI desligado na fork.

**Status:** ⬜ pendente · ✅ entrou (com o lote) · ⏭️ pulado (com o motivo).

## Lotes

- **Lote 1** (2026-12-06): fixes e perfs 🟢 e 🟡, por cherry-pick em ordem cronológica. 79 entraram. 23 ficaram ⏭️ porque dependem de features ainda não portadas; voltam quando a feature entrar. Os testes do upstream que dependem dessas features (suspensão, RLS, half-up do #1995) foram tirados dos arquivos portados.
- **Lote 2** (2026-12-06): câmbio e Pluggy. Entraram o #1995 (conversões arredondadas half-up e com limite), o #2159 que dependia dele, o #2123 (payees de transferência Pluggy por CPF/CNPJ), o #2236 que dependia dele e o #2267 (cobranças do cartão Nubank casadas com o Open Finance). O teste half-up de recorrentes tirado no lote 1 voltou. #1952 e #1989 (valores de ativo acima de 1 bilhão) ficaram ⏭️.
- **Lote 3** (2026-12-06): transações, metas, categorias e regras. Entraram os drill-downs do dashboard que somam igual ao card (#2128), o escopo ao apagar parcelas sincronizadas (#2059), as recusas de metas traduzidas (#2223, com o tratamento de erro do `create_goal` vindo do #2182), só debit/credit como tipo de transação (#2238, sem a parte de reembolsos), a validação de cor de categoria (#2284, só o backend; o campo da tela vem com a feature #2274), as dicas estilizadas (#2285, que o switch usa) e o switch das regras (#2288). Os dois fixes de gráfico de metas ficaram ⏭️ esperando a feature #1842.
- **Lote 4** (2026-12-06): ativos. Entraram o fechamento de preço compartilhado entre workspaces no refresh agendado (#1939, sem o laço por workspace do RLS), a venda com data futura que mantém o ativo até o dia (#2181, aplicado no `_apply_growth_rules` do fork), o gráfico de tendência que termina hoje (#2262) e o ativo fora do total a partir do dia da venda (#2266). As partes da aba de performance (#1096) e dos serviços de investido/performance ficaram de fora com ela.
- **Lote 5** (2026-12-07): perf e infra. Entraram o pool de conexões ajustável com 503 quando esgota (#1902, feature trazida porque o #1906 depende dela), o plano de cada consulta com os valores da chamada (#1906), a conexão sem `plan_cache_mode` atrás de pooler (#1962, antes ⏭️), o JIT desligado nas conexões da API (#2176), o `parse_bool` do MCP com null (#2003), o dashboard em menos idas ao servidor (#2130, sem o argumento de reembolsos do #1776) e sem o reveal suspenso (#2131, antes ⏭️), o worker do PDF.js servido como JavaScript (#2145), o texto de erro do banco fora das respostas HTTP (#2182) e o timeout maior do nginx com aviso de 504 no sync manual (#2075). As partes de cota, instância gerenciada e aba de performance ficaram de fora.

## Features

### Ativos

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Aba de performance | Nova aba com a rentabilidade da carteira contra benchmarks (CDI, Ibovespa...); base das outras features de performance | [#1096](https://github.com/securo-finance/securo/pull/1096) | `422041ee` | 🟡 Leve | ⬜ |
| Reordenar carteiras | Arrastar para reordenar as carteiras na página de Ativos | [#1938](https://github.com/securo-finance/securo/pull/1938) | `8e247ca3` | 🟡 Leve | ⬜ |
| "Mostrar arquivados" condicional | Esconde o toggle quando nenhuma carteira visível tem ativo arquivado (conflito é quase todo em teste podado) | [#2000](https://github.com/securo-finance/securo/pull/2000) | `9991914c` | 🟠 Médio | ⬜ |
| Reordenar ativos | Arrastar para reordenar os ativos dentro de uma carteira | [#1941](https://github.com/securo-finance/securo/pull/1941) | `4833c42b` | 🟠 Médio | ⬜ |
| Valor líquido investido no gráfico | Linha do aportado menos resgatado no gráfico da carteira | [#2014](https://github.com/securo-finance/securo/pull/2014) | `ce81278d` | 🟠 Médio | ⬜ |
| Seletor de período | Escolhe 1M, 6M, 1A... no gráfico de valor da carteira | [#2023](https://github.com/securo-finance/securo/pull/2023) | `a105205c` | 🟡 Leve | ⬜ |
| Retorno ponderado por dinheiro | Alterna TWR/MWR, o retorno que considera aportes e resgates | [#1264](https://github.com/securo-finance/securo/pull/1264) | `efe75282` | 🔴 Pesado | ⬜ |
| Métricas de risco | Volatilidade, drawdown e Sharpe na aba de performance | [#2122](https://github.com/securo-finance/securo/pull/2122) | `8fa1e87f` | 🟠 Médio | ⬜ |
| Benchmarks misturados | Benchmark próprio com pesos, ex.: 60% CDI e 40% IBOV | [#2025](https://github.com/securo-finance/securo/pull/2025) | `7bca8552` | 🔴 Pesado | ⬜ |

### Transações, contas e cartão

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Juros/principal em empréstimo sem garantia | Divide a parcela em juros e principal também em empréstimo pessoal | [#1928](https://github.com/securo-finance/securo/pull/1928) | `57c8745b` | 🟡 Leve | ⬜ |
| Conta de origem e coleções | O diálogo da transação mostra a conta de origem e as coleções | [#2031](https://github.com/securo-finance/securo/pull/2031) | `9e4f6953` | 🟠 Médio | ⬜ |
| Reembolsos e estornos vinculados | Liga o reembolso à compra original; relatórios contam só o líquido | [#1776](https://github.com/securo-finance/securo/pull/1776) | `a47438d6` | 🔴 Pesado | ⬜ |

### Dashboard, relatórios, forecast, orçamentos e metas

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Histórico de metas | Gráficos da evolução de cada meta | [#1842](https://github.com/securo-finance/securo/pull/1842) | `48087ae7` | 🟢 Limpo | ⬜ |
| Sugerir regra após categorizar | Depois de uma categorização rápida no dashboard, oferece criar uma regra | [#2133](https://github.com/securo-finance/securo/pull/2133) | `8e2a196a` | 🟡 Leve | ⬜ |
| Conta no painel de transações | Cada linha do widget de transações do dashboard mostra a conta | [#2206](https://github.com/securo-finance/securo/pull/2206) | `f15dfc13` | 🟡 Leve | ⬜ |
| Metas de quitação de dívida | Meta que parte de um saldo negativo e chega a zero | [#2074](https://github.com/securo-finance/securo/pull/2074) | `3b473347` | 🟠 Médio | ⬜ |

### Recorrentes, regras e categorias

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Filtrar payees já usados | O dropdown da condição de payee esconde os que já estão na regra | [#2062](https://github.com/securo-finance/securo/pull/2062) | `1e301d33` | 🟡 Leve | ⬜ |
| Assinaturas e hábitos no cartão | Detecta assinaturas e gastos recorrentes nas cobranças do cartão | [#2141](https://github.com/securo-finance/securo/pull/2141) | `5f073d16` | 🟢 Limpo | ⬜ |
| Cor em hex/RGB | Digitar a cor da categoria ou do grupo em hex ou RGB | [#2274](https://github.com/securo-finance/securo/pull/2274) | `76f3c78f` | 🟡 Leve | ⬜ |
| Agente categoriza o que as regras não pegaram | Um agente categoriza as transações que nenhuma regra classificou | [#2332](https://github.com/securo-finance/securo/pull/2332) | `1553ce2e` | 🔴 Pesado | ⬜ |
| Recorrentes criados na chegada das transações | Cria o recorrente detectado quando as transações chegam, sem esperar a revisão | [#2331](https://github.com/securo-finance/securo/pull/2331) | `c7d57b4d` | 🟠 Médio | ⬜ |

### Câmbio, moedas e idiomas

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Locale zh-CN | Tradução para chinês simplificado | [#2006](https://github.com/securo-finance/securo/pull/2006) | `ec775046` | 🟢 Limpo | ⬜ |
| Moeda TZS | Adiciona o xelim tanzaniano | [#2178](https://github.com/securo-finance/securo/pull/2178) | `a22bad3c` | 🟡 Leve | ⬜ |

### Import, conexões, plugins e MCP

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Plugin envia o cartão da cobrança | Plugin de banco informa em qual cartão a compra caiu | [#2034](https://github.com/securo-finance/securo/pull/2034) | `6df9b908` | 🟢 Limpo | ⬜ |
| MCP com datas de fatura e parcelas | O MCP expõe a data efetiva na fatura e os dados das parcelas | [#2027](https://github.com/securo-finance/securo/pull/2027) | `ff8b486b` | 🟡 Leve | ⬜ |
| Plugins de relatório leem metas | Libera as metas do workspace para plugins de relatório | [#2061](https://github.com/securo-finance/securo/pull/2061) | `4bb3958d` | 🟢 Limpo | ⬜ |
| Info do token de acesso | `GET /api/auth/token-info` devolve o workspace e os escopos do token | [#1998](https://github.com/securo-finance/securo/pull/1998) | `e6436bc4` | 🟢 Limpo | ⬜ |
| Webhook da Pluggy | Recebe eventos da Pluggy (env `PLUGGY_WEBHOOK_SECRET`) em vez de esperar o polling | [#2211](https://github.com/securo-finance/securo/pull/2211) | `75146161` | 🟠 Médio | ⬜ |
| Imagens no README do plugin | Renderiza imagens do README a partir do repo do plugin, no commit fixado | [#2272](https://github.com/securo-finance/securo/pull/2272) | `a743e97d` | 🟢 Limpo | ⬜ |
| Propostas de ativos pelo MCP | O agente propõe criar ou editar ativos manuais, e o usuário confirma no card | [#1929](https://github.com/securo-finance/securo/pull/1929) | `87b3caae` | 🟠 Médio | ⬜ |

### Agentes, chat e onboarding

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Chat flutuante e atividade ao vivo | Janela de chat flutuante que mostra as ferramentas rodando | [#2139](https://github.com/securo-finance/securo/pull/2139) | `55d5bd1f` | 🟠 Médio | ⬜ |
| Redimensionar o chat | Redimensiona a janela flutuante por qualquer borda | [#2198](https://github.com/securo-finance/securo/pull/2198) | `83665d46` | 🟠 Médio | ⬜ |
| Anexar fotos e PDFs | Manda imagens e PDFs para o agente | [#2196](https://github.com/securo-finance/securo/pull/2196) | `c90da483` | 🟠 Médio | ⬜ |
| Entrada por voz | Dita mensagens no chat | [#2194](https://github.com/securo-finance/securo/pull/2194) | `5390c7dd` | 🟠 Médio | ⬜ |
| Resposta em segundo plano | A resposta continua rodando e pode ser acompanhada de qualquer navegador | [#2201](https://github.com/securo-finance/securo/pull/2201) | `86fd4e53` | 🔴 Pesado | ⬜ |
| Servidores MCP nos agentes | Conecta servidores MCP externos aos agentes, à mão ou por plugin | [#2202](https://github.com/securo-finance/securo/pull/2202) | `feac7313` | 🟠 Médio | ⬜ |
| Rotinas agendadas | Agentes executam tarefas sozinhos, em agenda | [#2209](https://github.com/securo-finance/securo/pull/2209) | `a0ac8e6f` | 🔴 Pesado | ⬜ |
| Memória dos agentes | Agentes guardam o que aprendem, compartilhado ou individual | [#2213](https://github.com/securo-finance/securo/pull/2213) | `b19bfdd6` | 🔴 Pesado | ⬜ |
| Onboarding por conversa | O primeiro login começa com uma conversa guiada pelo assistente (mistura operator) | [#2212](https://github.com/securo-finance/securo/pull/2212) | `8318d6e0` | 🔴 Pesado | ⬜ |
| Assistente abre páginas | O agente navega até as páginas do Securo pelo usuário | [#2217](https://github.com/securo-finance/securo/pull/2217) | `69318dca` | 🟠 Médio | ⬜ |
| Chat em balões | Novo visual do chat, com horário entre os blocos de conversa | [#2219](https://github.com/securo-finance/securo/pull/2219) | `e5418cf1` | 🟠 Médio | ⬜ |

### Workspaces, auth, admin e grupos

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| RLS no Postgres | O Postgres garante o limite entre workspaces (row-level security); conflito leve, mas muda o banco inteiro | [#1881](https://github.com/securo-finance/securo/pull/1881) | `d84ad3d3` | 🟡 Leve | ⬜ |
| Suspender workspace | O admin suspende um workspace | [#1991](https://github.com/securo-finance/securo/pull/1991) | `13609d24` | 🔴 Pesado | ⬜ |
| Primeiro acesso editável | O e-mail do primeiro acesso pode ser editado; login depois da primeira senha | [#2052](https://github.com/securo-finance/securo/pull/2052) | `faddec22` | 🔴 Pesado | ⬜ |

### Infra e testes

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Pool de conexões ajustável | Tamanho do pool por env; responde 503 quando esgota | [#1902](https://github.com/securo-finance/securo/pull/1902) | `03ffb5b3` | 🟢 Limpo | ✅ lote 5 |
| Idioma da conta e tema claro | O app abre no idioma do usuário e no tema claro (mistura código de operator) | [#2088](https://github.com/securo-finance/securo/pull/2088) | `1cd90971` | 🟠 Médio | ⬜ |
| Annotations no HTTPRoute | Helm chart | [#2064](https://github.com/securo-finance/securo/pull/2064) | `e3ab217f` | ⚪ Ignorar | ⬜ |

## Fixes e perfs

### Ativos

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| cache market quotes per symbol and throttle calls per instance | assets | [#1934](https://github.com/securo-finance/securo/pull/1934) | `7a699ef5` | 🟢 Limpo | ✅ lote 1 |
| refuse a valuation method the product does not use | assets | [#1942](https://github.com/securo-finance/securo/pull/1942) | `f46ee68b` | 🟢 Limpo | ✅ lote 1 |
| lock wallets in id order when reordering them | assets | [#1944](https://github.com/securo-finance/securo/pull/1944) | `be4e9aca` | 🟡 Leve | ⏭️ depende de #1938 (reordenar carteiras) |
| share batch closes across workspaces in the scheduled price refresh | assets | [#1939](https://github.com/securo-finance/securo/pull/1939) | `ed5d017e` | 🟠 Médio | ✅ lote 4 |
| refuse an asset value the column cannot hold | assets | [#1952](https://github.com/securo-finance/securo/pull/1952) | `f59a2e54` | 🟠 Médio | ⏭️ depende de #1096 (valor bruto e preço por snapshot no sync) |
| value the Assets screen at today and leave out future-dated valuations | assets | [#1957](https://github.com/securo-finance/securo/pull/1957) | `91811c49` | 🟢 Limpo | ✅ lote 1 |
| perf: read each currency's FX series once for the portfolio trend | assets | [#1961](https://github.com/securo-finance/securo/pull/1961) | `b535a821` | 🟢 Limpo | ✅ lote 1 |
| fall back to showing archive toggle when archived-count request fails | assets | [#2004](https://github.com/securo-finance/securo/pull/2004) | `7ee7289a` | 🟡 Leve | ⏭️ depende de #2000 ("mostrar arquivados" condicional) |
| performance tab follow-ups from #1096 | assets | [#2057](https://github.com/securo-finance/securo/pull/2057) | `445d10af` | 🟠 Médio | ⬜ |
| give the performance chart distinct Y labels on small returns | assets | [#2082](https://github.com/securo-finance/securo/pull/2082) | `7d605ebd` | 🟠 Médio | ⬜ |
| hold valuations of a billion and refuse larger ones with a 422 | assets | [#1989](https://github.com/securo-finance/securo/pull/1989) | `12812c58` | 🟠 Médio | ⏭️ migration 144 em cima das do operator; depende de #1952 |
| preserve eight-decimal share quantities | assets | [#2028](https://github.com/securo-finance/securo/pull/2028) | `4ce46f83` | 🟠 Médio | ⬜ |
| only say valuations limit the risk window when they do, and drop the sign on volatility | assets | [#2160](https://github.com/securo-finance/securo/pull/2160) | `0f7a2c6e` | 🟠 Médio | ⬜ |
| write quantities as plain decimals in the account language | assets | [#2161](https://github.com/securo-finance/securo/pull/2161) | `781e1cb8` | 🟡 Leve | ✅ lote 1 |
| annualize the risk return only over a year of elapsed time | assets | [#2149](https://github.com/securo-finance/securo/pull/2149) | `2bf0db06` | 🟠 Médio | ⬜ |
| import trades missed for closed and offsetting positions | assets | [#2105](https://github.com/securo-finance/securo/pull/2105) | `43baa0f1` | 🟡 Leve | ⏭️ depende de #1096 (aba de performance) |
| align portfolio and benchmark risk observations | assets | [#2215](https://github.com/securo-finance/securo/pull/2215) | `a4e0240b` | 🟠 Médio | ⬜ |
| name the ceiling of a too-large value and show billions on the value charts | assets | [#2086](https://github.com/securo-finance/securo/pull/2086) | `6b81f321` | 🟡 Leve | ✅ lote 1 |
| buy by ticker into the hand-kept holding when a synced twin exists | assets | [#2252](https://github.com/securo-finance/securo/pull/2252) | `53405e37` | 🟢 Limpo | ✅ lote 1 |
| keep a buy by ticker out of archived holdings | assets | [#2255](https://github.com/securo-finance/securo/pull/2255) | `ad4a3401` | 🟡 Leve | ✅ lote 1 |
| import orders onto the holding a buy by ticker would use | assets | [#2256](https://github.com/securo-finance/securo/pull/2256) | `a4432fad` | 🟡 Leve | ✅ lote 1 |
| leave archived holdings out of the import's recheck and wallet warning | assets | [#2257](https://github.com/securo-finance/securo/pull/2257) | `b4f87618` | 🟢 Limpo | ✅ lote 1 |
| lock a buy's matching holdings in id order | assets | [#2259](https://github.com/securo-finance/securo/pull/2259) | `d0e8a32d` | 🟡 Leve | ✅ lote 1 |
| keep a scheduled sale out of the portfolio trend until its date | assets | [#2260](https://github.com/securo-finance/securo/pull/2260) | `807b27be` | 🟢 Limpo | ✅ lote 1 |
| keep a holding with a future sale date held until that day | assets | [#2181](https://github.com/securo-finance/securo/pull/2181) | `53886d4b` | 🔴 Pesado | ✅ lote 4 |
| end the portfolio trend chart today | assets | [#2262](https://github.com/securo-finance/securo/pull/2262) | `c77d66e5` | 🟠 Médio | ✅ lote 4 |
| leave an asset out of the portfolio total from its sale day | assets | [#2266](https://github.com/securo-finance/securo/pull/2266) | `81c2d723` | 🟠 Médio | ✅ lote 4 |
| show a holding's trades in its value history | assets | [#2290](https://github.com/securo-finance/securo/pull/2290) | `1bd4d5e9` | 🟢 Limpo | ⬜ |
| refuse a currency the instance does not support | assets | [#2313](https://github.com/securo-finance/securo/pull/2313) | `099292e4` | 🟠 Médio | ⬜ |
| keep an opened holding's detail inside the card on a phone | assets | [#2314](https://github.com/securo-finance/securo/pull/2314) | `1eecb899` | 🟡 Leve | ⬜ |
| keep growth rules accruing past a future valuation | assets | [#2319](https://github.com/securo-finance/securo/pull/2319) | `91181c70` | 🟡 Leve | ⬜ |
| leave future valuations out of the wallet rollup | assets | [#2299](https://github.com/securo-finance/securo/pull/2299) | `49fd6351` | 🟢 Limpo | ⬜ |

### Transações, contas e cartão

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| perf: sum per account before joining accounts under row security | balances | [#2058](https://github.com/securo-finance/securo/pull/2058) | `3f52c12b` | 🟢 Limpo | ⏭️ depende de #1881 (RLS) |
| perf: read the list scope as a UNION ALL instead of an OR | transactions | [#2079](https://github.com/securo-finance/securo/pull/2079) | `0d23deee` | 🟡 Leve | ✅ lote 1 |
| refresh the reimbursements section after a link is saved | transactions | [#2156](https://github.com/securo-finance/securo/pull/2156) | `4df0b998` | 🟡 Leve | ⏭️ depende de #1776 (reembolsos vinculados) |
| prompt for delete scope on synced installments | transactions | [#2059](https://github.com/securo-finance/securo/pull/2059) | `2e5b3dee` | 🟠 Médio | ✅ lote 3 |
| never pair a reimbursement-linked row as a transfer | transactions | [#2208](https://github.com/securo-finance/securo/pull/2208) | `182d4659` | 🟠 Médio | ⬜ |
| spread a refund over category lines in whole cents | reimbursements | [#2184](https://github.com/securo-finance/securo/pull/2184) | `1f267c99` | 🟡 Leve | ⏭️ depende de #1776 (reembolsos vinculados) |
| measure card limit usage by everything still owed | accounts | [#2231](https://github.com/securo-finance/securo/pull/2231) | `78f498ec` | 🟡 Leve | ✅ lote 1 |
| show the closed cycle whose bill is not published yet | credit-card | [#2138](https://github.com/securo-finance/securo/pull/2138) | `ba366f1a` | 🟡 Leve | ✅ lote 1 |
| round a converted refund once again after per-part cents | reimbursements | [#2232](https://github.com/securo-finance/securo/pull/2232) | `ced1a26d` | 🟠 Médio | ⬜ |
| accept only debit or credit as a transaction type | transactions | [#2238](https://github.com/securo-finance/securo/pull/2238) | `af6bf20e` | 🟠 Médio | ✅ lote 3 |
| refuse an explicit null on NOT NULL fields with 422 | transactions | [#2253](https://github.com/securo-finance/securo/pull/2253) | `cae534c0` | 🟡 Leve | ✅ lote 1 |
| read the shared split rows by key in the summary correction | transactions | [#2174](https://github.com/securo-finance/securo/pull/2174) | `673c71b4` | 🟡 Leve | ⏭️ depende de #1881 (RLS) |
| round a half-counted anchor's share once | reimbursements | [#2224](https://github.com/securo-finance/securo/pull/2224) | `831fac1d` | 🟡 Leve | ⏭️ depende de #1776 (reembolsos vinculados) |
| keep purchases made after the close off the closed bill | credit-cards | [#2242](https://github.com/securo-finance/securo/pull/2242) | `27fb292e` | 🟡 Leve | ✅ lote 1 |
| refresh the unread count with the review queue | transactions | [#2297](https://github.com/securo-finance/securo/pull/2297) | `23642f23` | 🟢 Limpo | ⬜ |

### Dashboard, relatórios, forecast, orçamentos e metas

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| perf: read the income-expenses forecast once per window | reports | [#1905](https://github.com/securo-finance/securo/pull/1905) | `3426e4ed` | 🟢 Limpo | ✅ lote 1 |
| align Balance Evolution and date badges to accrual mode | dashboard | [#1930](https://github.com/securo-finance/securo/pull/1930) | `68ee9834` | 🟡 Leve | ✅ lote 1 |
| draw asset history from the last valuation and stop repeating axis months | goals | [#1949](https://github.com/securo-finance/securo/pull/1949) | `d818363d` | 🟠 Médio | ⏭️ depende de #1842 (histórico de metas) |
| keep the target label above the floor line and off the axis | goals | [#1950](https://github.com/securo-finance/securo/pull/1950) | `72dd367e` | 🟠 Médio | ⏭️ depende de #1842 (histórico de metas) |
| match tracked goal amounts to the Accounts screen and today's valuations | goals | [#1947](https://github.com/securo-finance/securo/pull/1947) | `c285b481` | 🟢 Limpo | ✅ lote 1 |
| deduplicate twice-monthly payroll | forecast | [#2011](https://github.com/securo-finance/securo/pull/2011) | `228fb143` | 🟢 Limpo | ✅ lote 1 |
| count twice-monthly payroll once when a weekend payday moves | forecast | [#2024](https://github.com/securo-finance/securo/pull/2024) | `180f49a9` | 🟡 Leve | ✅ lote 1 |
| always net reimbursements in the balance chart and hide the switch | dashboard | [#2126](https://github.com/securo-finance/securo/pull/2126) | `4a7b2d2e` | 🟡 Leve | ⏭️ depende de #1776 (reembolsos vinculados) |
| avoid the arrow ligature in capped negative statement changes | reports | [#2124](https://github.com/securo-finance/securo/pull/2124) | `4a8c6e19` | 🟢 Limpo | ✅ lote 1 |
| perf: load the signed-in dashboard in fewer round trips | dashboard | [#2130](https://github.com/securo-finance/securo/pull/2130) | `eea3a329` | 🟠 Médio | ✅ lote 5 |
| make the income, expense and category drill-downs add up to their card | dashboard | [#2128](https://github.com/securo-finance/securo/pull/2128) | `0e020d1a` | 🟠 Médio | ✅ lote 3 |
| perf: render the preloaded dashboard without a suspended reveal | dashboard | [#2131](https://github.com/securo-finance/securo/pull/2131) | `c2a23bd5` | 🟡 Leve | ✅ lote 5 |
| group a merchant's charges across spacing and punctuation | forecast | [#2135](https://github.com/securo-finance/securo/pull/2135) | `f405f846` | 🟢 Limpo | ✅ lote 1 |
| recognise a twice-monthly payroll whose halves differ | forecast | [#2168](https://github.com/securo-finance/securo/pull/2168) | `ecf329a9` | 🟡 Leve | ✅ lote 1 |
| list only the counted part of a split row in the Expenses drill-down | dashboard | [#2146](https://github.com/securo-finance/securo/pull/2146) | `8653543f` | 🟡 Leve | ✅ lote 1 |
| keep a merchant glued to an asterisk as its own word | forecast | [#2151](https://github.com/securo-finance/securo/pull/2151) | `d74a76f4` | 🟢 Limpo | ✅ lote 1 |
| keep merchants told apart by an emoji in separate groups | forecast | [#2153](https://github.com/securo-finance/securo/pull/2153) | `920dbcad` | 🟡 Leve | ✅ lote 1 |
| sum the summary's balances once and allow more API processes | dashboard | [#2169](https://github.com/securo-finance/securo/pull/2169) | `5c3c98ed` | 🟡 Leve | ✅ lote 1 |
| keep the suggest-budgets dialog content inside its edge | budgets | [#2177](https://github.com/securo-finance/securo/pull/2177) | `944ed08a` | 🟡 Leve | ✅ lote 1 |
| show the API's message when a goal cannot be saved | goals | [#2186](https://github.com/securo-finance/securo/pull/2186) | `5e886ef7` | 🟢 Limpo | ✅ lote 1 |
| answer a failed goal edit with the fixed message and translate the goal refusals | goals | [#2223](https://github.com/securo-finance/securo/pull/2223) | `84362a6a` | 🟠 Médio | ✅ lote 3 |
| round each converted category line to cents that add up to the row | reports | [#2183](https://github.com/securo-finance/securo/pull/2183) | `81584b1a` | 🟢 Limpo | ✅ lote 1 |
| round each converted split part to cents in a shared workspace | reports | [#2180](https://github.com/securo-finance/securo/pull/2180) | `9049d514` | 🟡 Leve | ✅ lote 1 |
| show the uncategorized bucket in the reader's language | dashboard | [#2228](https://github.com/securo-finance/securo/pull/2228) | `9b0d8365` | 🟡 Leve | ✅ lote 1 |
| refuse an unsupported currency with 422 | goals | [#2239](https://github.com/securo-finance/securo/pull/2239) | `4e4f0ca1` | 🟡 Leve | ✅ lote 1 |
| keep a legacy currency when editing a goal | goals | [#2248](https://github.com/securo-finance/securo/pull/2248) | `13ef8764` | 🟡 Leve | ✅ lote 1 |
| keep the name and full amount in a narrow suggestion row | budgets | [#2283](https://github.com/securo-finance/securo/pull/2283) | `50d693e1` | 🟡 Leve | ✅ lote 1 |
| name the short presets and controls in styled hints | reports | [#2285](https://github.com/securo-finance/securo/pull/2285) | `2fc774c9` | 🟠 Médio | ✅ lote 3 |
| wrap the money map header and legend on narrow screens | reports | [#2294](https://github.com/securo-finance/securo/pull/2294) | `1c735590` | 🟡 Leve | ✅ lote 1 |
| keep a long headline value and its change inside the card on a phone | reports | [#2302](https://github.com/securo-finance/securo/pull/2302) | `106247a3` | 🟢 Limpo | ⬜ |
| read a closed_at without a timezone as UTC | dashboard | [#2308](https://github.com/securo-finance/securo/pull/2308) | `fbde02bd` | 🟢 Limpo | ⬜ |
| leave a card's later purchases out of its past debt | reports | [#2311](https://github.com/securo-finance/securo/pull/2311) | `c6464592` | 🟡 Leve | ⬜ |
| keep an old purchase's installments in its card's past debt | reports | [#2334](https://github.com/securo-finance/securo/pull/2334) | `fe95949a` | 🟠 Médio | ⬜ |

### Recorrentes, regras e categorias

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| visit each workspace once, only for people with schedules | recurring | [#2101](https://github.com/securo-finance/securo/pull/2101) | `183ea283` | 🟡 Leve | ⏭️ depende de #1881 (RLS) |
| keep a payee in the picker when another rule only excludes it | rules | [#2081](https://github.com/securo-finance/securo/pull/2081) | `c8b61e0c` | 🟡 Leve | ⏭️ depende de #2062 (filtrar payees já usados) |
| keep card subscription names readable on phones | recurring | [#2234](https://github.com/securo-finance/securo/pull/2234) | `bd174d04` | 🟡 Leve | ⏭️ depende de #2141 (assinaturas no cartão) |
| one card subscription per varying bill, none per store | recurring | [#2235](https://github.com/securo-finance/securo/pull/2235) | `385b9a85` | 🟡 Leve | ⏭️ depende de #2141 (assinaturas no cartão) |
| refuse a null or unsupported currency with 422 | recurring | [#2241](https://github.com/securo-finance/securo/pull/2241) | `f23140f7` | 🟡 Leve | ✅ lote 1 |
| say when a card subscription's amount is an average | recurring | [#2246](https://github.com/securo-finance/securo/pull/2246) | `9929e9eb` | 🟠 Médio | ⬜ |
| start a new category with its group's color | categories | [#2273](https://github.com/securo-finance/securo/pull/2273) | `3b38657e` | 🟡 Leve | ✅ lote 1 |
| accept only #rgb or #rrggbb as a category or group color | categories | [#2284](https://github.com/securo-finance/securo/pull/2284) | `1ba22105` | 🟠 Médio | ✅ lote 3 |
| turn rules on and off with a switch | rules | [#2288](https://github.com/securo-finance/securo/pull/2288) | `4bb71e0a` | 🟠 Médio | ✅ lote 3 |
| refuse an explicit null on required fields of an update | categories | [#2300](https://github.com/securo-finance/securo/pull/2300) | `85a0b2eb` | 🟢 Limpo | ⬜ |
| stamp and resolve canonical source_key on system defaults | categories | [#2069](https://github.com/securo-finance/securo/pull/2069) | `77ae8c05` | 🟢 Limpo | ⬜ |
| count only detected items in the month summary when filtered | recurring | [#2343](https://github.com/securo-finance/securo/pull/2343) | `9326acff` | 🟡 Leve | ⬜ |

### Câmbio, moedas e idiomas

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| stop retrying failed rate dates and sample old imports monthly | fx | [#1935](https://github.com/securo-finance/securo/pull/1935) | `87551349` | 🟢 Limpo | ✅ lote 1 |
| make the manual rate refresh an admin action | fx | [#1943](https://github.com/securo-finance/securo/pull/1943) | `d119929c` | 🟡 Leve | ✅ lote 1 |
| keep typed primary conversion on transfer and post-today date-only moves | fx | [#1997](https://github.com/securo-finance/securo/pull/1997) | `4ae60980` | 🟢 Limpo | ✅ lote 1 |
| find owners in another currency through users, not a literal id list | currency | [#2078](https://github.com/securo-finance/securo/pull/2078) | `37efac3d` | 🟡 Leve | ✅ lote 1 |
| reject non-finite conversions, bound synced stamps, and handle overflow in MCP preview | fx | [#1995](https://github.com/securo-finance/securo/pull/1995) | `89324084` | 🟠 Médio | ✅ lote 2 |
| restamp each workspace with one query, not one per user | fx | [#2107](https://github.com/securo-finance/securo/pull/2107) | `f9f8f572` | 🟡 Leve | ⏭️ depende de #1881 (RLS) |
| round backfilled conversions half up like every other stamp | fx | [#2159](https://github.com/securo-finance/securo/pull/2159) | `57f57dab` | 🟡 Leve | ✅ lote 2 |
| clear typed primary amount when a recurring placeholder is replaced by a real charge | fx | [#1996](https://github.com/securo-finance/securo/pull/1996) | `c356f4df` | 🟡 Leve | ✅ lote 1 |

### Import, conexões, plugins e MCP

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| perf: read what every row asks about once per file | import | [#1920](https://github.com/securo-finance/securo/pull/1920) | `04243b22` | 🟢 Limpo | ✅ lote 1 |
| import an OTHR entry without a reference as pending | enable-banking | [#1926](https://github.com/securo-finance/securo/pull/1926) | `dcb704e3` | 🟢 Limpo | ✅ lote 1 |
| drop ING's SEPA key prefix from synced descriptions | enable-banking | [#1910](https://github.com/securo-finance/securo/pull/1910) | `9e6950ef` | 🟢 Limpo | ✅ lote 1 |
| settle a pending row stored with ING's SEPA prefix | sync | [#1954](https://github.com/securo-finance/securo/pull/1954) | `cc679c94` | 🟡 Leve | ✅ lote 1 |
| exclude opening_balance rows by default in aggregate and expose include_opening_balance | mcp | [#1999](https://github.com/securo-finance/securo/pull/1999) | `f47b9f69` | 🟢 Limpo | ✅ lote 1 |
| fall back to default when parse_bool receives explicit null | mcp | [#2003](https://github.com/securo-finance/securo/pull/2003) | `4a6b9921` | 🟠 Médio | ✅ lote 5 |
| probe runner reachability and return 503 when unavailable | plugins | [#1994](https://github.com/securo-finance/securo/pull/1994) | `71b8fba0` | 🟡 Leve | ✅ lote 1 |
| date an Enable Banking entry by its value date before booking | sync | [#1868](https://github.com/securo-finance/securo/pull/1868) | `3d1f4f13` | 🟡 Leve | ✅ lote 1 |
| read a card kept as another type as that type | enable-banking | [#2033](https://github.com/securo-finance/securo/pull/2033) | `633049f4` | 🟡 Leve | ✅ lote 1 |
| speak to customers in the connect dialog on a hosted instance | connections | [#2090](https://github.com/securo-finance/securo/pull/2090) | `689d56cc` | 🟡 Leve | ⏭️ só instância gerenciada |
| let the connection dialog scroll when its form is taller than the screen | plugins | [#2200](https://github.com/securo-finance/securo/pull/2200) | `c9147c9b` | 🟡 Leve | ✅ lote 1 |
| derive open-cycle debt when credit card reports unpublished zero balance | pluggy | [#2070](https://github.com/securo-finance/securo/pull/2070) | `94b6c2da` | 🟡 Leve | ✅ lote 1 |
| resolve Pluggy transfer payees by tax id | pluggy | [#2123](https://github.com/securo-finance/securo/pull/2123) | `4e9a45b3` | 🟠 Médio | ✅ lote 2 |
| leave a new connection's routines to the schedule when its integration syncs | plugins | [#2189](https://github.com/securo-finance/securo/pull/2189) | `64fcdae7` | 🟢 Limpo | ✅ lote 1 |
| treat transfers between different people as income or expense | pluggy | [#2236](https://github.com/securo-finance/securo/pull/2236) | `e97296f4` | 🟡 Leve | ✅ lote 2 |
| extend nginx timeout and handle 504 on manual sync | connections | [#2075](https://github.com/securo-finance/securo/pull/2075) | `c04b5943` | 🟠 Médio | ✅ lote 5 |
| read Nubank Pix names from OFX memos and match rows to their synced copy | import | [#2237](https://github.com/securo-finance/securo/pull/2237) | `f3a863ce` | 🟡 Leve | ✅ lote 1 |
| match Nubank card charges to their Open Finance rows | import | [#2267](https://github.com/securo-finance/securo/pull/2267) | `156fd5a7` | 🟠 Médio | ✅ lote 2 |
| smooth the first bank connection on a hosted instance | connections | [#2282](https://github.com/securo-finance/securo/pull/2282) | `e17413e7` | 🟠 Médio | ⬜ |
| move fingerprint ids to the new uid when an account is rebound | enable-banking | [#2199](https://github.com/securo-finance/securo/pull/2199) | `daef9907` | 🟡 Leve | ⬜ |
| rewrite OFX headers that spell UTF-8 another way | import | [#2340](https://github.com/securo-finance/securo/pull/2340) | `352b4875` | 🟢 Limpo | ⬜ |
| take no row among exact candidates naming different purchases | import | [#2270](https://github.com/securo-finance/securo/pull/2270) | `faff4679` | 🟢 Limpo | ⬜ |
| let the sign decide the direction of card entries | pluggy | [#2333](https://github.com/securo-finance/securo/pull/2333) | `6de3d913` | 🟢 Limpo | ⬜ |

### Agentes, chat e onboarding

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| refresh knowledge doc after failed Celery dispatch | agents | [#1927](https://github.com/securo-finance/securo/pull/1927) | `4f4384d4` | 🟡 Leve | ✅ lote 1 |
| scope knowledge doc mutations by workspace and agent | agents | [#2063](https://github.com/securo-finance/securo/pull/2063) | `86f9ee33` | 🟡 Leve | ✅ lote 1 |
| run DeepSeek tool calls written into the answer text | agents | [#2112](https://github.com/securo-finance/securo/pull/2112) | `c1e0faef` | 🟢 Limpo | ✅ lote 1 |
| refuse in the person's language on a managed instance | agents | [#2118](https://github.com/securo-finance/securo/pull/2118) | `61418e8c` | 🟠 Médio | ⬜ |
| show each round of a reply as its own message | agents | [#2195](https://github.com/securo-finance/securo/pull/2195) | `e2fd7453` | 🟡 Leve | ⏭️ depende de #2139 (chat flutuante) |
| keep the conversation mounted when the workspace list reloads | onboarding | [#2218](https://github.com/securo-finance/securo/pull/2218) | `c83c91e4` | 🟠 Médio | ⬜ |
| avoid writing tool defaults on read-only or suspended GET | agents | [#2068](https://github.com/securo-finance/securo/pull/2068) | `3da341b7` | 🟢 Limpo | ⏭️ depende de #1991 (suspender workspace) |
| open a link the browser resolves to another site in a new tab | chat | [#2240](https://github.com/securo-finance/securo/pull/2240) | `1e8da6f7` | 🟠 Médio | ⬜ |
| release the workspace lock when tool initialization loses the claim | agents | [#2245](https://github.com/securo-finance/securo/pull/2245) | `1673dbc9` | 🟢 Limpo | ✅ lote 1 |
| free-text box only when the workspace has an assistant | onboarding | [#2243](https://github.com/securo-finance/securo/pull/2243) | `007522b8` | 🟠 Médio | ⬜ |
| keep one-off requests out of memory and skip the KB after web answers | agents | [#2295](https://github.com/securo-finance/securo/pull/2295) | `0f37f2b7` | 🟡 Leve | ⏭️ depende de #2213 (memória dos agentes) |
| open the bank picker from Connect my bank on first run | onboarding | [#2310](https://github.com/securo-finance/securo/pull/2310) | `bfefbcbd` | 🔴 Pesado | ⏭️ depende de #2212 (onboarding por conversa) |

### Workspaces, auth, admin e grupos

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| link the account a concurrent sign-up created instead of claiming it | oidc | [#1887](https://github.com/securo-finance/securo/pull/1887) | `e79677f8` | 🟢 Limpo | ✅ lote 1 |
| keep workspace data when a user is deleted | admin | [#1900](https://github.com/securo-finance/securo/pull/1900) | `59a671ec` | 🟡 Leve | ✅ lote 1 |
| record who changes the recovery email templates | admin | [#1956](https://github.com/securo-finance/securo/pull/1956) | `98e376be` | 🟢 Limpo | ✅ lote 1 |
| refuse icons longer than their 50-character column | schemas | [#1955](https://github.com/securo-finance/securo/pull/1955) | `aab0cab2` | 🟡 Leve | ✅ lote 1 |
| map cross-workspace shared categories to viewer equivalents | groups | [#1931](https://github.com/securo-finance/securo/pull/1931) | `bc250fea` | 🟢 Limpo | ✅ lote 1 |
| name and find a managed workspace by its manager | admin | [#2021](https://github.com/securo-finance/securo/pull/2021) | `3b0f0ff0` | 🟠 Médio | ⬜ |
| allow workspace manager to remove members and report role on archive | workspaces | [#2065](https://github.com/securo-finance/securo/pull/2065) | `b380c2b6` | 🟢 Limpo | ✅ lote 1 |
| hold suspension row locks across update and invite writes | workspaces | [#2066](https://github.com/securo-finance/securo/pull/2066) | `fb190c3f` | 🟡 Leve | ⏭️ depende de #1991 (suspender workspace) |
| hide write actions the server refuses when the workspace can't be written | workspaces | [#2085](https://github.com/securo-finance/securo/pull/2085) | `df301fa7` | 🟡 Leve | ✅ lote 1 |
| keep self-hosted entries out of the user menu on a hosted instance | shell | [#2092](https://github.com/securo-finance/securo/pull/2092) | `6c457989` | 🟠 Médio | ⬜ |
| end older sessions when the password is reset or changed | auth | [#2098](https://github.com/securo-finance/securo/pull/2098) | `3a6d88d8` | 🟡 Leve | ⏭️ depende de `password_set_at`, que vem do operator (#1965) |
| join a workspace only through an invitation the person accepts | workspaces | [#2102](https://github.com/securo-finance/securo/pull/2102) | `dde2f154` | 🔴 Pesado | ⬜ |
| managed instance invitees get no workspace of their own | workspaces | [#2125](https://github.com/securo-finance/securo/pull/2125) | `5ac50e44` | 🟠 Médio | ⬜ |
| count a converted group share in cents | groups | [#2173](https://github.com/securo-finance/securo/pull/2173) | `ceec4dd5` | 🟡 Leve | ✅ lote 1 |
| keep the owner's classification of shared rows over the list's own scope | row-security | [#2147](https://github.com/securo-finance/securo/pull/2147) | `1735808b` | 🟠 Médio | ⬜ |
| keep database error text out of HTTP responses | api | [#2182](https://github.com/securo-finance/securo/pull/2182) | `37fa525f` | 🟠 Médio | ✅ lote 5 |
| enforce suspension guards across notification, extraction, and ingest jobs | workspaces | [#2072](https://github.com/securo-finance/securo/pull/2072) | `85756a57` | 🟠 Médio | ⬜ |
| sum group spending in the group's currency and count debits only | groups | [#2229](https://github.com/securo-finance/securo/pull/2229) | `330e563e` | 🟢 Limpo | ✅ lote 1 |
| keep member names readable on narrow screens | workspace | [#2084](https://github.com/securo-finance/securo/pull/2084) | `5cb74f48` | 🟡 Leve | ✅ lote 1 |
| hide New workspace and Archive while the account is being closed | workspace | [#2087](https://github.com/securo-finance/securo/pull/2087) | `51801555` | 🟠 Médio | ⬜ |
| let the Members header wrap on narrow screens | workspace | [#2233](https://github.com/securo-finance/securo/pull/2233) | `63974a90` | 🟢 Limpo | ✅ lote 1 |
| return 404 on public invoice links for archived workspaces | invoices | [#2067](https://github.com/securo-finance/securo/pull/2067) | `2330eb81` | 🟢 Limpo | ✅ lote 1 |

### Infra e testes

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| perf: plan each statement with the values of its own call | db | [#1906](https://github.com/securo-finance/securo/pull/1906) | `ea156108` | 🟠 Médio | ✅ lote 5 |
| connect without plan_cache_mode when a pooler refuses it | db | [#1962](https://github.com/securo-finance/securo/pull/1962) | `328c1901` | 🟡 Leve | ✅ lote 5 |
| exclude lazy-loaded locale bundles from eager SW precache | pwa | [#2008](https://github.com/securo-finance/securo/pull/2008) | `1afc0974` | 🟡 Leve | ✅ lote 1 |
| keep provider plugin hold-expiry test dates relative to app_today | tests | [#2026](https://github.com/securo-finance/securo/pull/2026) | `47a00415` | 🟢 Limpo | ✅ lote 1 |
| run backend and frontend containers from /app under every runtime | compose | [#2013](https://github.com/securo-finance/securo/pull/2013) | `1d7f04e0` | 🟢 Limpo | ✅ lote 1 |
| update backend (non-major) | deps | [#2054](https://github.com/securo-finance/securo/pull/2054) | `2671461e` | 🟢 Limpo | ✅ lote 1 |
| name the bound workspace in the FX re-stamp queries | tasks | [#2115](https://github.com/securo-finance/securo/pull/2115) | `bc17676a` | 🟠 Médio | ⬜ |
| perf: cache hashed static assets as immutable | frontend | [#2132](https://github.com/securo-finance/securo/pull/2132) | `a4bbdcb4` | 🟢 Limpo | ✅ lote 1 |
| serve the PDF.js module worker as JavaScript | frontend | [#2145](https://github.com/securo-finance/securo/pull/2145) | `f8c2c523` | 🟠 Médio | ✅ lote 5 |
| perf: turn JIT off on the API's own connections | db | [#2176](https://github.com/securo-finance/securo/pull/2176) | `f5243740` | 🟠 Médio | ✅ lote 5 |
| recreate the backend pods while they mount a ReadWriteOnce claim | helm | [#2230](https://github.com/securo-finance/securo/pull/2230) | `7e92602b` | ⚪ Ignorar | ⬜ |
| make nginx client_max_body_size configurable with 30m default | infra | [#2060](https://github.com/securo-finance/securo/pull/2060) | `2a8a6ab9` | 🟡 Leve | ✅ lote 1 |

## Outros (chore, ci, docs, refactor, test)

| Commit | PR | Hash | Dificuldade | Status |
|---|---|---|---|---|
| ci(fast-lane): keep backend test names out of the auth word rule | [#1922](https://github.com/securo-finance/securo/pull/1922) | `5e95d0dc` | ⚪ Ignorar | ⬜ |
| chore: release v0.23.0 | [#1976](https://github.com/securo-finance/securo/pull/1976) | `2d13bc5f` | ⚪ Ignorar | ⬜ |
| refactor(workspaces): move the refused invite's account cleanup to the workspace service | [#1985](https://github.com/securo-finance/securo/pull/1985) | `d8489130` | 🟠 Médio | ⬜ |
| refactor(backend): build the image with uv sync, following Astral's Docker guide | [#2010](https://github.com/securo-finance/securo/pull/2010) | `4c9d3c3d` | 🟢 Limpo | ⬜ |
| test(test): keep the yearly cash flow and Enable Banking window tests off the calendar | [#2120](https://github.com/securo-finance/securo/pull/2120) | `0cf130a0` | 🟢 Limpo | ⬜ |
| chore: release v0.24.0 | [#2134](https://github.com/securo-finance/securo/pull/2134) | `b910018b` | ⚪ Ignorar | ⬜ |
| chore(deps): update frontend (non-major) | [#2050](https://github.com/securo-finance/securo/pull/2050) | `3a829468` | 🟡 Leve | ⬜ |
| chore(deps): update dependency uv to v0.13.10 | [#2049](https://github.com/securo-finance/securo/pull/2049) | `1efed932` | 🟡 Leve | ⬜ |
| test(agents): pin where each round's tool calls appear | [#2197](https://github.com/securo-finance/securo/pull/2197) | `5ab286f8` | 🟡 Leve | ⬜ |
| chore: release v0.25.0 | [#2221](https://github.com/securo-finance/securo/pull/2221) | `efd9291f` | ⚪ Ignorar | ⬜ |
| chore(deps): lock file maintenance | [#2110](https://github.com/securo-finance/securo/pull/2110) | `33139ad2` | 🟢 Limpo | ⬜ |
| ci(fast-lane): hold changes to the AI agents and the MCP server | [#2244](https://github.com/securo-finance/securo/pull/2244) | `7907437f` | ⚪ Ignorar | ⬜ |
| ci(fast-lane): exempt only text and images under docs/ | [#2247](https://github.com/securo-finance/securo/pull/2247) | `22aab903` | ⚪ Ignorar | ⬜ |
| chore(deps): update github actions (non-major) | [#2053](https://github.com/securo-finance/securo/pull/2053) | `675745e5` | 🟡 Leve | ⬜ |
| test(fx): clean the shared database before the dated rate book tests | [#2263](https://github.com/securo-finance/securo/pull/2263) | `61ed6e21` | 🟡 Leve | ⬜ |
| docs: keep interface conventions in a guide (ADR 0075) | [#2287](https://github.com/securo-finance/securo/pull/2287) | `9869c3df` | 🟢 Limpo | ⬜ |
| docs(readme): keep each optional capability to what it is and how to turn it on | [#2336](https://github.com/securo-finance/securo/pull/2336) | `660dbaab` | 🟡 Leve | ⬜ |
