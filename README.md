# APIEX 2026 — Programação para o dia a dia com no-code

Material de apoio para uma apresentação escolar sobre como ferramentas no-code e IA podem ajudar pessoas a transformar problemas cotidianos em soluções digitais.

## Arquivos

- `APRESENTACAO.md`: planejamento completo, roteiro, dinâmica, demonstrações e referências.
- `slides.md`: apresentação em Marp, com notas do apresentador.
- `theme.css`: tema visual personalizado.
- `demos/mural-estudos/`: mural escolar funcional em HTML, CSS e JavaScript.
- `demos/copa-escola/`: site do campeonato com placares e chaveamento funcional.
- `package.json`: comandos de exportação e validação.

## Como usar

Com Node.js instalado:

```powershell
npm.cmd install
npm.cmd run build
```

Isso gera:

- `dist/apiex-no-code.html`
- `dist/apiex-no-code.pdf`
- `dist/apiex-no-code.pptx`

Para acompanhar mudanças em tempo real:

```powershell
npm.cmd run watch
```

O navegador abre a versão local e recarrega o deck quando `slides.md` ou `theme.css` for alterado.

## Abrir os protótipos

Os dois sites são estáticos e podem ser abertos diretamente pelos arquivos `index.html`. Para evitar diferenças de segurança entre navegadores, a forma recomendada é iniciar um servidor local na raiz do projeto:

```powershell
python -m http.server 4173
```

Depois, acesse:

- <http://localhost:4173/demos/mural-estudos/>
- <http://localhost:4173/demos/copa-escola/>

As alterações feitas nas demos são gravadas em `localStorage`, somente no navegador atual. Use **Restaurar exemplo/demo** para voltar aos dados iniciais.

## Antes da visita

Substitua os campos entre colchetes no slide inicial (`[NOME DA ESCOLA]`, `[INTEGRANTES]` e `[DATA]`). Prepare os três protótipos com antecedência e leve capturas de tela ou uma gravação curta como plano B para a demonstração ao vivo.

## Testes opcionais

Os testes usam um ambiente virtual Python, sem instalar bibliotecas globalmente:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe tests\smoke_webapps.py
.\.venv\Scripts\python.exe tests\check_slides.py
```
