# Port do upstream

Acompanha o que entra na fork vindo de [securo-finance/securo](https://github.com/securo-finance/securo) desde que a fork parou de fazer merge do upstream (2026-11-27). Cada item é trazido à mão, por cherry-pick ou reescrita.

- **Base:** último sync em `04614400` (2026-11-26, #1892).
- **Upstream lido até:** `c8ab2529` (2026-12-22, #2628).
- **Fora da lista:** o que só serve para instância gerenciada (operator, quotas, limite de módulos, assistente por workspace, trava de configurações, link de assinatura e o ADR de quotas).
- **Commits:** 453 (98 features, 322 fixes e perfs, 33 outros).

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
- **Lote 6** (2026-12-23): segurança, backup, Pluggy e previsão. Entraram o PyJWT no lugar do python-jose (#2502), o `cryptography` 50 (#2496), o `pdfjs-dist` 6 (#2497), o backup lido de um snapshot só (#2622), as parcelas que o saldo do cartão já embute contadas uma vez (#2311, #2334, #2344, #2364), a recorrente manual que vence a detectada (#2363), a data final que para a recorrente (#2353), a direção do cartão Pluggy pelo sinal (#2333, trazido porque o #2375 depende dele), Pix e compras fora de transferências e pacotes de regras que se atualizam (#2375), o payee do `operationTypeAdditionalInfo` (#2369), a fatura na moeda da conta (#2404), o agendamento pago com outro id (#2556) e o aviso de sync parcial (#2486). No fork, `balance_projection` leva essas parcelas do dia da compra para o vencimento da fatura, então os testes do upstream que esperam a dívida no calendário desde a compra foram ajustados. A coluna do #2375 é a migration `fork_004`. Ficaram de fora os reembolsos (#1776), o agente de categorização (#2332), as contas conjuntas (#1933), a classificação de crédito do banco (#2395) e o laço de RLS.
- **Lote 7** (2026-12-24): correções e cartão. Entraram as notas preservadas ao reaplicar regras (#2654), o tipo de crédito do cartão dito pelo banco (#2395), a fatura paga, parcial ou em aberto (#2398) e o que ela destrava na página e no widget do cartão (#2528, #2534, #2537, #2558, #2582), o override de fatura contado uma vez (#2261), o crédito de ciclos anteriores abatido da fatura (#2588, #2604), as transações ignoradas fora do gráfico do ciclo (#2669), as porcentagens escondidas no modo privacidade (#2358, #2368, #2571), os gastos em barras no dashboard (#2405, trazido porque o #2571 depende dele) e o `soupsieve` 4 (#2495, com o Python 3.11.5 do #2641). As colunas são as migrations `fork_005` e `fork_006`. Ficaram de fora o cartão da cobrança nos plugins (#2034), as somas de RLS e o `docs/DESIGN.md`, que a fork não tem.
- **Lote 8** (2026-12-24): recorrentes. Entraram o vencimento por dia útil com feriados, tolerância e palavras-chave (#1242, #2365, #2522), duplicar (#2374), as frequências a cada 4 semanas, 2 e 3 anos (#2624), o nome igual com outra caixa ou espaço (#2615), a recusa de data final antes da inicial (#2469), a conta certa de um recorrente em conta fechada (#2393), a pontuação de valores em volta da média (#2465) e o status visível no celular (#2568). No fork, `balance_projection` usa as mesmas regras de dia, o aviso de recorrente atrasado olha a data efetiva e a meta por salário conhece as frequências novas. As colunas são a migration `fork_007`. O #2343 espera os recorrentes detectados (#2331).
- **Lote 9** (2026-12-24): a categoria decide se um crédito é receita ou dinheiro de volta (ADR 0086). As migrações 169 e 170 do upstream viraram `fork_008` e `fork_009`. O calendário segue a regra pela projeção da fork (`balance_projection.py`). Ficaram de fora as partes de reembolsos vinculados e de RLS. O gasto do dia do plano diário continua contando só débitos.
- **Lote 10** (2026-12-24): aba Performance dos ativos, com retorno ponderado por tempo e por dinheiro, risco, índices e índices compostos. Também a linha de valor investido, o seletor de período, o retorno total e a ordenação das tabelas. O gráfico mantém a seleção de série da fork, e a linha de investido some com uma série isolada. As migrações 134, 135, 144 e 157 viraram `fork_010` a `fork_013`. O recharts subiu para 3.11.3. Ficaram de fora a ferramenta do MCP (#2438), as oito casas decimais (#2028) e a reordenação manual (#1941).
- **Lote 11** (2026-12-24): gráfico de histórico e projeção nas metas que não são manuais, e a simulação de mover um pagamento previsto no relatório de fluxo de caixa. Sem migração. O `format.ts` ganhou `toCents` e `readTypedAmount`, sem a regra nova de separadores do upstream.
- **Lote 12** (2026-12-24): extras pequenos. Importação de XLSX e mais formatos de data, parcelas já lançadas nas séries manuais e nova transação já na conta filtrada. Sem migração. Os anexos passam a aceitar CSV.
- **Lote 13** (2026-12-24): proventos. Um pagamento de ativo pode ser lançado no ativo ou ligado ao crédito que o trouxe, e a aba Proventos soma por mês, tipo e ativo. A migração 172 virou `fork_014`. O nome de ativo personalizado (#2454), o preenchimento pelo mercado (#2385) e as partes de reembolso ficaram de fora.

## Features

### Ativos

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Aba de performance | Nova aba com a rentabilidade da carteira contra benchmarks (CDI, Ibovespa...); base das outras features de performance | [#1096](https://github.com/securo-finance/securo/pull/1096) | `422041ee` | 🟡 Leve | ✅ lote 10 |
| Reordenar carteiras | Arrastar para reordenar as carteiras na página de Ativos | [#1938](https://github.com/securo-finance/securo/pull/1938) | `8e247ca3` | 🟡 Leve | ⬜ |
| "Mostrar arquivados" condicional | Esconde o toggle quando nenhuma carteira visível tem ativo arquivado (conflito é quase todo em teste podado) | [#2000](https://github.com/securo-finance/securo/pull/2000) | `9991914c` | 🟠 Médio | ⬜ |
| Reordenar ativos | Arrastar para reordenar os ativos dentro de uma carteira | [#1941](https://github.com/securo-finance/securo/pull/1941) | `4833c42b` | 🟠 Médio | ⬜ |
| Valor líquido investido no gráfico | Linha do aportado menos resgatado no gráfico da carteira | [#2014](https://github.com/securo-finance/securo/pull/2014) | `ce81278d` | 🟠 Médio | ✅ lote 10 |
| Seletor de período | Escolhe 1M, 6M, 1A... no gráfico de valor da carteira | [#2023](https://github.com/securo-finance/securo/pull/2023) | `a105205c` | 🟡 Leve | ✅ lote 10 |
| Retorno ponderado por dinheiro | Alterna TWR/MWR, o retorno que considera aportes e resgates | [#1264](https://github.com/securo-finance/securo/pull/1264) | `efe75282` | 🔴 Pesado | ✅ lote 10 |
| Métricas de risco | Volatilidade, drawdown e Sharpe na aba de performance | [#2122](https://github.com/securo-finance/securo/pull/2122) | `8fa1e87f` | 🟠 Médio | ✅ lote 10 |
| Benchmarks misturados | Benchmark próprio com pesos, ex.: 60% CDI e 40% IBOV | [#2025](https://github.com/securo-finance/securo/pull/2025) | `7bca8552` | 🔴 Pesado | ✅ lote 10 |
| Dicas nas colunas de risco | Explica cada coluna de risco; depende de #2122 | [#2394](https://github.com/securo-finance/securo/pull/2394) | `1cf98c19` | 🟡 Leve | ✅ lote 10 |
| Preço de mercado para B3 da Pluggy | Ações, FIIs e ETFs sincronizados ganham ticker e cotação | [#1732](https://github.com/securo-finance/securo/pull/1732) | `d66c0ad8` | 🟠 Médio | ⬜ |
| Nome primeiro em fundos | Mostra o nome antes do ticker em fundos e códigos opacos | [#2422](https://github.com/securo-finance/securo/pull/2422) | `008eeee3` | 🟡 Leve | ✅ lote 10 |
| Retorno total por ativo | Mostra o retorno total de cada ativo | [#2216](https://github.com/securo-finance/securo/pull/2216) | `6e83cc09` | 🟡 Leve | ✅ lote 10 |
| Preencher histórico pelo mercado | Completa os valores de antes do cadastro do ativo | [#2385](https://github.com/securo-finance/securo/pull/2385) | `4dd6ef8e` | 🔴 Pesado | ⬜ |
| Ordenar tabela de ativos | Ordena clicando no cabeçalho | [#2421](https://github.com/securo-finance/securo/pull/2421) | `f247ceb5` | 🟡 Leve | ✅ lote 10 |
| Período com dois dedos | Seleciona o período da performance no toque; depende de #1096 | [#2576](https://github.com/securo-finance/securo/pull/2576) | `90c12dac` | 🟡 Leve | ✅ lote 10 |
| Retorno sobre o custo | Na aba de performance; depende de #1096 | [#2611](https://github.com/securo-finance/securo/pull/2611) | `ed97f6f2` | 🟠 Médio | ✅ lote 10 |
| Período Tudo na performance | Depende de #1096 | [#2612](https://github.com/securo-finance/securo/pull/2612) | `597a08ca` | 🔴 Pesado | ✅ lote 10 |
| Preservar o nome do ativo | O sync não troca o nome que a pessoa deu | [#2454](https://github.com/securo-finance/securo/pull/2454) | `1ff9483e` | 🔴 Pesado | ⬜ |
| Proventos nos ativos | Registra dividendos e JCP e liga aos créditos que os pagaram | [#2532](https://github.com/securo-finance/securo/pull/2532) | `e36d3517` | 🔴 Pesado | ✅ lote 13 |
| Retorno ajustado por fluxo | Retorno de cada ativo descontando aportes e resgates | [#2449](https://github.com/securo-finance/securo/pull/2449) | `b46116c8` | 🔴 Pesado | ⬜ |
| Aba de proventos | Proventos por mês, ativo e tipo; depende de #2532 | [#2663](https://github.com/securo-finance/securo/pull/2663) | `ce9c28ad` | 🔴 Pesado | ✅ lote 13 |

### Transações, contas e cartão

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Juros/principal em empréstimo sem garantia | Divide a parcela em juros e principal também em empréstimo pessoal | [#1928](https://github.com/securo-finance/securo/pull/1928) | `57c8745b` | 🟡 Leve | ⬜ |
| Conta de origem e coleções | O diálogo da transação mostra a conta de origem e as coleções | [#2031](https://github.com/securo-finance/securo/pull/2031) | `9e4f6953` | 🟠 Médio | ⬜ |
| Reembolsos e estornos vinculados | Liga o reembolso à compra original; relatórios contam só o líquido | [#1776](https://github.com/securo-finance/securo/pull/1776) | `a47438d6` | 🔴 Pesado | ⬜ |
| Vincular estorno à compra | Liga sozinho o estorno que o banco nomeia; depende de #1776 e #2395 | [#2435](https://github.com/securo-finance/securo/pull/2435) | `dafa5bb1` | 🟡 Leve | ⬜ |
| Lançar todas as parcelas | Série manual de parcelas pode lançar todas de uma vez | [#2456](https://github.com/securo-finance/securo/pull/2456) | `ece66d3d` | 🟡 Leve | ✅ lote 12 |
| Reajuste de empréstimo por índice | Corrige saldo e parcela por IPCA, IGP-M etc. | [#2484](https://github.com/securo-finance/securo/pull/2484) | `3735efbd` | 🟡 Leve | ⬜ |
| Próxima parcela no saldo real | Divide a próxima parcela e conta o que falta pelo saldo real | [#2520](https://github.com/securo-finance/securo/pull/2520) | `82536261` | 🟠 Médio | ⬜ |
| Parcelas que faltam no ritmo atual | Lista as parcelas restantes do empréstimo | [#2540](https://github.com/securo-finance/securo/pull/2540) | `a6412bf5` | 🟠 Médio | ⬜ |
| Nova transação na conta filtrada | O formulário abre na conta do filtro da lista | [#2542](https://github.com/securo-finance/securo/pull/2542) | `d1501ed9` | 🟢 Limpo | ✅ lote 12 |
| Marcar como não lida | Devolve o marcador de nova à transação | [#2633](https://github.com/securo-finance/securo/pull/2633) | `0ee997ee` | 🟡 Leve | ⬜ |

### Dashboard, relatórios, forecast, orçamentos e metas

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Histórico de metas | Gráficos da evolução de cada meta | [#1842](https://github.com/securo-finance/securo/pull/1842) | `48087ae7` | 🟢 Limpo | ✅ lote 11 |
| Sugerir regra após categorizar | Depois de uma categorização rápida no dashboard, oferece criar uma regra | [#2133](https://github.com/securo-finance/securo/pull/2133) | `8e2a196a` | 🟡 Leve | ⬜ |
| Conta no painel de transações | Cada linha do widget de transações do dashboard mostra a conta | [#2206](https://github.com/securo-finance/securo/pull/2206) | `f15dfc13` | 🟡 Leve | ⬜ |
| Meta de quitar dívida | Meta que vai do saldo negativo até zero | [#2074](https://github.com/securo-finance/securo/pull/2074) | `3b473347` | 🟠 Médio | ⬜ |
| Gastos em barras no dashboard | Troca a rosca do widget de gastos por barras ordenadas | [#2405](https://github.com/securo-finance/securo/pull/2405) | `472ad8f2` | 🟢 Limpo | ✅ lote 7 |
| Composição em barras nos relatórios | Troca os dois anéis por barras | [#2408](https://github.com/securo-finance/securo/pull/2408) | `cabbffcd` | 🟡 Leve | ⬜ |
| Widget de assinaturas do cartão | Custo mensal e as cinco maiores; depende de #2141 | [#2142](https://github.com/securo-finance/securo/pull/2142) | `022f0b02` | 🟡 Leve | ⬜ |
| Esconder transação do dashboard | Some da lista do dashboard e continua nos totais | [#2191](https://github.com/securo-finance/securo/pull/2191) | `d7cded47` | 🔴 Pesado | ⬜ |
| Simular mudança de pagamento | Compara o fluxo de caixa ao mudar a data de um pagamento | [#2628](https://github.com/securo-finance/securo/pull/2628) | `c8ab2529` | 🟠 Médio | ✅ lote 11 |

### Recorrentes, regras e categorias

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Filtrar payees já usados | O dropdown da condição de payee esconde os que já estão na regra | [#2062](https://github.com/securo-finance/securo/pull/2062) | `1e301d33` | 🟡 Leve | ⬜ |
| Assinaturas e hábitos no cartão | Detecta assinaturas e gastos recorrentes nas cobranças do cartão | [#2141](https://github.com/securo-finance/securo/pull/2141) | `5f073d16` | 🟢 Limpo | ⬜ |
| Cor em hex/RGB | Digitar a cor da categoria ou do grupo em hex ou RGB | [#2274](https://github.com/securo-finance/securo/pull/2274) | `76f3c78f` | 🟡 Leve | ⬜ |
| Agente categoriza o que nenhuma regra pegou | Um agente sugere a categoria, e ela espera revisão em Regras | [#2332](https://github.com/securo-finance/securo/pull/2332) | `1553ce2e` | 🔴 Pesado | ⬜ |
| Recorrentes detectados após o sync | Cria sozinho os recorrentes detectados quando chegam transações | [#2331](https://github.com/securo-finance/securo/pull/2331) | `c7d57b4d` | 🟠 Médio | ⬜ |
| Corrigir a categoria do agente | Corrige a sugestão na fila e arquiva as parecidas junto; depende de #2332 | [#2354](https://github.com/securo-finance/securo/pull/2354) | `c3978dfe` | 🔴 Pesado | ⬜ |
| Recorrente por dia útil | Vencimento no enésimo dia útil, com feriados, e casamento com a cobrança real | [#1242](https://github.com/securo-finance/securo/pull/1242) | `86ba6818` | 🟠 Médio | ✅ lote 8 |
| Duplicar recorrente | Botão que abre uma cópia do recorrente para salvar | [#2374](https://github.com/securo-finance/securo/pull/2374) | `5cee3d0a` | 🟡 Leve | ✅ lote 8 |
| Categoria decide se crédito é receita | Crédito em categoria de gasto abate o gasto em vez de virar receita | [#2436](https://github.com/securo-finance/securo/pull/2436) | `6a837f1c` | 🔴 Pesado | ✅ lote 9 |
| Limpar data e buscar moeda | No formulário de recorrentes | [#2380](https://github.com/securo-finance/securo/pull/2380) | `17297246` | 🔴 Pesado | ⬜ |
| Lembrar seções recolhidas | Categorias e ativos guardam o que estava recolhido | [#2487](https://github.com/securo-finance/securo/pull/2487) | `87680f12` | 🟠 Médio | ⬜ |
| Categoria como condição de regra | Regras podem testar categoria e grupo | [#2073](https://github.com/securo-finance/securo/pull/2073) | `02e00835` | 🟠 Médio | ⬜ |
| Ação de regra: adicionar ao grupo | A regra divide a despesa com um grupo | [#2488](https://github.com/securo-finance/securo/pull/2488) | `ad64703f` | 🟠 Médio | ⬜ |
| Recorrente a cada 4 semanas, 2 ou 3 anos | Novas frequências | [#2624](https://github.com/securo-finance/securo/pull/2624) | `9a618072` | 🟠 Médio | ✅ lote 8 |
| Recorrente segue o valor pago | Acompanha o valor pago pelo payee esperado | [#2382](https://github.com/securo-finance/securo/pull/2382) | `8a7ca0bc` | 🔴 Pesado | ⬜ |
| Regra liga crédito ao ativo | Regra registra o provento do ativo; depende de #2532 | [#2662](https://github.com/securo-finance/securo/pull/2662) | `1a683905` | 🔴 Pesado | ⬜ |

### Câmbio, moedas e idiomas

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Locale zh-CN | Tradução para chinês simplificado | [#2006](https://github.com/securo-finance/securo/pull/2006) | `ec775046` | 🟢 Limpo | ⬜ |
| Moeda TZS | Adiciona o xelim tanzaniano | [#2178](https://github.com/securo-finance/securo/pull/2178) | `a22bad3c` | 🟡 Leve | ⬜ |
| Locale zh-HK | Tradução para chinês tradicional (Hong Kong) | [#2317](https://github.com/securo-finance/securo/pull/2317) | `9855e774` | 🔴 Pesado | ⬜ |
| Moeda MAD | Adiciona o dirham marroquino | [#2428](https://github.com/securo-finance/securo/pull/2428) | `74f6c3d5` | 🟠 Médio | ⬜ |

### Import, conexões, plugins e MCP

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| Plugin envia o cartão da cobrança | Plugin de banco informa em qual cartão a compra caiu | [#2034](https://github.com/securo-finance/securo/pull/2034) | `6df9b908` | 🟢 Limpo | ⬜ |
| MCP com datas de fatura e parcelas | O MCP expõe a data efetiva na fatura e os dados das parcelas | [#2027](https://github.com/securo-finance/securo/pull/2027) | `ff8b486b` | 🟡 Leve | ⬜ |
| Plugins de relatório leem metas | Libera as metas do workspace para plugins de relatório | [#2061](https://github.com/securo-finance/securo/pull/2061) | `4bb3958d` | 🟢 Limpo | ⬜ |
| Info do token de acesso | `GET /api/auth/token-info` devolve o workspace e os escopos do token | [#1998](https://github.com/securo-finance/securo/pull/1998) | `e6436bc4` | 🟢 Limpo | ⬜ |
| Webhook da Pluggy | Recebe eventos da Pluggy (env `PLUGGY_WEBHOOK_SECRET`) em vez de esperar o polling | [#2211](https://github.com/securo-finance/securo/pull/2211) | `75146161` | 🟠 Médio | ⬜ |
| Imagens no README do plugin | Renderiza imagens do README a partir do repo do plugin, no commit fixado | [#2272](https://github.com/securo-finance/securo/pull/2272) | `a743e97d` | 🟢 Limpo | ⬜ |
| MCP propõe ativos manuais | Ferramentas do MCP que propõem criar e editar ativos manuais | [#1929](https://github.com/securo-finance/securo/pull/1929) | `87b3caae` | 🟠 Médio | ⬜ |
| Fuso do workspace para plugins | Passa o fuso horário do workspace aos plugins | [#2372](https://github.com/securo-finance/securo/pull/2372) | `28fa8111` | 🟢 Limpo | ⬜ |
| Cliente Pluggy por workspace | Um workspace pode usar as próprias credenciais da Pluggy | [#1945](https://github.com/securo-finance/securo/pull/1945) | `57092a88` | 🟠 Médio | ⬜ |
| Versão compatível do plugin | Oferece a versão mais nova que este Securo roda | [#2420](https://github.com/securo-finance/securo/pull/2420) | `f792e29a` | 🟡 Leve | ⬜ |
| Barras nos gráficos de plugin | Desenha pizza e rosca de plugins como barras | [#2410](https://github.com/securo-finance/securo/pull/2410) | `78db907e` | 🟢 Limpo | ⬜ |
| Grupos no list_categories | O MCP devolve os grupos das categorias | [#2451](https://github.com/securo-finance/securo/pull/2451) | `d97ada9f` | 🟡 Leve | ⬜ |
| Importar XLSX | Lê planilhas XLSX e mais formatos de data | [#2447](https://github.com/securo-finance/securo/pull/2447) | `16cdc08e` | 🟡 Leve | ✅ lote 12 |
| Reservas do banco como ativos | Cofrinhos do Mercado Pago viram ativos sincronizados | [#2307](https://github.com/securo-finance/securo/pull/2307) | `31b534f3` | 🟠 Médio | ⬜ |
| MCP com performance da carteira | Depende de #1096 | [#2438](https://github.com/securo-finance/securo/pull/2438) | `079fb1db` | 🟡 Leve | ⬜ |
| Idiomas para o plugin | Informa ao plugin os idiomas das pessoas da conexão | [#2637](https://github.com/securo-finance/securo/pull/2637) | `8059ed7c` | 🟠 Médio | ⬜ |
| Saldo final no get_account_summary | No MCP | [#2664](https://github.com/securo-finance/securo/pull/2664) | `93ed46e9` | 🟢 Limpo | ⬜ |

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
| Primeira olhada nos dados | O assistente volta ao chat depois da primeira importação; depende de #2212 | [#2357](https://github.com/securo-finance/securo/pull/2357) | `ff2aabb2` | 🔴 Pesado | ⬜ |
| Barras no lugar de pizza no chat | Gráficos do chat usam barras ordenadas | [#2411](https://github.com/securo-finance/securo/pull/2411) | `9dd14f69` | 🟢 Limpo | ⬜ |

### Workspaces, auth, admin e grupos

| Feature | O que faz | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| RLS no Postgres | O Postgres garante o limite entre workspaces (row-level security); conflito leve, mas muda o banco inteiro | [#1881](https://github.com/securo-finance/securo/pull/1881) | `d84ad3d3` | 🟡 Leve | ⬜ |
| Suspender workspace | O admin suspende um workspace | [#1991](https://github.com/securo-finance/securo/pull/1991) | `13609d24` | 🔴 Pesado | ⬜ |
| Primeiro acesso editável | O e-mail do primeiro acesso pode ser editado; login depois da primeira senha | [#2052](https://github.com/securo-finance/securo/pull/2052) | `faddec22` | 🔴 Pesado | ⬜ |
| Tokens de acesso na interface | Cria, lista e revoga tokens pelo menu da conta | [#1349](https://github.com/securo-finance/securo/pull/1349) | `81a3af0d` | 🟠 Médio | ⬜ |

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
| refuse an asset value the column cannot hold | assets | [#1952](https://github.com/securo-finance/securo/pull/1952) | `f59a2e54` | 🟠 Médio | ✅ lote 10 |
| value the Assets screen at today and leave out future-dated valuations | assets | [#1957](https://github.com/securo-finance/securo/pull/1957) | `91811c49` | 🟢 Limpo | ✅ lote 1 |
| perf: read each currency's FX series once for the portfolio trend | assets | [#1961](https://github.com/securo-finance/securo/pull/1961) | `b535a821` | 🟢 Limpo | ✅ lote 1 |
| fall back to showing archive toggle when archived-count request fails | assets | [#2004](https://github.com/securo-finance/securo/pull/2004) | `7ee7289a` | 🟡 Leve | ⏭️ depende de #2000 ("mostrar arquivados" condicional) |
| performance tab follow-ups from #1096 | assets | [#2057](https://github.com/securo-finance/securo/pull/2057) | `445d10af` | 🟠 Médio | ✅ lote 10 |
| give the performance chart distinct Y labels on small returns | assets | [#2082](https://github.com/securo-finance/securo/pull/2082) | `7d605ebd` | 🟠 Médio | ✅ lote 10 |
| hold valuations of a billion and refuse larger ones with a 422 | assets | [#1989](https://github.com/securo-finance/securo/pull/1989) | `12812c58` | 🟠 Médio | ✅ lote 10 |
| preserve eight-decimal share quantities | assets | [#2028](https://github.com/securo-finance/securo/pull/2028) | `4ce46f83` | 🟠 Médio | ⬜ |
| only say valuations limit the risk window when they do, and drop the sign on volatility | assets | [#2160](https://github.com/securo-finance/securo/pull/2160) | `0f7a2c6e` | 🟠 Médio | ✅ lote 10 |
| write quantities as plain decimals in the account language | assets | [#2161](https://github.com/securo-finance/securo/pull/2161) | `781e1cb8` | 🟡 Leve | ✅ lote 1 |
| annualize the risk return only over a year of elapsed time | assets | [#2149](https://github.com/securo-finance/securo/pull/2149) | `2bf0db06` | 🟠 Médio | ✅ lote 10 |
| import trades missed for closed and offsetting positions | assets | [#2105](https://github.com/securo-finance/securo/pull/2105) | `43baa0f1` | 🟡 Leve | ✅ lote 10 |
| align portfolio and benchmark risk observations | assets | [#2215](https://github.com/securo-finance/securo/pull/2215) | `a4e0240b` | 🟠 Médio | ✅ lote 10 |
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
| let a holding reported gone without a sale leave at its value | performance | [#2305](https://github.com/securo-finance/securo/pull/2305) | `af52cb54` | 🟠 Médio | ✅ lote 10 |
| keep the history of a holding the sync archives | assets | [#2376](https://github.com/securo-finance/securo/pull/2376) | `8b6d39c5` | 🟡 Leve | ⬜ |
| scale TASE prices quoted in agorot to shekels | market-price | [#2321](https://github.com/securo-finance/securo/pull/2321) | `0492fd4b` | 🟡 Leve | ⬜ |
| track the chart drag state in a ref | assets | [#2431](https://github.com/securo-finance/securo/pull/2431) | `d2172a26` | 🟡 Leve | ✅ lote 10 |
| disclose the observed performance window | assets | [#2437](https://github.com/securo-finance/securo/pull/2437) | `3e60c238` | 🟠 Médio | ✅ lote 10 |
| trust a source's closes only back to the trades that agree with them | assets | [#2513](https://github.com/securo-finance/securo/pull/2513) | `1f32b9b6` | 🟠 Médio | ⬜ |
| carry a synced buy to the snapshot that shows it in the time-weighted chain | assets | [#2530](https://github.com/securo-finance/securo/pull/2530) | `9d63a9e6` | 🟡 Leve | ✅ lote 10 |
| keep every valuation day before a holding's first value | assets | [#2527](https://github.com/securo-finance/securo/pull/2527) | `3d88e54c` | 🟡 Leve | ✅ lote 10 |
| let trades of a holding whose connection is gone be edited and deleted | assets | [#2490](https://github.com/securo-finance/securo/pull/2490) | `f97e9e53` | 🟡 Leve | ⬜ |
| stop offering a market history fill the trades already refused | assets | [#2536](https://github.com/securo-finance/securo/pull/2536) | `8c5243c0` | 🟡 Leve | ⬜ |
| step the portfolio value chart between trend points | assets | [#2572](https://github.com/securo-finance/securo/pull/2572) | `e6d592fc` | 🟡 Leve | ⬜ |
| refuse a list position outside 0..2^31-1 | assets | [#2573](https://github.com/securo-finance/securo/pull/2573) | `dcaa9057` | 🟠 Médio | ⬜ |
| keep the performance chart still while a finger moves the period | assets | [#2577](https://github.com/securo-finance/securo/pull/2577) | `8e16df0a` | 🟠 Médio | ✅ lote 10 |
| read the asset form numbers in the display format | assets | [#2602](https://github.com/securo-finance/securo/pull/2602) | `76d1560c` | 🔴 Pesado | ⬜ |
| read buy and sell numbers in the display format | assets | [#2605](https://github.com/securo-finance/securo/pull/2605) | `a7cb60ca` | 🟡 Leve | ⬜ |
| drop a market quote that lands after the dialog was reset | assets | [#2607](https://github.com/securo-finance/securo/pull/2607) | `3cdc013b` | 🟡 Leve | ⬜ |
| explain the return methods in plain words in Performance | assets | [#2614](https://github.com/securo-finance/securo/pull/2614) | `cd814d77` | 🟠 Médio | ✅ lote 10 |
| write holding percentages in the display number format | assets | [#2617](https://github.com/securo-finance/securo/pull/2617) | `3c50ac8a` | 🟠 Médio | ✅ lote 10 |
| fit the Performance period and method buttons on a narrow phone | assets | [#2621](https://github.com/securo-finance/securo/pull/2621) | `140443b8` | 🟠 Médio | ✅ lote 10 |
| address the Income tab's review suggestions | assets | [#2673](https://github.com/securo-finance/securo/pull/2673) | `85081364` | 🔴 Pesado | ✅ lote 13 |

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
| move a held installment on its purchase day in the card's balance column | accounts | [#2344](https://github.com/securo-finance/securo/pull/2344) | `87f81079` | 🟢 Limpo | ✅ lote 6 |
| count a bill override on one unbilled bar only | cards | [#2261](https://github.com/securo-finance/securo/pull/2261) | `6f5f2b75` | 🟢 Limpo | ✅ lote 7 |
| tell a refund from a bill payment by what the bank says | cards | [#2395](https://github.com/securo-finance/securo/pull/2395) | `4b8697f5` | 🟠 Médio | ✅ lote 7 |
| show whether a card's bill was paid | cards | [#2398](https://github.com/securo-finance/securo/pull/2398) | `972af94b` | 🟠 Médio | ✅ lote 7 |
| pair a same-amount chain that only one pairing explains | transfers | [#2433](https://github.com/securo-finance/securo/pull/2433) | `f620d6e1` | 🟢 Limpo | ⬜ |
| say when posted installments start to count | transactions | [#2489](https://github.com/securo-finance/securo/pull/2489) | `defe2945` | 🟢 Limpo | ✅ lote 12 |
| say which readjustment percent the API would refuse | loans | [#2500](https://github.com/securo-finance/securo/pull/2500) | `34e7baba` | 🟡 Leve | ⬜ |
| net a member's links in the viewer's currency | reimbursements | [#2505](https://github.com/securo-finance/securo/pull/2505) | `7ffb5c6c` | 🟡 Leve | ⬜ |
| keep an opening debit out of an account's expenses | accounts | [#2521](https://github.com/securo-finance/securo/pull/2521) | `6cde7064` | 🟢 Limpo | ⬜ |
| open the cycle that just closed on the statement close day | credit-cards | [#2528](https://github.com/securo-finance/securo/pull/2528) | `f19a9da2` | 🟢 Limpo | ✅ lote 7 |
| read amounts with the display locale like the transaction dialog | accounts | [#2523](https://github.com/securo-finance/securo/pull/2523) | `85214b64` | 🟡 Leve | ⬜ |
| open the card page on the overdue unpaid bill | cards | [#2534](https://github.com/securo-finance/securo/pull/2534) | `69066337` | 🟠 Médio | ✅ lote 7 |
| keep a "no bill" bar for a month the provider skipped | credit-cards | [#2537](https://github.com/securo-finance/securo/pull/2537) | `7788654e` | 🟢 Limpo | ✅ lote 7 |
| show nothing left on a loan paid off ahead of its contract | loans | [#2543](https://github.com/securo-finance/securo/pull/2543) | `1502e254` | 🟡 Leve | ⬜ |
| lead the card page with the bill the bank published | credit-cards | [#2558](https://github.com/securo-finance/securo/pull/2558) | `34628e68` | 🟡 Leve | ✅ lote 7 |
| show the next at-pace payment once the term is over | loans | [#2553](https://github.com/securo-finance/securo/pull/2553) | `ac073b9e` | 🟡 Leve | ⬜ |
| file a row on a due date with two bills in its own currency | cards | [#2545](https://github.com/securo-finance/securo/pull/2545) | `8fab0b0e` | 🟢 Limpo | ⬜ |
| forecast a member's link in the viewer's currency | reimbursements | [#2562](https://github.com/securo-finance/securo/pull/2562) | `05e3d8ff` | 🟠 Médio | ⬜ |
| let people splits follow an amount-only edit | transactions | [#2570](https://github.com/securo-finance/securo/pull/2570) | `3b85554f` | 🟡 Leve | ⬜ |
| take the credit left by earlier cycles off the bill total | cards | [#2588](https://github.com/securo-finance/securo/pull/2588) | `ec4dbad7` | 🟡 Leve | ✅ lote 7 |
| show the name the person gave an account everywhere | accounts | [#2548](https://github.com/securo-finance/securo/pull/2548) | `4654b82e` | 🟠 Médio | ⬜ |
| read transfer amounts in the display format | transactions | [#2601](https://github.com/securo-finance/securo/pull/2601) | `ef0ba19a` | 🟠 Médio | ⬜ |
| take the carried credit off the open bill the dashboard shows | cards | [#2604](https://github.com/securo-finance/securo/pull/2604) | `b1ab4334` | 🟡 Leve | ✅ lote 7 |
| keep the card summary amounts whole on a phone | accounts | [#2627](https://github.com/securo-finance/securo/pull/2627) | `978c1819` | 🟡 Leve | ⬜ |
| keep a card's summary in two rows until three figures fit | accounts | [#2629](https://github.com/securo-finance/securo/pull/2629) | `cbbbd8ca` | 🟡 Leve | ⬜ |
| read loan rates and the card limit in the display format | accounts | [#2608](https://github.com/securo-finance/securo/pull/2608) | `6d29b8fc` | 🟠 Médio | ⬜ |
| mock useDisplayLocaleSettled in the partial sync test | accounts | [#2661](https://github.com/securo-finance/securo/pull/2661) | `dd54b1dd` | 🟡 Leve | ⬜ |
| retain raw payee text on manual entries and installments (#2645) | transactions | [#2653](https://github.com/securo-finance/securo/pull/2653) | `01e84168` | 🟢 Limpo | ⬜ |
| exclude ignored transactions from credit card cycle chart | accounts | [#2669](https://github.com/securo-finance/securo/pull/2669) | `03009d0a` | 🟢 Limpo | ✅ lote 7 |

### Dashboard, relatórios, forecast, orçamentos e metas

| Fix | Área | PR | Commit | Dificuldade | Status |
|---|---|---|---|---|---|
| perf: read the income-expenses forecast once per window | reports | [#1905](https://github.com/securo-finance/securo/pull/1905) | `3426e4ed` | 🟢 Limpo | ✅ lote 1 |
| align Balance Evolution and date badges to accrual mode | dashboard | [#1930](https://github.com/securo-finance/securo/pull/1930) | `68ee9834` | 🟡 Leve | ✅ lote 1 |
| draw asset history from the last valuation and stop repeating axis months | goals | [#1949](https://github.com/securo-finance/securo/pull/1949) | `d818363d` | 🟠 Médio | ✅ lote 11 |
| keep the target label above the floor line and off the axis | goals | [#1950](https://github.com/securo-finance/securo/pull/1950) | `72dd367e` | 🟠 Médio | ✅ lote 11 |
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
| leave a card's later purchases out of its past debt | reports | [#2311](https://github.com/securo-finance/securo/pull/2311) | `c6464592` | 🟡 Leve | ✅ lote 6 |
| keep an old purchase's installments in its card's past debt | reports | [#2334](https://github.com/securo-finance/securo/pull/2334) | `fe95949a` | 🟠 Médio | ✅ lote 6 |
| stop the page shifting and Money Map resetting the scroll on tab switch | reports | [#2325](https://github.com/securo-finance/securo/pull/2325) | `f64e73a0` | 🟡 Leve | ⬜ |
| mark the clicked tab at once and render the report as a transition | reports | [#2326](https://github.com/securo-finance/securo/pull/2326) | `e9ab2900` | 🟡 Leve | ⬜ |
| stop counting a card's held installments twice | forecast | [#2364](https://github.com/securo-finance/securo/pull/2364) | `7d293904` | 🟡 Leve | ✅ lote 6 |
| end a connected account's history at its reported balance | goals | [#2381](https://github.com/securo-finance/securo/pull/2381) | `10f8ca3c` | 🟠 Médio | ⬜ |
| reset offsets for fallback ranges | reports | [#2378](https://github.com/securo-finance/securo/pull/2378) | `d9146462` | 🟡 Leve | ⬜ |
| translate the composition legend's hidden-items count | reports | [#2387](https://github.com/securo-finance/securo/pull/2387) | `2048f462` | 🟡 Leve | ⬜ |
| read rates and balances once for a daily net worth trend | reports | [#2335](https://github.com/securo-finance/securo/pull/2335) | `a9cfa0e8` | 🟡 Leve | ⬜ |
| leave closed accounts out of the needs-categorizing count | dashboard | [#2175](https://github.com/securo-finance/securo/pull/2175) | `8ce0a92f` | 🟠 Médio | ⬜ |
| let a manual recurring rule win over a skewed detected pattern (#2355) | forecast | [#2363](https://github.com/securo-finance/securo/pull/2363) | `efdf61f3` | 🟡 Leve | ✅ lote 6 |
| net reimbursement links in the day totals | calendar | [#2466](https://github.com/securo-finance/securo/pull/2466) | `0d904fcf` | 🟡 Leve | ⬜ |
| list money back with expenses in the drill-downs | dashboard | [#2441](https://github.com/securo-finance/securo/pull/2441) | `f56c4513` | 🟠 Médio | ✅ lote 9 |
| net money back in the calendar, exports, plugins and assistant | reports | [#2443](https://github.com/securo-finance/securo/pull/2443) | `f2b5f8bb` | 🟠 Médio | ✅ lote 9 |
| show the month's outflows with one sign when refunds exceed spending | dashboard | [#2477](https://github.com/securo-finance/securo/pull/2477) | `cf819566` | 🟡 Leve | ✅ lote 9 |
| sign the expenses drill-down total like its card | dashboard | [#2479](https://github.com/securo-finance/securo/pull/2479) | `e6b5ea0b` | 🟠 Médio | ✅ lote 9 |
| keep a pending reimbursement offset within the cents its lines count (#2475) | reports | [#2482](https://github.com/securo-finance/securo/pull/2482) | `91677867` | 🟡 Leve | ⬜ |
| hide each category share in the spending distribution while values are hidden | dashboard | [#2571](https://github.com/securo-finance/securo/pull/2571) | `38d25fc2` | 🟡 Leve | ✅ lote 7 |
| flag a net worth total that counted a currency 1:1 | reports | [#2561](https://github.com/securo-finance/securo/pull/2561) | `bbf428b5` | 🟡 Leve | ⬜ |
| keep a limit's currency when an edit has no rate to restate it | budgets | [#2555](https://github.com/securo-finance/securo/pull/2555) | `9ac06438` | 🟢 Limpo | ⬜ |
| lead the credit cards widget with each card's open bill | dashboard | [#2582](https://github.com/securo-finance/securo/pull/2582) | `83572f23` | 🟠 Médio | ✅ lote 7 |
| keep native forecast fractions for projected_expenses | dashboard | [#2609](https://github.com/securo-finance/securo/pull/2609) | `4d02941b` | 🟡 Leve | ✅ lote 9 |
| open the Include estimate explanation on click and tap | reports | [#2626](https://github.com/securo-finance/securo/pull/2626) | `053b8d67` | 🟢 Limpo | ⬜ |
| read amounts in the display format | goals,budgets | [#2631](https://github.com/securo-finance/securo/pull/2631) | `1f7c1228` | 🟠 Médio | ⬜ |
| leave an unpaired bill payment debit out of the Money Map contributions | reports | [#2630](https://github.com/securo-finance/securo/pull/2630) | `dc2f5958` | 🟡 Leve | ⬜ |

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
| count only detected items in the month summary when filtered | recurring | [#2343](https://github.com/securo-finance/securo/pull/2343) | `9326acff` | 🟡 Leve | ⏭️ depende de #2331 (recorrentes detectados) |
| group similar descriptions written in any alphabet | rules | [#2360](https://github.com/securo-finance/securo/pull/2360) | `945eb6b4` | 🟡 Leve | ⬜ |
| keep Reject inside the card on a phone in the agent's waiting list | rules | [#2359](https://github.com/securo-finance/securo/pull/2359) | `94f9bb8a` | 🟡 Leve | ⬜ |
| renumber the business-day migration and fill the new fields in the page test | recurring | [#2365](https://github.com/securo-finance/securo/pull/2365) | `e30577ee` | 🟡 Leve | ✅ lote 8 |
| show the account a bill on a closed account saves to | recurring | [#2393](https://github.com/securo-finance/securo/pull/2393) | `5fdceda2` | 🟡 Leve | ✅ lote 8 |
| stop a bill whose end date is moved before its next occurrence | recurring | [#2353](https://github.com/securo-finance/securo/pull/2353) | `59c6fd7c` | 🟢 Limpo | ✅ lote 6 |
| show a debit as negative and in red in the agent's waiting list | rules | [#2446](https://github.com/securo-finance/securo/pull/2446) | `2f8c36e7` | 🟠 Médio | ⬜ |
| score amount consistency around the mean again | recurring | [#2465](https://github.com/securo-finance/securo/pull/2465) | `2983a149` | 🟠 Médio | ✅ lote 8 |
| refuse an end date before the start date | recurring | [#2469](https://github.com/securo-finance/securo/pull/2469) | `382317e5` | 🟠 Médio | ✅ lote 8 |
| mark as income the categories whose credits outweigh their debits | categories | [#2470](https://github.com/securo-finance/securo/pull/2470) | `07d439ca` | 🟡 Leve | ✅ lote 9 |
| stop a bill only when an edit moves its end or calendar | recurring | [#2522](https://github.com/securo-finance/securo/pull/2522) | `868238eb` | 🟡 Leve | ✅ lote 8 |
| show status and next date under the name on a phone | recurring | [#2568](https://github.com/securo-finance/securo/pull/2568) | `5dd67cf2` | 🟡 Leve | ✅ lote 8 |
| keep the rule dialog inside a phone screen with the preview open | rules | [#2597](https://github.com/securo-finance/securo/pull/2597) | `3c9942ab` | 🟢 Limpo | ⬜ |
| refuse a blank category or group name | categories | [#2616](https://github.com/securo-finance/securo/pull/2616) | `054b2f04` | 🟡 Leve | ⬜ |
| treat a name in other case or spacing as the same bill | recurring | [#2615](https://github.com/securo-finance/securo/pull/2615) | `181ee41c` | 🟡 Leve | ✅ lote 8 |
| say a blank name under the field, in every language | categories | [#2619](https://github.com/securo-finance/securo/pull/2619) | `acb3e59f` | 🟠 Médio | ⬜ |
| preserve notes when reapplying non-note actions (#2650) | rules | [#2654](https://github.com/securo-finance/securo/pull/2654) | `9a6f6b86` | 🟡 Leve | ✅ lote 7 |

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
| add the recurring duplicate action to zh-HK | i18n | [#2386](https://github.com/securo-finance/securo/pull/2386) | `b94326a5` | 🟢 Limpo | ⬜ |
| drop the em dash from the sync timeout and stale asset target messages | i18n | [#2427](https://github.com/securo-finance/securo/pull/2427) | `30824d03` | 🟡 Leve | ⬜ |
| round a same-currency stamp like the amount column | fx | [#2463](https://github.com/securo-finance/securo/pull/2463) | `50ed1373` | 🟢 Limpo | ⬜ |
| pluralize the bill due and overdue day counts | i18n | [#2538](https://github.com/securo-finance/securo/pull/2538) | `4a3a5256` | 🟢 Limpo | ⬜ |
| write a signed debit with the minus sign | format | [#2547](https://github.com/securo-finance/securo/pull/2547) | `c4fd0efa` | 🟡 Leve | ⬜ |
| skip the rate warning for a zero-balance account without a rate | fx | [#2566](https://github.com/securo-finance/securo/pull/2566) | `f90c008e` | 🟡 Leve | ⬜ |
| refuse an amount whose thousands groups are misplaced | format | [#2552](https://github.com/securo-finance/securo/pull/2552) | `1bfb7348` | 🟡 Leve | ⬜ |
| store a rate fetched mid-write with the write's own commit | fx | [#2551](https://github.com/securo-finance/securo/pull/2551) | `48455c06` | 🟡 Leve | ⬜ |
| write percents in the reader's number format everywhere | format | [#2620](https://github.com/securo-finance/securo/pull/2620) | `529bdf60` | 🔴 Pesado | ⬜ |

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
| let the sign decide the direction of card entries | pluggy | [#2333](https://github.com/securo-finance/securo/pull/2333) | `6de3d913` | 🟢 Limpo | ✅ lote 6 |
| stop filing Pix payments and card purchases as transfers, and keep installed rule packs up to date | - | [#2375](https://github.com/securo-finance/securo/pull/2375) | `4d01c23a` | 🟠 Médio | ✅ lote 6 |
| keep accounts and history when a plugin's bank is disconnected | plugins | [#2389](https://github.com/securo-finance/securo/pull/2389) | `e7bbe27d` | 🟢 Limpo | ⬜ |
| read the payee from operationTypeAdditionalInfo | pluggy | [#2369](https://github.com/securo-finance/securo/pull/2369) | `df040fa3` | 🟢 Limpo | ✅ lote 6 |
| deduplicate joint accounts across bank connections | connections | [#1933](https://github.com/securo-finance/securo/pull/1933) | `9c14709e` | 🟠 Médio | ⬜ |
| keep a card's own-currency bill when a foreign one sits beside it | pluggy | [#2404](https://github.com/securo-finance/securo/pull/2404) | `88ca4e8b` | 🟡 Leve | ✅ lote 6 |
| name XLSX in the upload texts and the spreadsheet panel | import | [#2464](https://github.com/securo-finance/securo/pull/2464) | `a8ec57f9` | 🟠 Médio | ✅ lote 12 |
| let a native app ask Pluggy to return after a bank's page | connections | [#2476](https://github.com/securo-finance/securo/pull/2476) | `98332fb8` | 🟠 Médio | ⬜ |
| settle a card hold that carries its authorisation stamp | sync | [#2468](https://github.com/securo-finance/securo/pull/2468) | `0c6031a2` | 🟡 Leve | ⬜ |
| fold Enable Banking entries a bank rewords or settles under another text | sync | [#2471](https://github.com/securo-finance/securo/pull/2471) | `60d28510` | 🟡 Leve | ⬜ |
| read Crédito/Débito, C/D and Receita/Despesa in a CSV type column | import | [#2514](https://github.com/securo-finance/securo/pull/2514) | `4e1db851` | 🟡 Leve | ⬜ |
| retry a sync that finds its connection busy | plugins | [#2512](https://github.com/securo-finance/securo/pull/2512) | `50e1fcc9` | 🟠 Médio | ⬜ |
| deduct an auto-invested balance spread over several holdings | connections | [#2525](https://github.com/securo-finance/securo/pull/2525) | `525e630f` | 🟢 Limpo | ⬜ |
| read Saída/Expense and Entrada/Income in the type column for unsigned amounts | import | [#2541](https://github.com/securo-finance/securo/pull/2541) | `8abadcda` | 🟡 Leve | ⬜ |
| drop U+0000 from statement files before the preview | import | [#2565](https://github.com/securo-finance/securo/pull/2565) | `9cb443ca` | 🟡 Leve | ⬜ |
| show a time-only XLSX cell as its time and fit the failed rows on a phone | import | [#2567](https://github.com/securo-finance/securo/pull/2567) | `cce81488` | 🟡 Leve | ✅ lote 12 |
| drop a scheduled payment the bank paid under a new id | sync | [#2556](https://github.com/securo-finance/securo/pull/2556) | `87978fc8` | 🟡 Leve | ✅ lote 6 |
| read trade costs by size and leave out BTG's net cash | pluggy | [#2585](https://github.com/securo-finance/securo/pull/2585) | `4643a2b1` | 🟡 Leve | ⬜ |
| link a resynced row an older parser left without a payee | sync | [#2413](https://github.com/securo-finance/securo/pull/2413) | `a5aa66c6` | 🟠 Médio | ⬜ |
| drop reserved securo_* keys from plugin transaction raw_data | plugins | [#2580](https://github.com/securo-finance/securo/pull/2580) | `c77d6e2b` | 🟢 Limpo | ⬜ |
| tell when Pluggy left transactions or card data out | sync | [#2486](https://github.com/securo-finance/securo/pull/2486) | `4931775e` | 🟠 Médio | ✅ lote 6 |
| calculate remaining amounts in budget comparisons | mcp | [#2652](https://github.com/securo-finance/securo/pull/2652) | `0b50201c` | 🟡 Leve | ⬜ |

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
| keep one-off requests out of memory and skip the KB after web answers | agents | [#2295](https://github.com/securo-finance/securo/pull/2295) | `0f37f2b7` | 🟡 Leve | ⬜ |
| open the bank picker from Connect my bank on first run | onboarding | [#2310](https://github.com/securo-finance/securo/pull/2310) | `bfefbcbd` | 🔴 Pesado | ⬜ |
| show the card for transaction and payee proposals | chat | [#2397](https://github.com/securo-finance/securo/pull/2397) | `380c0ab7` | 🟠 Médio | ⬜ |
| reply in the account's language with every agent, not only the managed one | agents | [#2396](https://github.com/securo-finance/securo/pull/2396) | `130b8254` | 🟠 Médio | ⬜ |
| read text from content parts in OpenAI-compatible streams | agents | [#2430](https://github.com/securo-finance/securo/pull/2430) | `e87b0393` | 🟢 Limpo | ⬜ |
| send chat messages over plain http without crypto.randomUUID | agents | [#2586](https://github.com/securo-finance/securo/pull/2586) | `d40a0001` | 🟠 Médio | ⬜ |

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
| hide percentages and ratios in privacy mode | privacy | [#2358](https://github.com/securo-finance/securo/pull/2358) | `4fb3ccdb` | 🟡 Leve | ✅ lote 7 |
| keep Save on screen in the product dialog on mobile | products | [#2485](https://github.com/securo-finance/securo/pull/2485) | `a8bac623` | 🟢 Limpo | ⬜ |
| restore the light border on shared controls | ui | [#2509](https://github.com/securo-finance/securo/pull/2509) | `4de37e5f` | 🔴 Pesado | ⬜ |
| keep recurring invoice dialogs and their selects on screen on mobile | invoices | [#2515](https://github.com/securo-finance/securo/pull/2515) | `1dfbcb69` | 🟢 Limpo | ⬜ |
| cap the edit recurring invoice dialog's height and scroll its body | invoices | [#2516](https://github.com/securo-finance/securo/pull/2516) | `8b2ac45c` | 🟡 Leve | ⬜ |
| answer an unsaved setting with a null value, not 404 | admin | [#2531](https://github.com/securo-finance/securo/pull/2531) | `07e4a35a` | 🟡 Leve | ⬜ |
| hide goal progress and asset returns in privacy mode | privacy | [#2368](https://github.com/securo-finance/securo/pull/2368) | `df2dbfa2` | 🟡 Leve | ✅ lote 7 |
| read a price typed with a decimal comma | products | [#2546](https://github.com/securo-finance/securo/pull/2546) | `7186f5b3` | 🟢 Limpo | ⬜ |
| credit a settlement in a group workspace the receiver manages | groups | [#2564](https://github.com/securo-finance/securo/pull/2564) | `930e9250` | 🟡 Leve | ⬜ |
| let the person being paid pick the account the settlement credit lands on | groups | [#2559](https://github.com/securo-finance/securo/pull/2559) | `d5b0faac` | 🟢 Limpo | ⬜ |
| let the receiver link their credit to a settlement someone else recorded | groups | [#2569](https://github.com/securo-finance/securo/pull/2569) | `e37d40b1` | 🟡 Leve | ⬜ |
| give the phone header buttons 44 px touch targets | layout | [#2587](https://github.com/securo-finance/securo/pull/2587) | `405a4a9d` | 🟡 Leve | ⬜ |
| read the typed total in the reader's notation | invoices | [#2590](https://github.com/securo-finance/securo/pull/2590) | `b46740de` | 🟢 Limpo | ⬜ |
| read line amounts in the reader's notation | invoices | [#2593](https://github.com/securo-finance/securo/pull/2593) | `3941b31f` | 🟡 Leve | ⬜ |
| read installment, deduction and settle amounts in the reader's notation | invoices | [#2595](https://github.com/securo-finance/securo/pull/2595) | `5e19ec1d` | 🔴 Pesado | ⬜ |
| give the amount field room on a phone | invoices | [#2599](https://github.com/securo-finance/securo/pull/2599) | `96413231` | 🟠 Médio | ⬜ |
| replace python-jose with PyJWT | auth | [#2502](https://github.com/securo-finance/securo/pull/2502) | `a37a1896` | 🟡 Leve | ✅ lote 6 |
| read every table from one snapshot | backup | [#2622](https://github.com/securo-finance/securo/pull/2622) | `5dbd8aa8` | 🟢 Limpo | ✅ lote 6 |
| keep tooltips 8px inside the window edge | ui | [#2625](https://github.com/securo-finance/securo/pull/2625) | `a03ac4b3` | 🟢 Limpo | ⬜ |
| keep a settle-up amount to cents and list a stored 0.00 | groups | [#2640](https://github.com/securo-finance/securo/pull/2640) | `3907f300` | 🟢 Limpo | ⬜ |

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
| retry the PostgreSQL test teardown on a deadlock with autovacuum | tests | [#2367](https://github.com/securo-finance/securo/pull/2367) | `cefd07c1` | 🟡 Leve | ⬜ |
| update backend (non-major) | deps | [#2320](https://github.com/securo-finance/securo/pull/2320) | `014c6263` | 🟡 Leve | ⬜ |
| analyze only the test's schema in the shared-rows plan test | tests | [#2419](https://github.com/securo-finance/securo/pull/2419) | `97c75216` | 🟡 Leve | ⬜ |
| rank duplicate connected accounts in 168 instead of stopping the upgrade | migrations | [#2426](https://github.com/securo-finance/securo/pull/2426) | `4fd4101d` | 🟡 Leve | ⬜ |
| make nginx proxy host and port configurable for PaaS deployments | frontend | [#421](https://github.com/securo-finance/securo/pull/421) | `98e6946d` | 🟢 Limpo | ⬜ |
| group the credit-only categories once in 169 | migrations | [#2474](https://github.com/securo-finance/securo/pull/2474) | `b0af80ac` | 🟡 Leve | ✅ lote 9 |
| update dependency pdfjs-dist to v6 [security] | deps | [#2497](https://github.com/securo-finance/securo/pull/2497) | `4a184778` | 🟡 Leve | ✅ lote 6 |
| update dependency cryptography to v50 [security] | deps | [#2496](https://github.com/securo-finance/securo/pull/2496) | `73e96345` | 🟢 Limpo | ✅ lote 6 |
| refuse text holding U+0000 before it reaches the database | api | [#2544](https://github.com/securo-finance/securo/pull/2544) | `dfaff4c3` | 🟢 Limpo | ⬜ |
| perf: read the transaction scope through the workspace index | search | [#2610](https://github.com/securo-finance/securo/pull/2610) | `447e2942` | 🟢 Limpo | ⬜ |
| repair main after concurrent merges (duplicate 172 migrations, unread route) | - | [#2659](https://github.com/securo-finance/securo/pull/2659) | `b258d71e` | 🟠 Médio | ⬜ |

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
| chore(deps): update dependency helm to v4.3.3 | [#2315](https://github.com/securo-finance/securo/pull/2315) | `b2b83a19` | ⚪ Ignorar | ⬜ |
| test(pluggy): date the pending card rows on the app's day | [#2390](https://github.com/securo-finance/securo/pull/2390) | `58c6a2ec` | 🟡 Leve | ⬜ |
| docs: lead the README with order and peace of mind, link the Android app | [#2402](https://github.com/securo-finance/securo/pull/2402) | `b68c0384` | 🟢 Limpo | ⬜ |
| chore(deps): update frontend (non-major) | [#2316](https://github.com/securo-finance/securo/pull/2316) | `b0e90a48` | 🟡 Leve | ⬜ |
| chore: release v0.26.0 | [#2429](https://github.com/securo-finance/securo/pull/2429) | `d78255a2` | ⚪ Ignorar | ⬜ |
| docs(pluggy): document the native app return addresses and expose them in Helm | [#2478](https://github.com/securo-finance/securo/pull/2478) | `c609016a` | 🟠 Médio | ⬜ |
| chore(deps): update backend (non-major) | [#2458](https://github.com/securo-finance/securo/pull/2458) | `5aaa1d46` | 🟡 Leve | ⬜ |
| chore(deps): update dependency astral-sh/uv to v0.13.15 | [#2459](https://github.com/securo-finance/securo/pull/2459) | `614e6b8c` | 🟡 Leve | ⬜ |
| chore: release v0.27.0 | [#2501](https://github.com/securo-finance/securo/pull/2501) | `ac879f6d` | ⚪ Ignorar | ⬜ |
| chore(deps): update dependency soupsieve to v4 [security] | [#2495](https://github.com/securo-finance/securo/pull/2495) | `090a9149` | 🟡 Leve | ✅ lote 7 |
| test(migrations): fail when two migrations share a revision id | [#2462](https://github.com/securo-finance/securo/pull/2462) | `52cf5673` | 🟢 Limpo | ⬜ |
| test(credit-cards): pin the bill on the card's close day | [#2524](https://github.com/securo-finance/securo/pull/2524) | `e13c1ba5` | 🟢 Limpo | ⬜ |
| test(assets): cover minor-unit quotes in the price history fill | [#2600](https://github.com/securo-finance/securo/pull/2600) | `2b4754c3` | 🟡 Leve | ⬜ |
| chore(deps): refresh lockfiles to clear Dependabot alerts | [#2641](https://github.com/securo-finance/securo/pull/2641) | `bd614a66` | 🟠 Médio | ✅ lote 7 |
| chore: release v0.28.0 | [#2642](https://github.com/securo-finance/securo/pull/2642) | `2b507b7f` | ⚪ Ignorar | ⬜ |
| docs: add store badges to the README | [#2671](https://github.com/securo-finance/securo/pull/2671) | `f0e411dd` | 🟡 Leve | ⬜ |
