# Ligar a IA da demo pública

A página não pode guardar a chave da Groq, porque qualquer pessoa conseguiria copiá-la. Esta peça fica na Cloudflare, guarda a chave e só aceita perguntas vindas do endereço da demo.

**A chave é digitada só por você, direto no terminal. Nunca a cole numa conversa, num arquivo ou no site.**

## Antes
1. Crie uma conta gratuita em https://dash.cloudflare.com/sign-up.
2. Em https://console.groq.com/keys, crie uma chave só para a demo. Assim você pode apagá-la sem afetar o resto.

## No PowerShell, na pasta principal do projeto
Monte o pacote (precisa de `compare` já rodado):

```powershell
python -m brain_executor ask-build
```

Entre na pasta dele:

```powershell
Set-Location output/ask
```

Entre na sua conta. O navegador abre e pede a sua autorização:

```powershell
npx wrangler login
```

Confira sem publicar nada:

```powershell
npx wrangler deploy --dry-run
```

Publique a peça. Na primeira vez, ele pede um nome para o seu endereço `workers.dev`: **esse nome é público, então não use o seu nome nem o seu e-mail.**

```powershell
npx wrangler deploy
```

Guarde a chave. Ele pede o valor e não o mostra na tela:

```powershell
npx wrangler secret put GROQ_API_KEY
```

No fim aparece um endereço parecido com `https://brain-ask.NOME.workers.dev`. Ele não é segredo. É o que falta em `ASK_PUBLIC`, no arquivo `brain_executor/site/ask.js`.

## Limites
Em `wrangler.toml`: 90 perguntas por dia no site inteiro, 5 por pessoa e 2 por minuto. O dia vira à meia-noite UTC (21h em Brasília). Só o endereço em `ORIGINS` pode perguntar.

## Desligar
Para parar de vez, `npx wrangler delete` nesta pasta, e apague a chave na Groq.

## Testar neste computador, sem conta e sem gastar perguntas
`node output/ask/dev.mjs` responde com um texto marcado como teste. Com o site em `localhost:8141`, abra `#perguntar`.
