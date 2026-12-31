# Ligar a IA da demo pública

A página não pode guardar a chave da Groq, porque qualquer pessoa conseguiria copiá-la. Esta peça fica na Cloudflare, guarda a chave e responde só ao endereço da demo.

**A chave é digitada só por você, direto no terminal. Nunca a cole numa conversa, num arquivo ou no site.**

Fazer estes passos **não publica o site**. A IA só aparece para o público quando o endereço do passo 6 entrar em `ASK_PUBLIC` e o site for publicado. Isso espera a revisão dos textos por uma pessoa da saúde.

## Antes
1. Crie uma conta em https://dash.cloudflare.com/sign-up e confirme o e-mail. O plano gratuito basta. Não confirmamos se ele pede cartão: se pedir, pare e decida com calma.
2. Em https://console.groq.com/keys, crie uma chave só para a demo. Assim você pode apagá-la sem afetar o resto. O limite diário da Groq pode ser da conta inteira, então o uso da demo pode contar junto com o seu.

## Comandos
Monte o pacote na pasta principal (precisa de `compare` já rodado) e entre nele:

```powershell
python -m brain_executor ask-build
```
```powershell
Set-Location output/ask
```

| passo | comando | o que acontece |
| --- | --- | --- |
| 3 | `npx wrangler login` | o navegador abre e pede a sua autorização |
| 4 | `npx wrangler deploy --dry-run` | confere tudo sem publicar |
| 5 | `npx wrangler deploy` | sobe a peça; na primeira vez, pede um nome para o endereço `workers.dev` |
| 6 | (anote o endereço) | parecido com `https://brain-ask.NOME.workers.dev`; não é segredo |
| 7 | `npx wrangler secret put GROQ_API_KEY` | pede a chave e não a mostra; depois ninguém consegue lê-la |
| 8 | `node conferir.mjs https://brain-ask.NOME.workers.dev` | cinco testes no serviço de verdade; gasta 1 pergunta |

**O nome do passo 5 é público: não use o seu nome nem o seu e-mail.**

## Limites
Em `wrangler.toml`: 90 perguntas por dia no site inteiro, 5 por pessoa e 2 por minuto. O dia vira à meia-noite UTC (21h em Brasília). Só o endereço em `ORIGINS` pode perguntar pelo navegador; um programa pode fingir ser ele, e por isso existem os limites. No plano gratuito da Cloudflare (100 mil pedidos por dia), passar do limite dá erro; não achamos menção a cobrança (páginas oficiais lidas em 31/12/2026).

## Desligar
`npx wrangler delete` nesta pasta, e apague a chave na Groq.

## Testar neste computador, sem conta e sem gastar perguntas
`node output/ask/dev.mjs` responde com um texto marcado como teste. Com o site em `localhost:8141`, abra `#perguntar`.
