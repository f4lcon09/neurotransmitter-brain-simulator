# 001: análise antes de programar

Registrado em 30/12/2026 09:47. **Situação:** as três recomendações foram aprovadas pelo Vinicios em 30/12/2026 (registro às 11:19). Na data da análise, nenhum código do projeto havia sido escrito.

**Papel do Vinicios:** pediu a análise da tarefa 001 e das três dúvidas, sem programar; depois de ler, aprovou as três recomendações e autorizou programar a v0.
**O que a IA fez (Claude Code):** leu o texto integral do artigo-base (exceto os arquivos suplementares), leu o código dos autores e do atlas, fez cálculos de rascunho descartados e recomendou.

## Recomendações

| Dúvida | Recomendação | Motivo |
| --- | --- | --- |
| Mapa de conexões | Schaefer de 100 regiões, do repositório do Hansen | Conexões e receptores já vêm nas mesmas 100 regiões; nada precisa ser convertido |
| Linguagem | Só Python na v0 | 660 s de sinal levariam cerca de 35 s no computador do Vinicios (extrapolado de 10 s). A demo fica para a tarefa 002 |
| Sexo e idade | Fora da v0: só o cérebro típico | Não achei fonte que converta diferença de receptor em valor de parâmetro; qualquer escala seria inventada |

**O que se perde com o Schaefer:** só há córtex (sem tálamo, hipocampo e amígdala), e os limiares do artigo, obtidos com 90 regiões AAL, deixam de valer como números exatos. Servem como comportamento esperado.
**Por que não o AAL 90:** o arquivo que o código usa (`structural_Deco_AAL.txt`) não está no repositório dos autores, e seria preciso converter os receptores.

## Correções à tarefa 001
1. **`α` não é ganho excitatório de cada região.** No artigo, escala a entrada que vem das outras regiões. `β` escala a inibição sobre os interneurônios excitatórios. `r0` é a inclinação da resposta das células piramidais.
2. **O modelo cobre dois sistemas:** acetilcolina (`α`, `β`) e noradrenalina (`r0`). Ligar os outros receptores do atlas a esses parâmetros é hipótese nossa, sem apoio no artigo.
3. **A direção da acetilcolina é disputada.** Em 2021, mais acetilcolina significa `α` e `β` maiores. Em 2023, o mesmo autor simulou a nicotina **reduzindo** os dois ([10.1016/j.neuroimage.2022.119782](https://doi.org/10.1016/j.neuroimage.2022.119782), só resumo, via PubMed). Devem ser dois cenários selecionáveis.
4. **Regra proposta para receptores:** `parâmetro da região = base × (1 + k × z)`, com `z` do atlas. `k` é hipótese; `k = 0` recupera o modelo homogêneo. Começar só com A4B2: no estudo de 2023, a densidade dele se relacionou ao efeito da nicotina.

## Parâmetros lidos no artigo
Fonte: [10.1371/journal.pcbi.1008737](https://doi.org/10.1371/journal.pcbi.1008737), Métodos, texto integral. Conferidos com o código dos autores.

| Parâmetro | Valor | Parâmetro | Valor |
| --- | --- | --- | --- |
| ζmax (disparo máximo) | 5 s⁻¹ | C | 135 |
| θ | 6 mV | C1, C2 | C; 0,8 C |
| r0 = r1 = r2 | 0,56 mV⁻¹ | C3, C4 | 0,25 C; 0,25 C |
| A, B | 3,25 mV; 22 mV | Entrada p | média 2, desvio 2 (impulsos/s) |
| a, b | 100 s⁻¹; 50 s⁻¹ | Passo | 1 ms |
| ā (longa distância) | 0,5 a | Duração | 11 min, descarta os 60 s iniciais |

- Faixas exploradas: `α` de 0 a 1, `β` de 0 a 0,5, `r0` de 0 a 1; seis sementes.
- Transições relatadas: `α` = 0,3 e 0,8 (com `β` = 0,25); `β` = 0,1 (com `α` = 0,5); `r0` = 0,33 (com `α` = 0,6 e `β` = 0,4).

## Artigo e código dos autores não coincidem
1. **Normalização das conexões.** Pela equação 4, toda região recebe entrada total igual a 1. O código divide pela coluna. Com o mapa Schaefer, a entrada passa a variar de 0,46 a 1,88. Recomendo seguir a equação 4 e testar a outra forma.
2. **Ruído.** O artigo cita Euler-Maruyama, mas o código não corrige o ruído pelo tamanho do passo. No rascunho com regiões isoladas, reduzir o passo de 1 para 0,25 ms diminuiu a oscilação de 2,99 para 1,71 mV; com a correção, foi a 2,49. Recomendo ruído corrigido, equivalente ao original em 1 ms, e um teste de convergência.

## Atlas de receptores: peso faltando
Em `make_receptor_matrix.py`, a média do VAChT (acetilcolina) usa pesos 3, 4, 1 e 1 no lugar de 3, 4, 5 e 18. Recalculei a partir dos mapas originais, e o arquivo publicado (`receptor_data_scale100.csv`) tem mesmo esse erro. O efeito é pequeno: correlação de 0,978 com o mapa corrigido, diferença máxima de 0,58 desvio. Usar a versão recalculada. Não verifiquei se os autores já corrigiram em outro lugar.

As colunas desse arquivo também estão em escalas diferentes: é preciso padronizar (z) cada uma antes de usar.

## Limites que a demo deve mostrar
- O sinal é da fonte no córtex, não do couro cabeludo. Não é um EEG de touca.
- No rascunho, o pico foi de 9 Hz sem conexões e de 5 a 6 Hz com conexões médias. O artigo também relata queda para a faixa teta. Portanto, a v0 não reproduz o ritmo alfa típico do repouso.
- Um modelo de 2026, do mesmo grupo, trata parte disso com dois ritmos e inibição autorregulada ([10.1371/journal.pcbi.1013463](https://doi.org/10.1371/journal.pcbi.1013463), lido por trechos). Candidato à v1.

## Licença
O repositório do Hansen é CC BY-NC-SA 4.0: exige crédito, proíbe uso comercial e pede a mesma licença nos derivados. O do artigo-base não tem licença. Por isso: escrever o modelo a partir das equações, sem copiar código, e baixar os dados por script, sem guardá-los no repositório.

## v0 proposta
1. Uma região, com teste do ritmo próximo de 9 a 10 Hz.
2. Rede de 100 regiões, com teste da normalização e da convergência do passo.
3. Receptor A4B2 com `k` ajustável e os dois cenários de acetilcolina.
4. Saídas da tarefa original: séries, espectro, inclinação aperiódica e índice de integração.

Autismo, Down, bipolar, borderline, sexo e idade ficam para depois da v0: o caderno aponta direções incertas, mas não valores para estes parâmetros.

## Pedidos ao Claude Science
- Ler o texto integral do estudo de 2023 e dizer o que sustenta cada direção da acetilcolina.
- Atualizar no caderno a descrição de `α`, `β` e `r0` e o nível de leitura do artigo-base.
- Procurar estudos que convertam densidade de receptor em parâmetro de massa neural, inclusive por sexo e idade.
- Ler [10.1038/s41551-026-01823-3](https://doi.org/10.1038/s41551-026-01823-3) (só resumo): modelos individuais que captam idade e sexo pela excitabilidade.
- Confirmar a origem e os termos de uso do mapa de conexões Schaefer do Hansen.
