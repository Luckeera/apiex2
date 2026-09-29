# APIEX 2026 — Programação para o dia a dia com no-code

Material de apoio e guia completo para os integrantes da equipe apresentarem o projeto de extensão universitária **APIEX 2026 (Unama)**.

O objetivo do projeto é demonstrar a estudantes (Ensino Fundamental II e Médio) como ferramentas *no-code* e Inteligência Artificial podem ajudar a transformar problemas do cotidiano em soluções digitais práticas, estimulando a lógica e o uso ético da tecnologia.

---

## 🎯 Guia Rápido para a Equipe

Se você acabou de baixar ou receber este projeto, aqui está onde encontrar o essencial:

### 1. Onde está a ideia e a proposta do projeto?
- **Resumo oficial do projeto:** [`PREVIA_PROJETO.txt`](PREVIA_PROJETO.txt) — síntese da proposta, objetivos e impacto esperado.
- **Fundamentação e objetivos pedagógicos:** [`APRESENTACAO.md`](APRESENTACAO.md) (Seções 1 a 3) — conceito central, duração (~40 minutos), público-alvo e tom da apresentação.

### 2. Onde está o roteiro e quem fala o quê?
- **Roteiro completo de fala (slide a slide):** [`APRESENTACAO.md`](APRESENTACAO.md) (Seção 5) — contém o que falar em cada slide, tempos sugeridos e ganchos de transição.
- **Divisão sugerida para 4 integrantes:** [`APRESENTACAO.md`](APRESENTACAO.md) (Seção 7) — organização das falas por blocos temáticos:
  - **Pessoa 1:** Abertura, problema cotidiano e conceito de *no-code* (Slides 1 a 3);
  - **Pessoa 2:** Ferramentas, raciocínio lógico e construção de prompts (Slides 4 a 9);
  - **Pessoa 3:** Demonstrações práticas do Mural de Estudos e Mapa Mental (Slides 10 a 14);
  - **Pessoa 4:** Campeonato escolar, dinâmica com a turma, limites éticos e encerramento (Slides 15 a 22).
- **Como responder dúvidas dos alunos:** [`APRESENTACAO.md`](APRESENTACAO.md) (Seção 8) — respostas prontas para perguntas como *"Isso substitui programador?"*, *"Tudo é de graça?"* ou *"A IA sempre acerta?"*.

### 3. Onde estão os slides prontos para apresentar?
**Não é necessário instalar nada para visualizar ou apresentar os slides.** Os arquivos já estão compilados e prontos na pasta [`dist/`](dist/):

| Formato | Arquivo | Como usar |
|---|---|---|
| **PDF** | [`dist/apiex-no-code.pdf`](dist/apiex-no-code.pdf) | Ideal para projetores, impressão ou envio via WhatsApp/e-mail |
| **HTML** | [`dist/apiex-no-code.html`](dist/apiex-no-code.html) | Abre em qualquer navegador. Pressione `F11` para tela cheia e use `←` e `→` para navegar |
| **PowerPoint** | [`dist/apiex-no-code.pptx`](dist/apiex-no-code.pptx) | Para abrir no Microsoft PowerPoint ou importar no Google Apresentações |

---

## 🎮 Como Rodar e Demonstrar os Protótipos (Demos)

O projeto inclui **duas aplicações web funcionais** criadas como exemplos de soluções escolares. Ambas rodam 100% no navegador e usam `localStorage` (os dados não dependem de internet nem de banco de dados externo).

### Como abrir as demos

#### Opção A — Direto no navegador (Mais simples e rápida)
Você não precisa de nenhum programa instalado. Basta navegar até a pasta e dar **dois cliques** no arquivo `index.html`:
- **Mural de Estudos:** abra `demos/mural-estudos/index.html`
- **Copa da Escola:** abra `demos/copa-escola/index.html`

#### Opção B — Via servidor local (Recomendado para apresentação)
Para evitar restrições de segurança de arquivos locais em alguns navegadores, inicie um servidor HTTP local na raiz do projeto:

```powershell
python -m http.server 4173
```

Em seguida, acesse no navegador:
- **Mural de Estudos:** [http://localhost:4173/demos/mural-estudos/](http://localhost:4173/demos/mural-estudos/)
- **Copa da Escola:** [http://localhost:4173/demos/copa-escola/](http://localhost:4173/demos/copa-escola/)

---

### Detalhes de cada Demonstração

### 📌 Demo 1: Mural de Estudos — "Foco na Semana"
Localização: [`demos/mural-estudos/`](demos/mural-estudos/)

- **O que a aplicação faz:**
  - Gerencia prazos e tarefas escolares de forma visual;
  - Exibe cartões de tarefas com datas de entrega e etiquetas de prioridade (alta, média, baixa);
  - Destaca automaticamente em cor coral as atividades com entrega próxima (menos de 48 horas);
  - Inclui filtros dinâmicos por disciplina (Matemática, História, etc.) e por status (Pendente / Concluída);
  - Possui visualização em calendário mensal integrado.
- **Como demonstrar ao vivo para os alunos:**
  1. Mostre as tarefas fictícias já cadastradas;
  2. Clique em **"＋ Nova atividade"** e cadastre uma tarefa real sugerida pelos alunos (ex.: *"Trabalho de Geografia"* com prazo para daqui a 2 dias);
  3. Marque uma tarefa como concluída e mostre o contador sendo atualizado na hora;
  4. Use a busca e os filtros por disciplina para mostrar a praticidade;
  5. Explique aos alunos: *"Por trás dessa tela simples, existem dados organizados (título, matéria, data) e regras lógicas ('se faltam menos de 48h, mude a cor para coral'). Isso é pensar como programador!"*.
- **Como reiniciar:** Clique em **"Restaurar exemplo"** na barra lateral para voltar aos dados iniciais da demo.

---

### ⚽ Demo 2: Campeonato Escolar — "Copa Integração"
Localização: [`demos/copa-escola/`](demos/copa-escola/)

- **O que a aplicação faz:**
  - Landing page esportiva escolar com agenda de partidas, avisos e regulamento;
  - Chaveamento eliminatório dinâmico interativo: Quartas de final (8 times) → Semifinais (4 times) → Grande Final (2 times) → Campeã;
  - Validações automáticas de regras (bloqueio de empates em mata-mata).
- **Como demonstrar ao vivo para os alunos:**
  1. Navegue até a seção de chaveamento eliminatório;
  2. Digite placares nos jogos das quartas de final e clique em **"Salvar quartas de final"**;
  3. Mostre que os times vencedores avançam **automaticamente** para as semifinais;
  4. Preencha os placares das semifinais e da final até o sistema exibir e comemorar a equipe campeã;
  5. Explique aos alunos: *"As regras de quem passa de fase foram definidas com lógica condicional ('se time A fez mais gols que time B, avance time A'). É uma regra simples que gera um sistema completo!"*.
- **Como reiniciar:** Clique no botão **"Restaurar demo"** no topo da página para limpar os placares e reiniciar o campeonato.

---

## 📋 Checklist da Equipe Antes da Apresentação

Antes do dia da visita à escola, os integrantes devem conferir:

1. **Personalizar o slide inicial:**
   - Abra o arquivo [`slides.md`](slides.md) e substitua nas linhas 16 e 22:
     - `[NOME DA ESCOLA]` pelo nome da instituição de ensino;
     - `[INTEGRANTES]` pelos nomes dos colegas do grupo;
     - `[DATA]` pelo dia da visita.
   - Caso edite os slides, veja a seção de compilação abaixo.
2. **Preparar as abas no navegador:**
   - Deixe abertas as abas dos slides e das duas demos antes de começar a falar;
   - Aumente o zoom do navegador (`Ctrl` + `+`) para que os alunos do fundo da sala consigam enxergar perfeitamente.
3. **Plano B offline:**
   - Copie a pasta [`dist/`](dist/) e a pasta [`demos/`](demos/) para um pen drive;
   - Se a internet da escola falhar, tanto os slides em PDF/HTML quanto as duas demos funcionam perfeitamente sem conexão com a internet.
4. **Ensaio com cronômetro:**
   - A apresentação foi planejada para **40 minutos**. Ensaiem com um cronômetro para garantir que cada um cumpra seu tempo estipulado no [`APRESENTACAO.md`](APRESENTACAO.md).

---

## 🛠️ Ferramentas de Edição e Validação (Opcional / Avançado)

Apenas necessário caso a equipe deseje alterar o texto dos slides, compilar novamente ou rodar a bateria de testes automatizados:

### Recompilar os slides com Marp (Requer Node.js)
```powershell
npm install
npm run build      # Reconstrói HTML, PDF e PPTX na pasta dist/
npm run watch      # Modo ao vivo: abre no navegador e atualiza enquanto você edita slides.md
```

### Rodar testes automatizados (Requer Python)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
python tests/smoke_webapps.py   # Valida funcionamento e telas das duas demos
python tests/check_slides.py     # Valida limites de texto e integridade dos 22 slides
```
