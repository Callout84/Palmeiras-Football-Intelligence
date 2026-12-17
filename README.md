![Palmeiras Football Intelligence — Emerald Intelligence v1.0 RC2, estudo de Hewerson Francelino](assets/cover/emerald.svg)

# Palmeiras Football Intelligence

**Por que o Palmeiras somou 13 pontos a menos no segundo turno se marcou apenas um gol a menos?** Em 2026, o clube terminou o Brasileirão em 2º lugar, com 75 pontos e saldo de +35. A diferença entre os turnos convida a olhar a distribuição dos placares e os jogos decididos por um gol.

Projeto independente de **Hewerson Francelino**, estudante de Data Science na Alura. O painel reúne desempenho esportivo, elenco e finanças. Os filtros permitem explorar 114 partidas de três edições da Série A. O estudo de previsão pré-jogo permanece experimental.

[![Acessar Dashboard Interativo](assets/cover/acessar.svg)](https://callout84.github.io/Palmeiras-Football-Intelligence/)

**Navegação** · [Tecnologias](#tecnologias) · [Problema](#problema-de-negócio) · [Demonstração](#demonstração-interativa) · [Galeria](#galeria-de-dashboards) · [Indicadores](#principais-indicadores) · [Arquitetura](#arquitetura) · [Modelos](#machine-learning-experimental) · [Execução](#execução) · [Limitações](#limitações-e-pontos-de-atenção) · [Autor](#sobre-o-autor)

## Tecnologias

![Python, pandas, Plotly, scikit-learn, Flask, JavaScript e Google Colab](assets/cover/stack.svg)

| Etapa | Ferramentas e aplicação |
|---|---|
| Preparação | Python, pandas, Colab e Parquet para organizar partidas e preservar etapas da análise |
| Experimentação | scikit-learn para avaliar probabilidades pré-jogo com cortes temporais |
| Entrega | HTML, CSS, JavaScript e Plotly no GitHub Pages. Flask e unittest para a API local |

## Problema de negócio

Uma comissão técnica quer saber se a perda de pontos se concentra fora de casa e se houve mudança no ataque ou na defesa. O total da temporada esconde diferenças de contexto. Comparar períodos com o mesmo número de partidas e separar os mandos ajuda a orientar a revisão dos jogos.

### Objetivos analíticos

- Comparar pontos, gols e partidas sem sofrer gol em janelas equivalentes.
- Localizar mudanças de desempenho com médias móveis de 5, 10 e 20 partidas.
- Avaliar, no estudo experimental, se o histórico recente melhora a previsão de uma partida sem sofrer gol.

## Demonstração interativa

[Explorar o painel publicado](https://callout84.github.io/Palmeiras-Football-Intelligence/) · [Examinar o HTML](index.html) · [Consultar as fontes](SOURCES.md)

1. Abra **Performance** com a temporada **2026** e compare o aproveitamento como mandante e visitante. São 19 partidas em cada grupo.
2. Em **Ataque** e **Defesa**, gire o gráfico 3D ou escolha 2D para comparar os valores. Use as médias móveis de 5, 10 e 20 jogos para observar a regularidade.
3. Entre em **Elenco** para alternar entre os profissionais de 2026 e os inscritos no Mundial de 2025. Em **Financeiro**, compare o realizado com o orçamento de janeiro a outubro de 2026. **Transferências** separa estimativas de imprensa dos registros contábeis do arquivo de 2024.

O painel carrega Plotly pela internet. A opção **Importar um JSON local** aceita um arquivo autorizado de até 20 MiB no [formato documentado](DATA_DICTIONARY.md). A leitura ocorre no navegador. A demonstração funciona sem servidor Flask.

## Galeria de dashboards

**Arquivo visual • 2019 e 2020.** As figuras abaixo documentam a primeira comparação do projeto. Para explorar os gráficos de 2026, abra o painel acima.

### Visão executiva por temporada

![Em 38 partidas por edição, os pontos passaram de 74 para 58, os gols marcados de 61 para 51, os sofridos de 32 para 37 e os jogos sem sofrer gol de 15 para 12.](assets/dashboards/executivo.svg)

Os cartões mostram o tamanho da mudança e a direção de cada indicador. O aumento de gols sofridos é um ponto de atenção.

### Desempenho por mando

![Pontos como mandante caíram de 43 para 35. Como visitante, de 31 para 23. Cada barra representa 19 partidas.](assets/dashboards/mando.svg)

A escala comum permite comparar os dois mandos. A mesma queda absoluta pesa mais sobre a pontuação fora de casa.

### Evolução ofensiva e defensiva

![Médias móveis de gols marcados e sofridos a cada dez partidas, em ordem cronológica nas temporadas de 2019 e 2020.](assets/charts/evolucao.svg)

Cada ponto resume dez jogos consecutivos. A janela atravessa a mudança de temporada e não preenche os nove primeiros jogos com zeros.

## Principais indicadores


### Brasileirão 2026

| Indicador | 1º turno | 2º turno | Variação | Total |
|---|---:|---:|---:|---:|
| Partidas | 19 | 19 | 0% | 38 |
| Pontos | 44 | 31 | −29,5% | 75 |
| Gols marcados | 33 | 32 | −3,0% | 65 |
| Gols sofridos | 14 | 16 | +14,3% | 30 |
| Jogos sem sofrer gol | 7 | 9 | +28,6% | 16 |

**Ponto de atenção.** No segundo turno, o Palmeiras passou mais jogos sem sofrer gols, mas sofreu 16 nos outros dez jogos. A média nesses jogos subiu de 1,17 para 1,60. Essa concentração merece investigação antes de atribuir a queda nos pontos à defesa.

Fonte dos cálculos — [placares e classificação do clube](https://palmeiras.com.br/classificacao/brasileiro/). Cada turno compreende 19 rodadas da competição.

### Comparação histórica • 2019 e 2020
| Indicador | Série A 2019 | Série A 2020 | Variação |
|---|---:|---:|---:|
| Partidas | 38 | 38 | 0% |
| Pontos | 74 | 58 | −21,62% |
| Aproveitamento | 64,91% | 50,88% | −14,04 p.p. |
| Pontos em casa | 43 | 35 | −18,60% |
| Pontos fora | 31 | 23 | −25,81% |
| Gols marcados | 61 | 51 | −16,39% |
| Gols sofridos | 32 | 37 | +15,63% |
| Jogos sem sofrer gol | 15 de 38 (39,47%) | 12 de 38 (31,58%) | −7,89 p.p. |

Variações calculadas antes do arredondamento. Aproveitamento é a razão entre os pontos conquistados e os 114 possíveis por temporada. **p.p.** indica pontos percentuais.

**Leitura para decisão.** O saldo de gols caiu de +29 para +14. Dos 15 gols de diferença, dez vieram da redução dos gols marcados e cinco do aumento dos sofridos. Uma revisão focada apenas na defesa deixaria de examinar a maior parcela da mudança no saldo. Essa decomposição não explica, por si só, a perda de pontos.

## Arquitetura

![Fluxo público de OpenFootball até o painel estático e fluxo local de JSON autorizado até a API Flask e o notebook.](assets/architecture/fluxo.svg)

A [arquitetura](ARCHITECTURE.md) oferece dois caminhos. A página pública já contém os placares e os indicadores calculados. O diagrama representa o fluxo histórico de 2019 e 2020. No computador do usuário, a API lê um arquivo independente. Os dados privados do estudo permanecem fora do repositório.

## Engenharia e tratamento de dados

Para 2026, organizei os placares publicados pelo clube por rodada, data, adversário e mando. O identificador local combina temporada e rodada. Gols e pontos seguem a perspectiva do Palmeiras. Os jogos de 2019 e 2020 vêm do OpenFootball. As lacunas entre edições permanecem sem preenchimento.

O [validador Python](api.py) confere IDs, datas, mando, placares, pontos e vínculos de eventos. O [notebook didático](Emerald_Intelligence.ipynb) mostra como agrupar jogos por ano civil e calcular a média de gols sofridos.

## Análise exploratória de dados

**Por que aparecem jogos de 2021?** Das 38 partidas da edição de 2020, 26 ocorreram em 2020 e 12 em 2021. Filtrar apenas o ano civil de 2020 devolve 44 pontos e deixa outros 14 fora da conta. Para comparar campanhas completas, use a temporada.

## Inteligência esportiva e defensiva

| Pergunta para investigar | Cruzamento sugerido |
|---|---|
| Contra quais adversários houve perda de pontos? | Adversário × mando × temporada, restringindo a rivais presentes nas duas edições |
| A queda ofensiva foi persistente? | Gols marcados × janelas de 5 e 20 partidas |
| A defesa passou a sofrer gols com mais frequência? | Jogos sem sofrer gol × distribuição de gols sofridos × mando |

Os placares permitem comparar resultados. Para interpretar esquema tático, posse ou contribuição individual são necessários registros adicionais. A demonstração pública omite essas telas quando a base de exemplo não as sustenta.

## Machine Learning experimental

O estudo original estimou a probabilidade de o Palmeiras terminar uma partida sem sofrer gols. A avaliação usou seis cortes anuais de 2019 a 2024, com treino anterior ao período testado. Cada método avaliou os mesmos 228 jogos. As 912 probabilidades não são 912 partidas independentes.

| Método | Brier Score | Log Loss |
|---|---:|---:|
| Referência histórica por mando | 0,25244 | 0,70352 |
| Regressão logística | 0,24461 | 0,68704 |
| Random Forest | 0,24538 | 0,68629 |
| Gradient Boosting | 0,24572 | 0,68828 |

Valores menores indicam menor erro. A regressão logística obteve o menor Brier e a Random Forest a menor Log Loss. As diferenças e o número de períodos não sustentam uma escolha definitiva para produção. Estes são resultados agregados da avaliação anterior da RC2. A amostra pública de 76 jogos não reproduz esse experimento. [Método e limites](MODEL_EVALUATION.md).

## Frontend e backend

O [painel estático](index.html) filtra as partidas no navegador. O [modelo HTML](painel.template.html) permite preparar uma cópia local com Plotly incorporado. A [API Flask](api.py) atende em 127.0.0.1 e expõe `GET /`, `GET /api/v1/dados` e `GET /api/v1/partidas`. A última rota aceita ano civil e mando.

## Desenvolvimento e automação com IA

Um problema concreto foi comparar exercícios financeiros e séries esportivas com coberturas diferentes. A revisão assistida identificou uma tentativa de acessar um ano ausente na série esportiva. A correção preservou a lacuna. O [registro de desenvolvimento](AI_DEVELOPMENT_LOG.md) descreve as decisões e a participação do autor.

## Qualidade, validação e governança

- **Painel de 2026** — conferência das 38 rodadas, 19 por mando, 21 vitórias, 12 empates e 5 derrotas. O total confere com a classificação do clube. Os testes locais verificaram filtros e cálculos. O arquivo de 2019 e 2020 contém outras 76 partidas.
- **Homologação anterior da RC2** — 47 arquivos Parquet verificados e cinco testes Flask por distribuição. O [roteiro de testes](TESTS.md) identifica as verificações locais.
- **Rastreabilidade** — [fontes](SOURCES.md), [governança](DATA_GOVERNANCE.md), [licenças](LICENCAS.md) e [manifesto](SHA256SUMS.txt).

## Estrutura do repositório

| Componente | Finalidade |
|---|---|
| [index.html](index.html) e [assets](assets/) | Demonstração estática e galeria |
| [painel.template.html](painel.template.html) | Interface para dados locais |
| [api.py](api.py) e [test_api.py](test_api.py) | Serviço local e testes de contrato |
| [Emerald_Intelligence.ipynb](Emerald_Intelligence.ipynb) | Exercício reproduzível com uma base autorizada |
| [requirements.txt](requirements.txt) e [.gitignore](.gitignore) | Dependências e exclusão de arquivos locais |
| [Histórico](CHANGELOG.md) e [homologação](HOMOLOGACAO.md) | Evolução da RC2 e limites dos testes |

## Execução

**Para conhecer o projeto**, abra o [dashboard](https://callout84.github.io/Palmeiras-Football-Intelligence/). Não é preciso baixar uma base.

**Para testar o Flask**, use o CMD do Windows na raiz de uma cópia do repositório.

~~~bat
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m unittest -v test_api
python api.py
~~~

Abra `http://127.0.0.1:5000`. O HTML publicado mostra a demonstração estática mesmo quando servido pelo Flask. Para testar as rotas de dados, forneça `dados.json` autorizado ao lado de `api.py`. Sem ele, as rotas de dados retornam 503. Encerre com Ctrl+C.

<details>
<summary>Gerar a versão local sem CDN e usar o notebook</summary>

Em uma **cópia de trabalho separada**, rode o comando abaixo após instalar as dependências. Ele grava um novo painel dentro de uma pasta local e mantém o HTML público intacto.

~~~bat
python -c "from pathlib import Path; from plotly.offline import get_plotlyjs; p=Path('.venv/painel-local.html'); p.write_text(Path('painel.template.html').read_text(encoding='utf-8').replace('/* PLOTLY_LOCAL */',get_plotlyjs()),encoding='utf-8')"
~~~

Abra `.venv/painel-local.html` diretamente e selecione o JSON. Para o notebook, abra Jupyter na raiz do projeto com o mesmo ambiente e execute as células com a base autorizada. Mantenha saídas e arquivos de trabalho fora dos commits.

</details>

## Limitações e pontos de atenção

- O painel cobre a Série A de 2019, 2020 e 2026. Os dados são uma fotografia de 17/12/2026, sem atualização automática. O balancete até outubro é parcial e não auditado. As cinco operações citadas pelo ge não formam um total anual. O estádio do banner é uma ilustração gerada por IA.
- Uma associação entre tática e resultado não demonstra causalidade. Ausência de observação não equivale a zero.
- A reprodução histórica usou arquivos congelados. A coleta remota integral não foi repetida.
- Testes automatizados de acessibilidade não substituem a avaliação com leitores de tela e dispositivos físicos. A versão online depende do acesso à CDN do Plotly.
- Os registros restritos, os checkpoints e as imagens derivadas dessas bases permanecem privados.

## Sobre o autor

### Hewerson Francelino — Estudante de Data Science na Alura

Sou estudante iniciante de Data Science na Alura, em transição de carreira e em busca da minha primeira oportunidade profissional na área de dados.

Atualmente, não possuo formação superior nem experiência profissional na área de Data Science. Estou construindo minha formação técnica por meio de cursos, estudos independentes, experimentação e desenvolvimento de projetos práticos.

Tenho grande interesse em aprender, estudar e evoluir continuamente, buscando compreender não apenas as ferramentas, mas também os problemas que podem ser resolvidos por meio dos dados.

### Desenvolvimento e automação com inteligência artificial

O Palmeiras Football Intelligence foi desenvolvido utilizando uma abordagem de desenvolvimento e automação assistida por inteligência artificial, com o apoio do ChatGPT e do Codex.

Utilizei a inteligência artificial como ferramenta de apoio em diferentes etapas do projeto:

- Planejamento e organização da arquitetura.
- Desenvolvimento e automação de processos.
- Engenharia e tratamento de dados.
- Desenvolvimento frontend e backend.
- Análise exploratória e visualização de dados.
- Experimentação com Machine Learning.
- Revisão de código, testes e documentação.
- Identificação de erros e oportunidades de melhoria.

Parte significativa da implementação técnica foi realizada com assistência de IA, sob minha orientação, acompanhamento e definição dos objetivos do projeto.

Reconheço que ainda tenho muito a aprender. Este projeto representa uma etapa da minha evolução como estudante, e não uma declaração de domínio avançado de todas as tecnologias utilizadas.

Estou aberto a feedbacks, orientações, desafios e oportunidades que contribuam para meu crescimento profissional.

### Objetivos profissionais

- Analista de Dados Júnior.
- Analista de Business Intelligence Júnior.
- Cientista de Dados Júnior.

Acredito que a curiosidade, a dedicação, a capacidade de aprender e o uso responsável da tecnologia são fundamentais para minha evolução profissional.

## Declaração de independência

> O Palmeiras Football Intelligence é um projeto independente, desenvolvido para fins educacionais, de pesquisa e aprendizado em Data Science, sem vínculo institucional, comercial ou profissional com a Sociedade Esportiva Palmeiras.
