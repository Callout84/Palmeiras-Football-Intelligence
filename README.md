# Palmeiras Football Intelligence
**Emerald Intelligence v1.0 RC2 · Candidata a portfólio · sem dados**

Estudo independente de Hewerson Francelino, estudante iniciante de Data Science na Alura em transição de carreira. A IA apoiou o aprendizado, a revisão de código e a organização de testes. Sem vínculo com o clube.

> O Palmeiras Football Intelligence é um projeto independente, desenvolvido para fins educacionais, de pesquisa e aprendizado em Data Science, sem vínculo institucional, comercial ou profissional com a Sociedade Esportiva Palmeiras.

## Problema
Como a regularidade defensiva varia ao longo dos anos? Para avaliar uma mudança, compare partidas observadas, mando e adversários antes de interpretar o resultado.

## Arquitetura
O painel HTML usa Plotly para explorar padrões temporais. O Flask fornece a interface e duas rotas de leitura local. O notebook didático Emerald_Intelligence.ipynb usa arquivos da pasta extraída. O notebook histórico Palmeiras_Football_Intelligence.ipynb permanece no Drive privado.

## Métricas
Acompanhe gols sofridos por jogo, frequência de partidas sem sofrer gols e pontos sobre o máximo possível. Compare anos civis com cobertura equivalente. Ano civil e temporada podem divergir. Uma base anterior nula ou igual a zero impede calcular a variação relativa. Previsões experimentais.

## Execução
O pacote contém o modelo HTML sem a biblioteca de terceiros. Prepare o painel uma vez com os comandos abaixo. A última linha gera index.html com Plotly instalado localmente. Esse arquivo gerado fica fora do Git. Execute em uma pasta recém-extraída.

No CMD do Windows, na raiz extraída, use Python 3.11 ou 3.12.

~~~bat
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -c "from pathlib import Path; from plotly.offline import get_plotlyjs; p=Path('index.html'); p.write_text(Path('painel.template.html').read_text(encoding='utf-8').replace('/* PLOTLY_LOCAL */',get_plotlyjs()),encoding='utf-8')"
~~~

Abra index.html offline e selecione um JSON autorizado de até 20 MiB. Consulte DATA_DICTIONARY.md. Para a API ou o notebook, coloque dados.json ao lado de api.py. Sem esse arquivo, a API de dados retorna 503 e a interface permite importação. Dados de partidas isolados não permitem interpretar módulos de eventos, finanças ou modelos.

Para testar e servir localmente, execute

~~~bat
python -m unittest -v test_api
python api.py
~~~

Acesse http://127.0.0.1:5000 e encerre com Ctrl+C. Para o notebook, use Jupyter no mesmo ambiente e abra o arquivo na raiz. Limpe saídas antes de versionar.

## Documentação
- [Arquitetura](ARCHITECTURE.md) e [campos](DATA_DICTIONARY.md)
- [Fontes](SOURCES.md), [governança](DATA_GOVERNANCE.md) e [licenças](LICENCAS.md)
- [Modelos](MODEL_EVALUATION.md), [testes](TESTS.md) e [limites](HOMOLOGACAO.md)
- [Desenvolvimento assistido por IA](AI_DEVELOPMENT_LOG.md)

O manifesto SHA256SUMS.txt corresponde à extração original, antes de qualquer instalação. Não publique a pasta de trabalho com arquivos locais.
