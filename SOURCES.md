# Fontes do estudo de origem
| Origem | Aplicação | Limite |
|---|---|---|
| [OpenFootball](https://github.com/openfootball/football.json) | Conferência de partidas | A dedicação CC0 registrada no acervo vale para o material abrangido. |
| [Brasileirão Dataset](https://github.com/adaoduque/Brasileirao_Dataset) | Partidas, eventos e estatísticas | Repositório compatível com o arquivo estudado. URL original de coleta não comprovada. Redistribuição pendente. |
| [Palmeiras](https://www.palmeiras.com.br/) | Relatórios financeiros, comissão e estádio | Consulta a documentos oficiais. Permissão de redistribuição não confirmada. |

A edição pública inclui apenas o recorte OpenFootball descrito abaixo. Os relatórios e as demais bases permanecem privados. Registre data de coleta, unidade monetária, exercício, granularidade, cobertura e licença de qualquer base própria. As referências específicas permanecem no acervo privado.

## Demonstração no GitHub Pages

O [painel](index.html) e as figuras da galeria usam os placares finais das edições [2019](https://github.com/openfootball/football.json/blob/master/2019/br.1.json) e [2020](https://github.com/openfootball/football.json/blob/master/2020/br.1.json) do arquivo OpenFootball já preservado no estudo. A [dedicação CC0](https://creativecommons.org/publicdomain/zero/1.0/) acompanha o arquivo de origem. Links para a branch de origem podem mudar.

Selecionamos as partidas com Palmeiras em team1 ou team2, orientamos score.ft pela perspectiva do clube e ordenamos pela data. A temporada vem da pasta da edição. O ID é local, formado por temporada × 1000 mais posição da partida no arquivo, iniciando em 1. As imagens comparam edições de 38 jogos. O gráfico móvel ordena os 76 jogos por data e usa janelas completas de dez partidas.

O experimento de ML tem outra cobertura. O README apresenta apenas as métricas agregadas já calculadas na RC2, sem arquivos de treinamento ou previsões individuais.

