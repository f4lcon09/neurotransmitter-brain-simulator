# Protótipo: forma do cérebro e modo "parte individual"

Rodada visual em que o Vinicios escolheu **uma pessoa, tecido, solta** (30/12/2026). Fica como registro; a versão final está em `brain_executor/site` e no `docs/handoff/022`.

**Ver:** `python -m brain_executor site`, copiar estes arquivos para `output/prototipo` e servir a pasta `output`. As malhas (`media.bin.gz`, `pessoa.bin.gz`) saem de `montar.py` e não vão para o git.

## O que medimos (área da superfície externa, por hemisfério)
| superfície | triângulos | área |
| --- | --- | --- |
| fsaverage5, a de hoje | 20.480 | 764 cm² |
| fsaverage6 | 81.920 | 775 cm² |
| fsaverage completa | 327.680 | 764 cm² |
| cinco pessoas do ds000114 | cerca de 207 mil a 281 mil | 889 a 1.168 cm² |

A média não ganha dobras com mais resolução. Dobras novas só aparecem na superfície de uma pessoa.

## Fontes
- **fsaverage** (média): TemplateFlow, licença da FreeSurfer. Permite redistribuir e adaptar, desde que o texto da licença acompanhe os arquivos e a modificação seja declarada.
- **Uma pessoa:** ds000114, sub-04, do [OpenNeuro](https://doi.org/10.18112/openneuro.ds000114.v1.0.2). Os dados originais são CC0. As superfícies prontas têm o campo de licença vazio, mas o repositório que as reúne declara CC0 "salvo indicação contrária".
- **Regiões:** Schaefer 100, 7 redes, nos arquivos fsaverage6 do CBIG, no mesmo commit que o projeto já usa. Na pessoa, passam pelo alinhamento `sphere.reg` da FreeSurfer; não foram desenhadas à mão. A borda suave muda cerca de 0,5% dos pontos.

## Limites
A forma de uma pessoa é só desenho: a simulação continua com um valor por região e parâmetros de grupo. A espessura da peça vem das superfícies externa e interna do córtex. Se esta forma for escolhida, a página precisa dizer que é o cérebro de um voluntário anônimo, e não uma média.
