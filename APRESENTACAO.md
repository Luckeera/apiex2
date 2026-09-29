# APIEX 2026 — Programação para o dia a dia com no-code

## 1. Conceito central

**Tema:** programação para o dia a dia: como ferramentas no-code e IA ajudam a transformar problemas simples em soluções digitais.

**Tese da apresentação:** programar não começa pela linguagem de programação; começa ao observar um problema, organizar informações, criar regras e testar uma solução. Ferramentas no-code reduzem a barreira técnica inicial e permitem que mais pessoas experimentem esse processo.

**Mensagem que os alunos devem levar:** “Eu não preciso esperar dominar uma linguagem para começar a criar, mas continuo precisando pensar, testar e agir com responsabilidade.”

**Público presumido:** anos finais do Ensino Fundamental ou Ensino Médio. A linguagem e as atividades podem ser simplificadas ou aprofundadas conforme a turma.

**Duração sugerida:** 40 minutos, com margem de 5 minutos.

## 2. Objetivos

Ao final, espera-se que os estudantes consigam:

1. explicar, em palavras simples, o que são no-code e low-code;
2. reconhecer etapas de programação em situações cotidianas;
3. identificar pelo menos três problemas que poderiam virar uma solução digital;
4. formular um prompt com público, problema, funções e estilo;
5. reconhecer limites relacionados a erro, privacidade, autoria e dependência de plataforma.

## 3. Recorte e tom

A apresentação não deve ser uma propaganda de ferramentas nem prometer que “qualquer coisa fica pronta em segundos”. O foco é **autonomia para começar**, aliado a pensamento crítico. Os protótipos são exemplos pequenos, adequados para demonstrar o raciocínio por trás de um produto.

Use exemplos próximos da escola:

- prazos de trabalhos espalhados em grupos de mensagem;
- dificuldade de visualizar um conteúdo para revisão;
- organização de um campeonato ou gincana;
- lista de materiais, biblioteca, eleição de representantes ou feira cultural.

## 4. Estrutura e tempo

| Bloco | Slides | Tempo | Objetivo |
|---|---:|---:|---|
| Abertura | 1–3 | 5 min | criar identificação e apresentar a ideia central |
| Conceitos | 4–7 | 8 min | explicar no-code, low-code e ferramentas |
| Método | 8–9 | 5 min | mostrar que criar exige raciocínio e um bom pedido |
| Demonstrações | 10–15 | 13 min | apresentar três soluções próximas da realidade escolar |
| Participação | 16 | 3 min | construir uma ideia com a turma |
| Limites e responsabilidade | 17–18 | 4 min | evitar visão mágica e tratar riscos |
| Fechamento | 19–21 | 4 min | desafio, síntese e perguntas |

## 5. Roteiro do apresentador

### Slides 1–3 — Abertura

Comece sem definir termos. Pergunte: **“Se você pudesse criar um aplicativo para resolver uma coisa chata da escola, o que ele faria?”** Ouça duas ou três respostas. Em seguida, mostre que aplicativos já participam de quase toda a rotina, mas geralmente somos apenas usuários.

Transição sugerida: “Hoje a pergunta não é só qual aplicativo usar. É: e se a gente pudesse construir a ferramenta que está faltando?”

### Slides 4–7 — Conceitos e ferramentas

Explique no-code como uma camada visual ou conversacional para construir interfaces, dados e regras sem começar digitando código. Low-code permite complementar com código; desenvolvimento tradicional oferece maior controle, mas exige mais conhecimento técnico.

Evite criar uma competição entre abordagens. Use a metáfora do transporte: bicicleta, ônibus e carro resolvem deslocamentos diferentes. A melhor escolha depende do destino, do prazo e do controle necessário.

Apresente as ferramentas pelo tipo de problema:

- **Lovable:** protótipos e aplicações web gerados e refinados por linguagem natural; o código é editável e pode ser sincronizado com GitHub.
- **Google AppSheet:** aplicações e automações orientadas a dados, podendo começar de uma planilha.
- **Bubble:** editor visual para interface, dados e fluxos de aplicações web e móveis.
- **Canva:** criação visual, mapas mentais e geração de imagens a partir de texto.

Avise que planos, limites e recursos mudam. A apresentação se concentra no conceito, não em promessas de gratuidade.

### Slides 8–9 — O raciocínio por trás da ferramenta

Apresente o ciclo **problema → dados → regras → tela → teste**. Mostre que isso é pensamento computacional mesmo quando não se digita uma linguagem.

Depois ensine a fórmula do prompt:

> Crie [produto] para [público] que resolva [problema]. Deve ter [funções]. Use [estilo e restrições].

Compare mentalmente “faça um site escolar” com o prompt detalhado do slide. Explique que a primeira versão raramente é a final; pedir, observar e corrigir faz parte do trabalho.

### Slides 10–12 — Demonstração 1: Mural de estudos

Mostre a necessidade antes da tela: tarefas chegam em lugares diferentes, prazos são esquecidos e fica difícil decidir o que fazer primeiro.

Funcionalidades mínimas:

- visualizar próximos prazos;
- filtrar por disciplina;
- marcar atividade como concluída;
- destacar o que vence em breve;
- permitir cadastro sem coletar dados pessoais desnecessários.

Revele a estrutura escondida: uma tabela guarda título, disciplina, data, status e prioridade; regras decidem cores e alertas; telas apresentam calendário e lista. Isso aproxima no-code dos conceitos de banco de dados e lógica.

**Demonstração ao vivo recomendada (4 minutos):** use o Lovable com o prompt abaixo; se o tempo for curto, leve o protótipo pronto e faça apenas uma alteração ao vivo, como “adicione filtro por disciplina e destaque tarefas que vencem em 48 horas”.

O protótipo funcional incluído neste projeto está em `demos/mural-estudos/index.html`. Ele permite adicionar, concluir, excluir, buscar e filtrar atividades, navegar pelo calendário e mantém os dados no navegador com `localStorage`.

```text
Crie um aplicativo web responsivo chamado Foco na Semana para estudantes do Ensino Médio organizarem atividades escolares. A página inicial deve mostrar os próximos prazos em cartões e um calendário mensal. Cada atividade tem título, disciplina, data de entrega, prioridade e status. Inclua filtros por disciplina e status, botão para marcar como concluída e destaque em coral para tarefas que vencem nas próximas 48 horas. Use português do Brasil, visual jovem, acessível e sem cadastro nesta primeira versão. Use dados fictícios e não colete informações pessoais.
```

### Slides 13–14 — Demonstração 2: Mapa mental visual

Explique que a IA pode ajudar a criar elementos visuais e organizar uma primeira estrutura, mas não deve substituir a leitura da matéria. O processo correto é:

1. ler o conteúdo;
2. selecionar conceitos e relações;
3. montar o mapa;
4. usar imagens como apoio;
5. revisar datas, nomes e conexões.

Prompt de imagem sugerido:

```text
Ilustração educacional horizontal, estilo recorte de papel, mostrando a Revolução Industrial: máquina a vapor, fábrica têxtil, trem, crescimento urbano e trabalhadores. Paleta azul, laranja e creme, fundo limpo, sem texto, sem logotipos, adequada para um mapa mental escolar.
```

Depois, no Canva Whiteboards, use o centro “Revolução Industrial” e quatro ramos: causas, invenções, transformações sociais e consequências. As imagens ilustram; as relações precisam ser definidas e verificadas pelo aluno.

### Slide 15 — Demonstração 3: Campeonato escolar

Use uma landing page com regulamento, calendário e chaveamento. O exemplo mostra que uma página simples já pode resolver comunicação, atualização e transparência.

Prompt sugerido:

```text
Crie uma landing page responsiva para a Copa da Escola. Deve ter um cabeçalho com nome e data, seção de avisos, regulamento resumido, calendário de jogos e chaveamento eliminatório com quartas de final, semifinais e final. Use nomes fictícios de equipes, placares editáveis e cores verde-limão, azul-marinho e branco. Priorize leitura no celular e acessibilidade de contraste.
```

O protótipo funcional está em `demos/copa-escola/index.html`. Os placares podem ser editados por fase; quando uma rodada válida é salva, os vencedores avançam automaticamente. Empates são bloqueados porque o regulamento demonstrativo exige um resultado após pênaltis. Os dados também permanecem apenas em `localStorage`.

Pergunte: “O que mudaria se fosse uma gincana, feira de ciências ou campeonato de jogos?” A estrutura permanece; mudam dados e regras.

### Slide 16 — Atividade com a turma

Peça um problema real e preencha verbalmente quatro campos:

1. quem enfrenta o problema;
2. qual é a dificuldade;
3. quais três funções seriam indispensáveis;
4. como saberíamos se a solução funcionou.

Não é necessário abrir uma ferramenta. O objetivo é demonstrar que o projeto começa antes dela.

### Slides 17–18 — Limites e uso responsável

Reforce que “sem código” não significa “sem trabalho”. Ainda é preciso:

- entender o problema;
- organizar dados e regras;
- testar em celular e computador;
- revisar erros e acessibilidade;
- manter e atualizar a solução.

Para estudantes, use quatro regras simples:

1. **Privacidade:** não inserir nome completo, documento, endereço, telefone, notas ou fotos de colegas sem necessidade e autorização.
2. **Verdade:** conferir conteúdos, datas, cálculos e links; IA pode inventar informações.
3. **Autoria:** informar quando imagens ou textos foram gerados com IA e respeitar regras do professor e da escola.
4. **Supervisão:** não publicar cadastros, pagamentos ou sistemas com dados reais sem acompanhamento responsável.

### Slides 19–21 — Fechamento

Proponha o desafio: escolher uma pequena “coisa chata”, desenhar três telas no papel, escrever um prompt e testar uma primeira versão. Feche com a síntese:

> No-code diminui a distância entre ter uma ideia e poder testá-la. A ferramenta acelera a construção; a qualidade ainda depende das escolhas de quem cria.

Abra para perguntas. Se houver tempo, peça que a turma vote em qual das ideias apresentadas seria mais útil na escola.

## 6. Preparação das demonstrações

### Estratégia mais segura

Não dependa de gerar os três projetos ao vivo. Deixe-os previamente preparados:

- **Demo principal ao vivo:** Mural de estudos; faça uma alteração pequena e visível.
- **Demo gravada ou por capturas:** mapa mental e campeonato.
- **Plano B:** PDF/PPTX com telas já incluídas e vídeo de 30–60 segundos sem áudio.

### Checklist técnico

- confirmar internet e tomada;
- testar login e créditos das ferramentas no dia anterior;
- abrir todas as abas antes da apresentação;
- desligar notificações pessoais;
- usar apenas dados e nomes fictícios;
- testar o slide em 16:9 no projetor;
- levar PDF, PPTX e HTML em armazenamento local;
- abrir previamente `demos/mural-estudos/index.html` e `demos/copa-escola/index.html`;
- levar adaptador de vídeo e fonte do notebook;
- aumentar zoom do navegador para a plateia enxergar;
- ter cronômetro e dividir falas entre integrantes.

## 7. Divisão sugerida para quatro integrantes

| Pessoa | Responsabilidade |
|---|---|
| 1 | abertura, problema e conceito de no-code |
| 2 | ferramentas, raciocínio e construção do prompt |
| 3 | mural de estudos e mapa mental |
| 4 | campeonato, dinâmica, uso responsável e fechamento |

Se o grupo tiver outro tamanho, divida por blocos e não por quantidade exata de slides. A troca de apresentador deve ocorrer em transições naturais.

## 8. Perguntas prováveis e respostas curtas

**Isso vai substituir programadores?**  
Não. Essas ferramentas automatizam parte da construção e mudam como alguns produtos são feitos, mas sistemas complexos ainda exigem conhecimento de engenharia, segurança, dados, integração e manutenção. Elas também podem ser uma porta de entrada para aprender programação.

**No-code é programação?**  
É uma forma de construir software com maior abstração. A lógica continua presente: dados, condições, ações, entradas e saídas. O que muda é a interface usada para expressar isso.

**Tudo é gratuito?**  
Não. Muitas ferramentas oferecem alguma forma de teste ou plano inicial, mas publicação, colaboração, domínio, capacidade e recursos avançados podem ter custos. Verifique o plano no dia da atividade.

**Posso criar qualquer aplicativo?**  
Não. Cada plataforma tem limites técnicos, comerciais e de segurança. Quanto mais crítico, grande ou personalizado for o sistema, maior a necessidade de especialistas e, possivelmente, código tradicional.

**A IA sempre acerta o que eu peço?**  
Não. O resultado precisa ser testado e revisado. Pedidos claros ajudam, mas não eliminam erros.

**Posso colocar dados da turma?**  
Para a demonstração, use dados fictícios. Sistemas reais com dados de estudantes exigem autorização, controles de acesso e avaliação responsável de privacidade.

## 9. Avaliação rápida de aprendizagem

No final, peça respostas por levantamento de mãos ou post-its:

1. Cite um problema cotidiano que poderia virar uma solução digital.
2. Quais quatro elementos deixam um prompt mais claro?
3. Qual cuidado é indispensável antes de publicar?

Uma resposta satisfatória identifica problema, público, funções e alguma forma de teste ou cuidado com dados.

## 10. Critérios de sucesso do projeto APIEX

- os exemplos são relacionados à rotina dos estudantes;
- pelo menos uma demonstração mostra iteração, não apenas resultado pronto;
- os alunos participam com uma ideia;
- no-code é apresentado com benefícios e limites;
- nenhum dado pessoal real é utilizado;
- o grupo termina dentro de 40 minutos;
- os materiais funcionam offline como contingência.

## 11. Referências consultadas

Consulta realizada em 15 de setembro de 2026. Recursos e planos podem mudar.

- Lovable Docs — visão geral e fluxo de criação por linguagem natural: <https://docs.lovable.dev/introduction/welcome>
- Lovable Docs — início rápido, edição, GitHub e publicação: <https://docs.lovable.dev/introduction/getting-started>
- Google AppSheet — visão geral e integração com fontes de dados: <https://about.appsheet.com/home/>
- Google AppSheet — perguntas frequentes sobre no-code: <https://about.appsheet.com/faq/>
- Bubble — plataforma visual no-code para design, dados e lógica: <https://bubble.io/>
- Canva — criação colaborativa de mapas mentais: <https://www.canva.com/graphs/mind-maps/>
- Canva — geração de imagens por descrição: <https://www.canva.com/ai-image-generator/>
- UNESCO — orientação sobre IA generativa na educação e pesquisa: <https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research>
