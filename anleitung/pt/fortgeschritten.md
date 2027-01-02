# A.R.G.U.S. para usuários avançados

Para quem quer procurar por conta própria no mod Star Trek: New Horizons (STNH) e gerenciar muitos relatos. Você não precisa de nada além do Stellaris, do mod e da ferramenta. Como baixar, iniciar e fazer o primeiro relatório está no [guia para iniciantes](anfaenger.md). Tudo sobre IA e os detalhes para consulta estão no [guia para especialistas](experte.md).

Pastas, configurações, casos e o arquivo de início continuam com os mesmos nomes, mesmo com o nome A.R.G.U.S. A ferramenta nunca altera o mod. Por isso, o Fork (um programa para baixar a beta) e o Steam não percebem nada. Princípio: o que está no relatório foi testado no jogo ou está comprovado nos arquivos.

Escreva direto em inglês, neste nível nada é traduzido. Textos do jogo entre “…” podem ficar no seu idioma. Aqui, o que está em negrito são botões, áreas, campos e caixas de marcar.

- [1. A janela](#1-a-janela)
- [2. Caça a bugs](#2-caça-a-bugs)
- [3. Relatório de bug](#3-relatório-de-bug)
- [4. Discord](#4-discord)
- [5. Erros do log](#5-erros-do-log)
- [6. Gerenciar relatórios](#6-gerenciar-relatórios)
- [7. Reteste e complemento](#7-reteste-e-complemento)
- [8. Respostas dos desenvolvedores](#8-respostas-dos-desenvolvedores)
- [9. Sugestões](#9-sugestões)
- [10. Repo de relatórios](#10-repo-de-relatórios)
- [11. Versões do mod](#11-versões-do-mod)
- [12. Plano de teste](#12-plano-de-teste)
- [13. Depois de jogar](#13-depois-de-jogar)
- [14. Configurações](#14-configurações)
- [15. Tabelas e janelas](#15-tabelas-e-janelas)
- [16. Log e problemas com a ferramenta](#16-log-e-problemas-com-a-ferramenta)
- [17. Limites conhecidos](#17-limites-conhecidos)

## 1. A janela

- Em cima, à esquerda, está o mod (passe o mouse: caminho completo); à direita, a busca, o botão com o seu papel e nível, **❓ Guia** e **⚙ Configurações**. O número da versão fica bem embaixo, à direita, e na barra de título. Um clique nele mostra todas as versões com as mudanças de cada uma.
- A busca encontra lugares na ferramenta e os seus casos. Digite uma palavra, mesmo uma antiga como “Relatório de bug”, e um clique leva você até lá.
- Botão só com um símbolo? Deixe o mouse parado um instante sobre ele, e aparece o que ele faz.
- Logo abaixo ficam as áreas: **🏠 Início**, **🐞 Caso**, **📋 Relatórios** (visão geral de todos os casos), **🔬 Verificar o mod** (neste nível: erros do log), **🧪 Testar** (plano de teste e partidas) e **🔄 Versões**. O que uma área contém aparece uma linha abaixo.
- As áreas podem ser reordenadas com o mouse. Se faltar espaço, as últimas mostram só o símbolo, e o nome aparece junto ao mouse.
- **🏠 Início** mostra cartões para o que você faz com frequência; embaixo, à esquerda, os casos começados e, à direita, o que está esperando por você: perguntas, relatórios para retestar, novidades do repo de relatórios. **Ajustar …** escolhe os cartões.
- Você ainda conhece as nove abas de antes? “O que está onde agora?” na busca mostra para onde tudo foi.
- Bem embaixo aparece o que a ferramenta está fazendo (barra de status). **⏹ Cancelar** aparece no topo enquanto há algo em execução que pode ser parado.
- Você troca o papel e o nível a qualquer momento com o botão no canto superior direito, e o caso aberto continua. O papel (jogador, testador da beta, desenvolvedor) define os cartões no “Início” e a ordem das áreas. Se um botão levar a algo do “Especialista”, a ferramenta oferece a troca. Uma análise que já existe continua legível em qualquer nível.

### Beta ou versão pública

Em **⚙ Configurações**, em **Edição do mod**, você escolhe a beta ou a versão pública da Steam Workshop. Ao trocar, a ferramenta lê tudo de novo. O caso aberto mantém a versão do mod dele; para a outra edição, comece um novo. “Só novos” é separado por edição. Um log conta para a edição que estava selecionada quando ele foi criado. Se o mod não combinar com a versão do jogo, aparece um aviso.

| Na versão pública é diferente | |
|---|---|
| Fórum | `stnh_bugs_forum`, o botão **↗ Fórum** abre |
| Relatório | igual, com a linha “Mod Edition: Public (Steam Workshop)” |
| “Pode retestar?” | ocultos, não há histórico de mudanças |
| “Save iniciado com” | fica vazio, preencha à mão se souber |

Onde os guias dizem “beta”, entenda a edição que você escolheu.

**Minhas versões do mod** em **⚙ Configurações** → **Pastas** aceita quantas cópias do mod você quiser, cada uma com seu nome e o que é. **＋ Pasta …** adiciona uma, **＋ Procurar todas em uma pasta …** encontra todas dentro de uma pasta. Com **✓ Relatar a partir desta** você escolhe de onde saem os relatos. Uma pasta sem indicação conta como não pública. **Tirar da lista** só tira a entrada, nunca a pasta. Na primeira vez a ferramenta só pergunta se algo não estiver claro. Um estado de desenvolvimento nunca vira a beta sozinho. Se você excluir a que está em uso, a ferramenta muda para a outra.

## 2. Caça a bugs

Área **🐞 Caso**. À esquerda estão os três passos **Descrever**, **Buscar** e **Relatório** e, embaixo, o que já existe (✓) e o que falta. Um clique leva ao lugar. Acima aparece “A seguir:” com o botão adequado. Nada fica bloqueado, você pode ir para qualquer passo a qualquer momento. Este título e o próximo ainda se chamam como antes: “Caça a bugs” são os dois primeiros passos, “Relatório de bug” é o terceiro.

![Área “Caso”, passo 2 “Buscar”: à esquerda os três passos com marcas, no meio os resultados, à direita os trechos encontrados com o código](../en/bilder/fortgeschritten_1.png)

### Descrever

- **＋ Novo caso**: cada erro ganha o seu próprio caso, mesmo que esteja no mesmo evento (acontecimento no jogo). Exemplo: nome faltando e tecnologias faltando em STH_borg.1007 são dois casos e dois relatórios.
- Descreva o erro, ou dite com Win + H. Talvez isso não funcione em todos os campos. Esse texto será depois o “problema” no relatório, basta descrever bem uma vez.
- O campo **Título:** é opcional e é o mesmo do relatório de bug. Se ficar vazio, vale, nesta ordem: a sua primeira linha própria, o título da captura de tela, o ID do evento ou a chave, a data. O que vale no momento aparece em cinza no campo vazio. Uma chave é o nome interno com que o mod guarda algo, por exemplo `tr_might_5`.
- Ortografia: palavras desconhecidas no título, na descrição e no relatório de bug são sublinhadas em vermelho assim que há uma pausa na digitação. O clique com o botão direito mostra sugestões e **Memorizar palavra**. Nada é alterado sozinho. Chaves, IDs de evento, caminhos, comandos de texto, texto entre aspas e todas as palavras dos textos do mod ficam sem sublinhado. O alemão é conferido pelo dicionário do Windows; o inglês também, se estiver instalado, senão pelo vocabulário do jogo. Tudo sem internet.
- “Já relatado?” Depois da busca e ao carregar, aparece um aviso abaixo da lista de casos se outro caso (também do arquivo) cita o mesmo ID de evento ou a mesma chave. Só os seus próprios casos são conferidos, não o fórum.

### Imagens e saves (opcional)

- No jogo, Win + Shift + S, depois **📋 Imagem da área de transferência** ou **🖼 Arquivo …**. Pegue a captura certa: a que mostra o erro, por exemplo o tooltip (a janelinha embaixo do mouse) com as tecnologias, e não uma janela de evento antiga. Antes, ative `debugtooltip` no console do jogo, assim o ID do evento e a chave interna também aparecem. Digite na descrição o mais importante da imagem.
- Cada imagem nova é somada. ◀ ▶ folheia, ✕ tira a que está sendo mostrada.
- **💾 Avaliar saves …** é muito recomendado para erros na mecânica do jogo.
  - Com um save, a aba **Saves** mostra a situação do seu império: origem, civismos, estoque e receitas por recurso, políticas, tecnologias.
  - Com dois (Ctrl + clique, antes e depois do erro, o mais próximos possível), ela mostra o que mudou no seu império: tecnologias, tradições, modificadores, flags (marcadores no script), variáveis, recursos, eventos disparados e em aberto, impérios destruídos. Se o evento encontrado concede algo, aparece como fato confirmado se isso chegou. Os saves entram automaticamente no relatório de bug.
  - Planetas: se a descrição ou os termos de busca tiverem um ID do tooltip de depuração (`[ID: #8258]`), a ferramenta mostra classe, dono, estação e jazidas desse planeta, com as definições. Ela também avisa se a estação certa falta ou se o recurso está oculto para o seu império (`visibility_prerequisite`).
  - Tecnologias: se o caso cita uma tecnologia (chave como `tech_…` ou o nome do jogo entre aspas), aparece como fato confirmado se o seu império a pesquisou. Para isso, basta um save no relatório de bug; com vários, vale o último.

Juntando material enquanto joga: save, captura de tela com `debugtooltip`, uma frase de anotação. Guarde os logs antes de iniciar o jogo de novo, o Stellaris os sobrescreve. No multijogador o console está desligado, então o `debugtooltip` não funciona. Aí o que conta é `error.log` e `game.log`.

### Buscar no mod

**🔎 Buscar no mod** leva poucos segundos. Os **Termos de busca:** são tirados da descrição pela ferramenta, e você pode mudá-los. Depois, em **Ocorrências**, aparece o que foi encontrado:

- o evento com textos, gatilho, tecnologias concedidas com o `potential` (condição para existirem) e linhas de log;
- “FATOS CONFIRMADOS”, por exemplo “Marcador no jogo vazio” ou “$chave$ não existe”;
- a “CADEIA DE DISPARO”, quando há uma chave interna na descrição (por ex. `PLANET_KILLER_SUPER_BIO_INFEST_0`, maiúsculas ou minúsculas tanto faz): objeto → On-Action (gatilho no jogo) → evento → efeitos. Em erros de mecânica, ela também avisa sobre coisas estranhas no script, como ramos vazios em `random_list`. São pistas sobre o lugar, nem todas são erro;
- a “PRÉ-VERIFICAÇÃO”: a cada busca, a ferramenta consulta sozinha o que dá para consultar com segurança. O que exatamente está na [parte de consulta para especialistas](experte.md#a-pré-verificação-em-detalhes).

“Você quis dizer …?” Se o caso tiver uma chave ou um ID de evento que não existe nem no mod nem no jogo base, aparecem abaixo dos termos de busca até três nomes parecidos. Um clique coloca um deles na busca e busca de novo. A descrição só muda se a caixa abaixo estiver marcada. **está certo** quer dizer: escrito certo, a chave realmente falta.

A aba **Dependências**, ao lado das ocorrências, mostra: quem dispara o evento, do que ele precisa, o que ele define, o que ele dispara?

- Abra uma linha com a setinha para ver os pontos relacionados, com arquivo e linha. Um clique em uma linha mostra o trecho do código embaixo.
- “⚠ nenhum local encontrado” é uma pista, não uma prova: algumas coisas o próprio jogo define.
- **incluir itens menores** mostra tipos de império, efeitos e coisas assim. No topo, você pode digitar qualquer ID de evento.
- A lista completa fica, para cada caso, em `abhaengigkeiten_<Event>.csv` na pasta de depuração.
- São lidos o mod sem alterações e o jogo base (vanilla), não o seu mod de teste.

Pouco espaço: em telas pequenas, primeiro os textos de ajuda e depois a prévia da imagem se recolhem sozinhos, e depois a coluna esquerda pode ser rolada. **ⓘ** e **▾ Prévia** ligam e desligam os dois à mão. As linhas entre a descrição e os resultados podem ser arrastadas, e um duplo clique nelas as volta ao lugar.

Um clique em um resultado mostra só esse lugar. **← Todas as ocorrências** acima (ou Esc) leva de volta ao texto completo, para onde você estava lendo.

### Continuar para o relatório

**Continuar para o relatório** leva ao terceiro passo. Se o caso já foi relatado, no topo aparece **💬 Desenvolvedor …**, e depois dele se há uma mensagem esperando ou se você deve retestar ([seção 8](#8-respostas-dos-desenvolvedores)).

### Procurar bugs parecidos

**🔁 Achar bugs parecidos** (acima dos resultados) procura em todo o mod outros erros do mesmo tipo. Por enquanto há um tipo: marcadores em textos cujo alvo nunca é salvo, por ex. `[ziel_x.GetName]` sem `save_event_target_as = ziel_x`.

- É uma suspeita, não uma prova. Em cinza está o que provavelmente é inofensivo ou já tem um caso.
- Achados com a mesma causa ocupam uma linha só e viram um único rascunho. Embaixo aparece quantos serão criados. Para o que já é conhecido, não é criado nenhum.
- **Aviso** diz o que mais existe no script sobre o nome: definido só como flag, salvamento comentado, um nome parecido (erro de digitação?).
- Em “Relatórios”, os rascunhos aparecem como **achado automaticamente**. Nada é relatado sozinho. No menu do botão direito, dá para excluir todos juntos, e o que foi relatado continua.

## 3. Relatório de bug

Área **🐞 Caso**, passo **Relatório**. No meio estão os campos em quatro blocos: “Caso”, “Onde e quando”, “Partida” e “PC”. Em uma janela estreita, há menos colunas. À direita você vê o que ainda falta e a postagem pronta.

1. **⇦ Trazer do caso** traz título, evento, problema (seu texto), save e captura de tela. Os fatos confirmados ficam aqui em **Ocorrências**, porque estão em alemão.
2. Preencha os campos em inglês.
   - **Tipo de bug** (opcional): texto, evento, travamento, balanceamento ou gráfico. Aí aparecem só os campos necessários; **▸ Mais campos** mostra o resto. O que já está preenchido continua visível.
   - **Império**: depois da primeira letra aparecem sugestões, primeiro dos seus casos, depois dos seus saves, depois os impérios do mod. Você também pode escrever livremente.
   - Além disso: ano, mapa (1400+ Map, 1400+ Map with borders ou 3K Map), “O quê / onde”, “Responsável”, última ação e último evento.
   - **Save iniciado com** é a versão do mod com que a campanha começou. Ela é lida da pasta .git da beta (onde fica o histórico do mod), as últimas 6 versões.
   - **Configurações da partida**: a ferramenta lê do save: dificuldade, agressividade da IA e tudo o que foge do padrão, também as configurações do mod como “Canon Mode”. **⚙ Todas …** mostra o resto. Os nomes estão em inglês, como no jogo.
   - **Modo de jogo** é um jogador ou multijogador. A ferramenta lê isso do save, e você pode mudar.
   - **Sistema operacional** é preenchido pela própria ferramenta, por ex. `Windows 11 25H2`; no Linux, também o ambiente gráfico e se o Stellaris roda direto ou pelo Proton. Jogou em outro PC? Então mude no campo.
   - **Stellaris de** indica a loja: Steam, GOG, Microsoft Store / Game Pass ou other. Se a ferramenta não tiver certeza, o campo fica vazio. No relatório vai só o nome da loja, nunca a pasta.
   - **Placa de vídeo** e **Memória RAM** entram sozinhas no relatório em travamentos e erros gráficos; nos outros casos, com a caixa **No relatório**. Se houver várias placas, escolha a que o Stellaris usa, a ferramenta memoriza. No Linux, você mesmo informa a placa. A ferramenta não lê números de série nem nomes de PC.
   - O bloco “PC” pode ser recolhido, e ao lado aparece um resumo do que tem dentro. Tudo vai junto mesmo assim. Se faltar ali o sistema operacional, o modo de jogo ou uma placa de vídeo desejada, ele se abre sozinho.
   - **Precisa de um novo jogo**: marque se uma correção não tiver efeito em um save em andamento, veja a [seção 11](#11-versões-do-mod).
3. Escreva os textos.
   - O resumo ou pergunta para os desenvolvedores são de uma a três frases: o resultado e o que você quer saber. Ele sempre aparece inteiro no topo da postagem.
   - **Possível causa** só se você puder comprovar. Se nenhuma correção foi testada, escreva uma pergunta curta ao desenvolvedor e desmarque a caixa **Correção testada no mod de teste**.
   - Problema e causa aparecem no fórum como uma caixa (caixa de marcar **Problema e causa em uma caixa**).
4. **Tags** são as etiquetas no fórum. A ferramenta sugere as adequadas a partir do tipo de bug, evento, “O quê / onde”, causa e arquivos encontrados. Se ela não reconhecer nenhum tema, fica só “Bug”. Com **🏷 Alterar …** você escolhe, e a sua escolha fica. **Concluído** aceita o que está marcado, mesmo a sugestão sem mudanças. Esc só fecha. O Discord permite cinco por postagem, e “Open” conta.
5. Anexe o que ajuda: saves, capturas de tela, `error.log` e o **Trecho do game.log** (linhas com o ID do evento, automático). As imagens da caça a bugs entram sozinhas quando você abre a aba, também as anexadas depois. Se você mudar a lista aqui, ela fica assim; para pegar mais, use **Do caso**. ✕ tira uma imagem só do relatório; na caça a bugs ela continua.
6. Olhe o semáforo à direita, acima da postagem. Ele não bloqueia nada.
   - Laranja: falta algo necessário (título, problema, versão do mod; em “Crash”, o relatório de falha), ou ainda há texto em alemão.
   - Cinza: faltam save, captura de tela, passos para reproduzir ou o resumo, ou já existe um caso sobre isso.
   - Verde: pronto.

### Travamento

**💥 Anexar travamento do Stellaris …** aparece em travamentos e erros gráficos. Quando trava, o Stellaris cria uma pasta em `crashes`, ao lado da pasta `logs`. Na janela, a mais nova já vem selecionada, e as mais antigas ficam abaixo. Nada é anexado antes do seu clique. Se o travamento for mais antigo que o seu save ou tiver mais de um dia, aparece um aviso.

A pasta entra no relatório como um `.zip`, sem nome de usuário, nome de jogador e dispositivos de áudio. O seu original fica como está. `minidump.dmp` sempre fica de fora: ele contém a memória RAM, inclusive com nomes. Se algo for grande demais para o Discord, fica de fora, e a barra de status embaixo diz o quê. Com a tag “Crash”, o relatório de falha faz parte. Se o Stellaris não criou nenhum, marque a caixa **Não há relatório de falha**.

### Bug, sugestão ou pergunta?

Se o seu texto parecer dizer que algo apenas não foi implementado (“ainda falta”, “muito pouco”, “not implemented”), aparece acima da postagem um aviso com três botões: **É um bug, relatar**, **💡 Como sugestão** (abre a prévia de uma sugestão) e **Como pergunta** (coloca “Question: ” antes do título em inglês). Ele não bloqueia nada e, depois da sua escolha, não volta neste caso. Ele também aparece na prévia do repo de relatórios.

### Dados privados

- Se textos, logs ou arquivos CSV tiverem um caminho como `C:\Users\Name\…`, ele entra no pacote como `C:\Users\<user>\…`. Isso vale também para `/home/Name/…` no Linux e para pastas com o seu nome de usuário em outro lugar, por ex. `D:\Eigene\Name\…`. O nome do PC vira `<pc>`. Os originais ficam como estão.
- No final, a ferramenta verifica se o seu nome de usuário ainda aparece em algum lugar do pacote, também em `.zip` e saves, e diz qual é o arquivo. Você mesmo precisa mudar.
- No pacote, nos complementos e no repo de relatórios, as imagens se chamam `picture_1.png`, `picture_2.png` e assim por diante. Se você citar uma delas pelo nome no relatório, aparece o nome novo. Os originais mantêm o nome. A ferramenta não confere o que aparece nas capturas de tela.
- No pacote, os saves são cópias sem nomes de jogadores; o original fica como está. Se um save tiver uma estrutura incomum, ele não entra no pacote. A ferramenta avisa e oferece a página que tenta fazer isso no navegador. Em um save que você só indica por link, os nomes ainda estão lá.
- Se o save já estiver em um caso relatado com link, aparece abaixo dos saves “Não envie de novo, só ponha o link”. Se marcado, a postagem leva o link e o arquivo não entra no pacote. A comparação é pelo conteúdo, não pelo nome.

## 4. Discord

Você entra no servidor do Discord do mod com o convite [discord.gg/pdg](https://discord.gg/pdg). **↗ Fórum**, acima da prévia, abre o fórum de erros, conforme a edição do caso: “stnh-beta-forum” ou “stnh_bugs_forum”.

1. Aperte o botão **▶ Passo** na ordem e cole cada item no Discord (Ctrl + V): palavras de busca (conferir duplicatas) → título → mensagem 1 → anexos → outras mensagens como resposta. Os anexos também entram com Ctrl + V, todos de uma vez (o Discord aceita 10 arquivos por mensagem). O próprio passo cria a pasta do pacote. O botão espera os 5 segundos de bloqueio do fórum.
2. Marque as tags que o último passo indica, por exemplo “Open”, “Bug”, “Event”.
3. Preencha o campo **Link da postagem:** (no Discord: clique com o botão direito na postagem → Copiar link). Com isso, o caso fica como “relatado”. Depois, você pode marcá-lo como confirmado, corrigido ou rejeitado. **↗** abre a postagem no app do Discord ou, sem o app, no navegador. Com Enter no campo, abre logo a prévia do [repo de relatórios](#10-repo-de-relatórios), se **Também no repo de relatórios** estiver marcado.
4. Casos relacionados com a mesma causa (por ex. o mesmo padrão em outros eventos) vão como resposta na postagem que já existe, não como relatório novo.

**⌨ Com a tecla F8**: marque a caixa e fique no Discord: F8 → Ctrl + V → F8 → Ctrl + V … Uma janelinha no canto superior direito mostra o que está copiado no momento, e também avisos, por ex. quando há mais de 10 arquivos. Depois do último passo, F8 libera a tecla. Enquanto a caixa estiver marcada, F8 não funciona em nenhum outro programa, nem no Stellaris. Outra tecla: no arquivo `einstellungen.json`, em `discord_hotkey`, por ex. `Strg+Alt+N`.

**Relatório longo: post curto, resto como arquivo**: se o relatório não couber em uma mensagem, a postagem leva uma versão reduzida e o texto completo vai anexo como `report_details.md`. O resumo sempre fica inteiro; só o problema e a causa são cortados. Uma correção longa fica no anexo, e a postagem aponta para ele. Sem marcar a caixa, o texto é dividido em várias mensagens.

**Usar o Discord** em **⚙ Configurações** → **Relatórios** desliga tudo isso. Então só se relata no [repositório de relatórios](#10-repo-de-relatórios), também adendos e novos testes. Os links que já estão nos seus casos ficam. Os desenvolvedores também podem desativar o Discord para todos; isso aparece então uma vez no alto da janela. Se foi você que definiu a marca, vale a sua escolha.

Se o aplicativo do Discord não fizer nada ao abrir uma mensagem, clique com o botão direito no botão e escolha **↗ Abrir no navegador**. Para mudar de vez, use **Abrir mensagens em** nas configurações.

## 5. Erros do log

Área **🔬 Verificar o mod**, **📄 Erros do log**. **▶ Avaliar** lê os erros que o próprio Stellaris grava no `error.log`. A lista também inclui as cópias de `logs\backup`.

- Mensagens do mesmo tipo ficam em uma linha, com quantidade, arquivo e linha. Abra para ver cada uma.
- **Só novos** (vermelho): não existiam na versão anterior do mod. A comparação só funciona quando a ferramenta conhece logs de duas versões do mod. Números de linha, números e nomes de impérios e frotas não contam. Se a lista estiver vazia só por causa dessa caixa, isso é avisado ali, com o botão **Mostrar tudo**.
- **Só com local no script** oculta mensagens sem arquivo.
- “Não apareceu mais” não quer dizer que certamente foi corrigido: alguns erros só acontecem em certas partidas.
- **→ Criar caso** transforma a linha escolhida em um caso, com mensagem, trecho do código e log anexados. A ferramenta não cria casos sozinha. Se já existir um, o status dele aparece na coluna **Caso**.
- Com um mod de teste no playset (a lista de mods no launcher), os erros dele também aparecem no log.

## 6. Gerenciar relatórios

O salvamento é automático: pouco depois de você digitar, após a busca, ao gerar o pacote, ao carregar outro caso e ao fechar. A lista de casos no alto da área “Caso” mostra “último” e “criado”, e o caso carregado está marcado com “◀ atual”. Você pode trocar de caso enquanto a busca está rodando: o resultado vai para o caso em que ela foi iniciada.

### A visão geral

A área **📋 Relatórios** mostra todos os casos em uma tabela. No papel “Desenvolvedor”, ela se chama **✅ Tarefas**, veja [Tarefas para desenvolvedores](#tarefas-para-desenvolvedores).

- No topo, filtre por status ou tag, ou busque; em cada título de coluna adequado, o **▾** também filtra por vários valores ao mesmo tempo. As listas no topo mostram a mesma coisa; se não couber, aparece “vários”. As perguntas em aberto também podem ser filtradas em “Título”. Um clique em um título de coluna ordena.
- Um duplo clique abre o caso. Um caso arquivado volta para a lista.
- Os arquivados ficam ocultos. O botão à direita, acima da tabela, diz quantos são e os mostra até o próximo início, também nos resultados da busca. Em **⚙ Configurações**, você pode exibi-los com **mostrar sempre**.
- Se houver casos selecionados (vários com Ctrl ou Shift + clique), aparece acima deles uma barra com tudo o que dá para fazer com eles: **Definir status:**, **🏷 Tags …** e **⧉ Unir …**. Mais rápido com o clique direito → **🏷 Mudar status**: um clique muda o caso. Se ele está no repo de relatórios e você tem permissões lá, o status vai na hora, público, para lá, a última linha do menu avisa antes. **↩ Desfazer** fica depois um momento no topo da janela.

### Status

Entre parênteses está o nome no fórum, que também aparece ao passar o mouse:

- rascunho, pronto, relatado (Open), confirmado, aceito (To be Fixed)
- corrigido no desenvolvimento (Fixed in Dev), reteste, por favor (Pending Beta Testing)
- corrigido em parte (roxo, não existe no fórum), testador diz: corrigido (verde claro, no fórum também Pending Beta Testing)
- funciona como previsto (Working as Intended), erro do usuário (User Error), corrigido e rejeitado (Closed)

“pronto” quer dizer: o relatório está pronto e só falta colar. Unir não muda esse status; com o link, ele vira “relatado”. “corrigido” é para o encerramento pela equipe e continua podendo ser escolhido à mão. Casos antigos não têm status até você escolher um no passo “Relatório”.

### Tarefas para desenvolvedores

Você trabalha no mod? Escolha no canto superior direito o papel “Desenvolvedor”, e então **✅ Tarefas** mostra em sequência os relatórios abertos do repo de relatórios: o pior no topo, depois os travamentos. No alto, você filtra por área e por quem está trabalhando nele.

![“Tarefas” no papel Desenvolvedor: à esquerda os relatórios abertos com status e gravidade, à direita o selecionado com o trecho no código e os botões](../en/bilder/fortgeschritten_2.png)

- À direita está o relatório selecionado: trecho no código, como reproduzir, save e problema. **Próximo ▶** segue adiante.
- **🙋 Eu assumo** avisa a todos que você está trabalhando nele. Se alguém foi mais rápido, nada é enviado, e aparece quem foi. **↩ Liberar de novo** desfaz isso.
- **❓ Pergunta …**, **✔ Corrigido em desenvolvimento** e **Intencional** definem o status correspondente. A seleção **Gravidade** diz quão sério é o erro. Depois, **↩ Desfazer** aparece por um instante no alto da janela.
- Tudo isso é um comentário público com o seu nome do GitHub. Para isso você precisa estar conectado e ter permissões no repo de relatórios. Para só olhar, não precisa.
- **🌐 Buscar como caso …** cria um caso próprio a partir dele, **↔ Comparar o lugar** mostra o trecho em duas edições do mod.

### Tags para muitos casos

**🏷 Tags …** muda todos os casos selecionados de uma vez. **Usar sugestão** dá a cada caso sem tags a própria sugestão; as tags existentes ficam. Na tabela há uma coluna e um filtro para isso. A lista de tags fica em **⚙ Configurações**.

### Unir

Se vários rascunhos tiverem a mesma causa, selecione-os e clique em **⧉ Unir …** (também pelo botão direito). A prévia mostra o resultado, com um + antes dos anexos novos. No topo você escolhe o **Caso principal**, que mantém título e relatório. Descrições, tarefas, imagens, saves e arquivos dos outros são somados, o que é igual só uma vez. Os outros ficam depois, sem mudanças, no arquivo, e em “Local” aparece em qual caso entraram. Um clique em “Abrir caso” os traz de volta. Os pontos do plano de teste passam a apontar para o caso principal. Uma análise antiga continua legível. **⚙ Comparar configurações …**, com o botão direito em vários casos marcados, mostra se foram jogados com as mesmas configurações. É uma pista, não uma causa.

### Arquivo e exclusão

- Botão direito em “Relatórios”: mova casos para o arquivo ou exclua, também vários de uma vez. Casos excluídos vão, com a pasta do caso, para a lixeira do Windows. Antes, vem uma pergunta com todos os títulos; nos casos relatados, com alerta. O log de depuração e a pasta do relatório de bug ficam.
- **Mais**, **🗄 Mover para o arquivo …** na caça a bugs move casos para o arquivo (`faelle\_archiv`): Sim = caso selecionado, Não = todos menos o atual.
- **🗑** na caça a bugs descarta o caso aberto: depois de uma confirmação, vai para a lixeira; nos casos relatados, com alerta. Se ele nunca foi salvo, só os campos são esvaziados.

### Onde ficam os casos

Para cada caso há um arquivo `faelle\<Anlagezeit>.json` e uma pasta `fallordner\<Fall-ID>`. Imagens e saves são copiados para lá assim que você os anexa. Assim, o estado fica guardado, mesmo que o jogo sobrescreva um salvamento automático. Se você tirar um anexo, a cópia também some. O mesmo save em muitos casos ocupa espaço só uma vez: as pastas dos casos compartilham o arquivo. Ele só some com o último caso que precisa dele. Cópias de versões antigas são unidas, depois de uma pergunta, por **💾 Unir saves idênticos** (em **⚙ Configurações**).

## 7. Reteste e complemento

### O que devo retestar?

**🔁 Pode retestar?** (área Relatórios, só na beta, depois de cada versão nova) mostra os casos relatados e confirmados cujos arquivos mudaram desde o relato. “ele mesmo mudou” quer dizer: exatamente esse evento, objeto ou texto. “só o arquivo mudou” quer dizer: outra coisa no mesmo arquivo. Casos com o status “reteste, por favor” também aparecem ali: se o erro sumiu, “Retestado” os transforma em “testador diz: corrigido”; senão, voltam a “confirmado”. Um caso só aparece de novo se algo mudar mais uma vez depois do reteste.

### Registrar o resultado

**🔁 Retestado …** existe nos casos relatados, no relatório de bug e em “Relatórios”, onde também está no botão direito.

- Confira a versão do mod, escolha o mapa (vazio, se não importar), marque **em um novo jogo** se precisar e escolha **✓ Está corrigido** ou **✗ O problema continua**. **＋ Outro mapa** cria uma segunda linha com resultado próprio.
- Embaixo, escreva o que é novo ou diferente, se quiser com imagem ou save. O complemento em inglês se monta sozinho.
- **✓ Registrar**, **📋 Copiar** e **🌐 Ao repo de relatórios** gravam o resultado no caso. Ao lado de “✓ Registrar” aparece antes qual status vai resultar: se tudo estiver corrigido, “testador diz: corrigido”. Se funcionar em um mapa e não em outro, “corrigido em parte”, seguido de “2 de 3 corrigidos”. Se o caso já estava mais adiante e o problema continua em todos, volta a “confirmado”.
- Para cada mapa conta o último reteste com a mesma versão do mod, mesmo ao longo de vários dias. Quando entra o último mapa que faltava, o caso fica verde claro. Em “Relatórios”, você vê os mapas ao passar o mouse sobre o status.
- No topo estão todos os retestes e qual mapa ainda falta nesta beta.

### Complemento

**➕ Complemento …** (nos mesmos lugares, só em casos relatados): você notou mais alguma coisa depois? Escreva em **O que há de novo?**, se quiser com local, imagem ou save. O relatório e o status ficam como estão.

- Embaixo está o texto em inglês, que você pode mudar. Neste nível, o seu texto aparece sem tradução.
- **📋 Copiar** é para o fórum. Copiar ainda não é enviar: depois, marque **está no fórum**. **🌐 Ao repo de relatórios** aparece quando o caso tem um relatório lá. Depois de uma confirmação, o texto vai para lá como comentário, e a ferramenta marca a caixa sozinha. O que já está no fórum há muito tempo, você pode registrar aqui e marcar logo.
- Os saves saem só como cópia sem nomes de jogadores, tanto se você copiar para o Discord quanto se enviar ao repo de relatórios. Se os nomes não puderem ser removidos com segurança, o save não vai junto, e a janela diz qual é.
- Em “Relatórios”, a coluna **Complementos** mostra o que foi acrescentado: “➕ 1” é um complemento, “🔁 1” um reteste. O que ainda não foi repassado aparece com “aberto”. Dá para filtrar por isso, também no topo em “Status”. Na janela, o mesmo aparece na coluna **Tipo**.

## 8. Respostas dos desenvolvedores

Se um desenvolvedor escrever no fórum embaixo da sua postagem, cole o texto dele em **💬 Desenvolvedor …**. O botão está no alto da área “Caso”, assim que o caso é relatado, no passo “Relatório” ao lado de “Status do caso” e em “Relatórios” para o caso selecionado, onde também está no botão direito. Se a equipe fizer uma pergunta no repo de relatórios, “1 pergunta” aparece no “Início”: um clique traz a pergunta para o histórico. Entre parênteses está o número de mensagens. Assim o caso ganha um histórico: à esquerda todas as mensagens, à direita a selecionada.

- **Isto é:** escolha que tipo de mensagem é: Pergunta, Bug confirmado, Correção confirmada, Já implementado, Removido, Favor testar, Intencional, Não é bug, é uma sugestão ou Só para sua informação. Embaixo aparece o que acontece em seguida. Se a mensagem citar só uma parte das chaves do caso, isso também aparece antes de você mudar o status.
- Se outro status combinar, ele aparece embaixo, e com **Usar este status** você o muda. Ele nunca muda sozinho. No topo da janela você também o vê e altera, é o mesmo do relatório de bug. Ao lado está o nome no fórum, por exemplo “reteste, por favor · Pending Beta Testing”.
- Escreva a sua resposta você mesmo. **📋 Copiar resposta** a coloca na área de transferência, e a mensagem passa a contar como respondida. Nada é enviado sozinho.
- “Não é bug, é uma sugestão”: aparecem dois botões. **💡 Continuar como sugestão** muda o caso para “funciona como previsto” e abre a prévia da sugestão, ou a sugestão que já existe. **Só criar uma sugestão** deixa o status como está, se só uma parte for o caso. O caso continua com link e histórico. Em “Relatórios”, o status mostra “→ Sugestão”, e na sugestão **↗ Caso dela** leva de volta. Nada é enviado. Se o caso estiver no repo de relatórios e você tiver permissão lá, aparece também **🌐 Marcar também como sugestão no repo de relatórios …**: depois de uma prévia, chega lá o comentário “Kind: Suggestion”, e o relatório vira uma sugestão.
- **🗑 Excluir**, acima da mensagem (ou Delete no cartão dela), remove só essa, depois de uma confirmação. **↶ Desfazer** a traz de volta enquanto a janela estiver aberta.
- Em “Relatórios”, há 💬 antes de cada caso com mensagens, e um clique abre o histórico. 💬❓ quer dizer: uma pergunta espera resposta. O filtro **pergunta em aberto** mostra só essas. As outras mensagens não esperam resposta.
- O nome do desenvolvedor fica no seu PC, não vai para nenhum pacote nem consulta.

## 9. Sugestões

**💡 Nova sugestão** (em “Relatórios”, no modo iniciante e na caça a bugs como **💡 Não é bug? Nova sugestão**) serve quando algo não é um erro, por ex. manutenção alta demais.

- Três campos por ponto: Como é agora? O que eu sugiro? Por quê? Em inglês, por favor. **＋ Ponto** junta mais, também ao longo de vários dias. O salvamento é automático, e um duplo clique em “Relatórios” abre a sugestão de novo.
- Resolvido? Desmarque **na postagem** ou apague o ponto com ✕.
- **📊 Receitas de um save …** insere uma linha por recurso, também várias de uma vez. Os nomes são os do seu império, por ex. `sr_crew` se chama “Bio-Forms” nos Undine.
- O botão **▶ Passo** copia primeiro o título, depois a postagem. Com a caixa **⌨ Com a tecla F8**, isso funciona sem sair do Discord. **Textos em caixas** pode ser desligado. Depois de copiar, aparece o que fazer em seguida: enviar, criar um tópico se quiser, colar o link.
- No topo aparece em qual canal ela vai: beta em `stnh_beta_suggestions`, versão pública em `stnh_suggestions`. Isso continua assim, mesmo que você troque depois.

**💡 Deste caso …** (caça a bugs) transforma o caso aberto em uma sugestão. **Copiar os textos do caso** copia a descrição e o relatório para os três campos. Primeiro leia e altere a prévia, depois aceite. O caso continua, e depois o mesmo botão abre a sugestão dele. O mesmo funciona em “Relatórios” com o botão direito em um caso: **💡 Transformar em sugestão …**. Se o caso ainda for um rascunho, a ferramenta pergunta uma vez se ele deve ir para o arquivo.

## 10. Repo de relatórios

O [repo de relatórios](https://spock55000.github.io/stnh-reports/) é a coleção pública de relatórios no GitHub. O caminho pelo Discord continua ao lado.

### Relatar um caso

A caixa **Também no repo de relatórios** fica ao lado de “Precisa de um novo jogo”. Com ela marcada, a prévia se abre assim que você colar o link da postagem e apertar Enter. Senão, abaixo do link aparece “Está no fórum. Também no repo de relatórios?” com **🌐 Prévia e relatar …**. A mesma janela é aberta por **🌐 Relatar no repositório de relatórios …**, abaixo da pasta do pacote. O login e o envio funcionam como no [guia para iniciantes](anfaenger.md#por-fim-o-repo-de-relatórios). Além disso:

- Nunca digite um código que outra pessoa mandou para você. O acesso fica no cofre de credenciais do Windows, e **Sair do GitHub** o apaga.
- Antes de criar, a ferramenta verifica no GitHub se essa postagem já tem um relatório. Se tiver, ela não cria outro e só guarda o link. Se a verificação falhar, nada é relatado. Depois, o caso mostra “✓ No fórum e no repo” com os dois links.
- Se outra pessoa escreveu o relatório que está atrás do seu link, a ferramenta pergunta: é você? Um “Sim” guarda o nome se o relatório veio do Discord e nunca mais pergunta. Se for só o mesmo erro, o caso continua ligado a ele. Se o link estava errado, o caso volta a ser um rascunho. Até você responder, nenhum status vai para lá. Seus nomes ficam em **⚙ Configurações** → **Relatórios**, em **Seu nome em relatórios antigos**.
- Se o caso já estiver além de “relatado” e você tiver permissão no repo, o status também vai, se quiser, como comentário. A placa de vídeo e a memória RAM vão junto se estiverem no relatório de bug.
- Depois de relatar, a janela mostra quais arquivos você ainda precisa anexar, com botões para a pasta e o relatório. Arraste-os no navegador para um comentário e marque **anexado**.
- Os saves já estão na pasta como cópias sem nomes de jogadores, compactados em .zip, porque o GitHub não aceita .sav. Se um save tiver uma estrutura incomum, a ferramenta não faz uma cópia limpa e indica a página [files.html](https://spock55000.github.io/stnh-reports/files.html). Os logs vão sempre por essa página. Um despejo da memória RAM (`minidump.dmp`) nunca vai junto.
- A ferramenta anexa as imagens sozinha quando o programa GitHub CLI (`gh`) está presente em uma versão recente e você tem permissão para escrever no repo. Cada imagem pode ser vista e desmarcada antes. Senão, elas entram na lista também.
- **📎 Enviar arquivos depois …** (em “🔄 Comparar”, em “Só com você”) mostra todos os relatórios em que ainda faltam arquivos.

### Comparar

**🔄 Comparar** (no topo de “Relatórios”) compara os seus casos com o repo de relatórios, só lendo. A correspondência é feita pelo link da postagem.

- **Novos relatos no repositório**: busque os selecionados, também vários de uma vez. Se aparecer depois “Talvez o mesmo que”, trata-se do mesmo evento ou da mesma chave.
- **Estados mais novos no repositório**: lá algo mudou, no seu PC não. **Aceitar todos** os aplica no seu PC, **↩ Desfazer** volta atrás. Em **Diferente dos dois lados** está o que mudou dos dois lados, só então você precisa decidir. O mais avançado dos dois é sugerido.
  - **O do repo** adota o status de lá. **Manter só aqui** não muda nada no repo, e a ferramenta só pergunta de novo quando um lado mudar. **Depois** adia para a próxima comparação. Com a caixa **Mostrar já decididos**, uma linha volta.
  - **🌐 Enviar o meu ao repo …** também funciona para vários selecionados: uma janela mostra todas as linhas com o status antigo e o novo. Só o clique ali escreve os comentários, um depois do outro, com uma pequena pausa. **Parar** funciona a qualquer momento. Se vier um erro, ela para sozinha e diz o que já saiu. Para isso, você precisa estar logado no GitHub e ter permissão no repo de relatórios, senão aparece o motivo.
  - O mesmo existe no caso: se o repo tiver outro status, aparece no relatório de bug **🌐 Passar o status ao repo também …**.
- **Respostas da equipe**: comentários que a equipe escreveu nos seus casos no repo de relatórios. **💬 Pôr no histórico** adiciona os selecionados ao histórico com o desenvolvedor, com nome, data e um preenchimento prévio em “Isto é:”. **Não é necessário** os oculta. Cada comentário aparece só uma vez. Os seus, os do bot e linhas puras como “Status: Fixed” não aparecem aqui, e o status não muda sozinho. O mesmo vale para suas sugestões; lá elas ficam depois em **💬 Respostas**.
- **Só com você**: casos relatados que faltam lá. **🌐 Relatar …** abre o caso com a prévia. **🌐 Relatar todos os que faltam …** mostra uma lista de todos os casos com postagem no Discord, ou só os selecionados, se você marcar vários e clicar em “Relatar …”. Um clique em uma linha mostra exatamente o texto que ficará público. Onde algo chama atenção (restos em alemão, seu nome de usuário, talvez já existente), a caixa não vem marcada. Só **🌐 Relatar 12 publicamente** (o número é o dos marcados) os envia, um depois do outro, com uma pequena pausa. **Parar** funciona a qualquer momento, e a próxima vez continua com o resto. Aqui também a ferramenta confere, antes de cada relatório, se ele já existe.
- **Excluído do repositório** aparece quando um dos seus relatórios não existe mais lá. Para cada caso escolha **Desvincular do relatório**, **Relatar de novo …**, **Deixar assim** ou **🗑 Caso para a lixeira …**. Nada muda sozinho, e nada mais é enviado a relatórios excluídos. Depois de soltar, a ferramenta pergunta se o caso também deve ir para a lixeira.
- Depois, em “Relatórios”, as colunas **Nº no repo** e **De** mostram o que está lá. O nome fica nessa lista, não entra em nenhum caso, pacote ou consulta a uma IA. Se o repo já conhecer um evento, isso aparece no relatório de bug, abaixo do semáforo.
- Ao iniciar e depois a cada 30 minutos a ferramenta olha sozinha, só para ler. O botão mostra então um número. Em **⚙ Configurações** → **Relatórios** você desliga isso (**Procurar novos relatórios ao iniciar**) ou muda o intervalo (**Depois olhar de novo a cada**). Nada entra nos seus casos até você clicar. Se outra pessoa mudou o status lá, ele aparece nesta lista com 🌐 na frente. A ferramenta também olha ao abrir a lista, no máximo a cada cinco minutos.
- Para desenvolvedores: se você abrir um relatório que ainda está em “Aberto”, ele pode passar sozinho para “Visto” no repo de relatórios, visível para todos. Na primeira vez a ferramenta pergunta. Depois, **↩ Desfazer** aparece todas as vezes, e em **⚙ Configurações** → **Relatórios** há um interruptor. 👀 mostra em “Relatórios” e na comparação o que alguém da equipe já viu.

### Um relatório ainda está atual?

**Ainda atual? …** mostra em uma janela grande se mudaram os locais que um relatório cita: à esquerda os locais, à direita “Antes” e “Agora” lado a lado, com as mudanças em cores e com sinais. O botão está na comparação, no grupo de testes e com um clique direito em casos com relatório. Em casos sem relatório e nas ocorrências, o mesmo caminho se chama **↔ Comparar com outra versão**. É só uma comparação, sem IA, e o resultado fica no seu PC. Mudado não quer dizer resolvido: se um bug sumiu mesmo, só o jogo mostra, e para isso existe **✅ Para o plano de teste**. Se a edição relatada não estiver no seu PC, você escolhe outra no alto. Quando chega uma nova beta, uma faixa no alto da janela oferece verificar de uma vez todos os relatórios abertos. À mão, isso se faz na comparação com **Quais relatórios a nova beta afeta? …**, também para relatórios não buscados.

### Buscar um caso

**🌐 Buscar caso …** (no topo de “Relatórios”) abre um relatório do repo de relatórios como um caso seu: informe número ou link, veja, **Criar caso**. Título, textos, tags, versão, mapa, império, status e link vêm junto.

- A ferramenta só baixa anexos e imagens se você concordar. Antes, mostra nome e tamanho. Só baixa do GitHub e só o que é conhecido como imagem, texto, arquivo compactado ou save.
- Se já houver um caso para esse relatório, ele pode ser completado, se você quiser: recebe só o que falta, e os seus textos ficam.
- O texto é de outras pessoas, e o caso também diz isso. Só há leitura, nada é enviado.

## 11. Versões do mod

A área **🔄 Versões** mostra o que é diferente entre duas edições do mod. Para **A** e para **B** há uma seleção cada, que abre uma lista: todas as edições das suas configurações e, abaixo de cada uma, as versões dela com número e data. No alto você digita parte do nome, da versão ou da data para procurar. **▶ Comparar A com B** mostra o que é diferente em B em relação a A, só leitura. **⇄ Trocar** inverte os dois, **🕘 Recentes** traz de volta um par anterior. Para isso não é preciso uma beta.

- Se uma pasta tem histórico Git, as últimas cinco versões dela estão na lista, **Mostrar as mais antigas …** mostra mais. Se chegou uma nova beta, ela já aparece sozinha contra a que você conhece. Se você mesmo mudou algo na pasta, ela aparece como “com alterações suas”. Sem Git há só a pasta, e a ferramenta compara arquivo por arquivo.
- Se A for mais nova que B, a ferramenta avisa, mas não impede você. Se as duas forem iguais, o botão fica cinza. Se não houver nada para escolher, **⚙ Informar pastas …** leva à lista.
- **📋 Resumo …** copia uma versão curta em inglês, por exemplo para o Discord: o que é novo, o que está corrigido segundo o status e o que por enquanto só existe no desenvolvimento. Se um lado não é público, a ferramenta pergunta antes.
- Os relatos do repositório que citam um lugar alterado aparecem com o número. Alterado não quer dizer corrigido, só o status diz isso.
- A comparação é por eventos, objetos de script e chaves de texto, não por linhas. Um clique mostra antigo e novo.
- O que testar primeiro? Eventos, mapas e tudo o que já tinha relatórios ficam no topo. **✅ Levar para o plano de testes …** transforma isso em pontos do plano de testes, e antes você escolhe. A partir do estado de desenvolvimento não dá, de propósito.
- **Falta texto** mostra objetos novos sem texto em inglês ou alemão. Se a fonte tem histórico Git, um clique na linha mostra também quando o arquivo foi alterado pela última vez.
- **Afeta** mostra no topo o que pertence aos seus casos (também arquivados): talvez um erro tenha sido corrigido. Se houver um relatório sobre isso no repo, o número e o título aparecem ali, e um clique duplo o abre. Para ver, abre-se sempre o site, e com um clique direito também o GitHub.
- Novo jogo? Algumas mudanças não têm efeito em um save em andamento. Em mapas aparece “Precisa de novo jogo”; em impérios predefinidos, sistemas iniciais, origens e eventos que rodam só no começo do jogo, “Provavelmente precisa de novo jogo”. O segundo é uma suposição. Se não aparecer nada, a ferramenta não sabe. No caso, existe para isso a caixa **Precisa de um novo jogo** (relatório de bug e “💬 Desenvolvedor …”). Em “Relatórios”, aparece então 🆕 antes do status.
- Quando o Fork baixa uma beta nova, a ferramenta avisa no log e lê os arquivos do mod de novo.

## 12. Plano de teste

**✅ Plano de teste**, na área **🧪 Testar**, abre uma janela própria com os pontos que você quer conferir nesta rodada. Ela pode ficar em outro monitor, mesmo com a ferramenta minimizada.

### Trazer pontos

- **🌐 Planos dos desenvolvedores …** baixa planos de teste em aberto da página do repo de relatórios: escolha, veja, importe. Estado e notas ficam se você baixar o plano de novo depois. Um plano nunca muda os seus próprios pontos, mesmo que tenham o mesmo nome. No ponto aparece de qual plano ele vem. Ela só acessa a internet depois do seu clique, só para ler e só essa página, sem login e sem informações sobre você ou seu PC.
- **🧪 Grupo de testes …** mostra quem está testando qual ponto destes planos. **✋ Eu testo isto** pega um ponto e o leva para o seu plano de testes, **↩ Devolver** o libera. **Resultados do meu plano de testes** reúne o que você marcou lá. Embaixo você vê exatamente o que sai, e só **🌐 Enviar publicamente** envia como seu comentário sob o plano. Para isso você precisa ter feito login no GitHub. Ninguém fica de fora, e depois de 14 dias sem notícias um ponto fica livre de novo. Se a lista estiver vazia, ali consta o motivo. Se um ponto vier de um relatório, um clique duplo o abre. Abaixo da tabela, **↗ Ver relatório**, **↗ Ver plano** e **Abrir meu caso** abrem o que pertence ao ponto marcado. Os desenvolvedores criam um ponto com **🌐 Ponto para outros testadores …**, em um plano novo ou existente. Antes aparece o texto inteiro. Se várias pessoas testam o mesmo ponto, aparecem todos os nomes, e ao lado cada resultado com versão e nota. Se os resultados divergirem, isso é uma informação importante e não um erro. **Ainda não testado por mim** esconde o que você já conferiu.
- **De um arquivo …** lê uma lista de texto: cada ponto é uma linha `[ ] 1.2 Handel`, e a descrição vem embaixo, com recuo. Mais sobre isso: [formato da lista de texto](experte.md#formato-da-lista-de-texto).
- **📋 2 de 6 listas** no alto abre as suas listas: de um arquivo, de um plano dos desenvolvedores, de “Versões do mod” ou os seus próprios pontos. Um toque na linha marca a caixa, só os pontos das listas marcadas aparecem na tabela. Desmarcar não apaga nada. **Todos** e **Nenhum** marcam ou desmarcam todas de uma vez, a partir de oito listas há um campo de busca. Para renomear e remover, use o clique direito ou **Lista**. Os arquivos da pasta `testplaene` aparecem lá sozinhos, **📂 Abrir pasta** leva até ela. Se uma lista mostrar “nova versão”, um toque ali lê o arquivo alterado. Estado e notas ficam.
- **＋ Ponto próprio** e **✎ Editar** para digitar. A ordenação é por império e, dentro dele, por título.
- **Império …** coloca o império em todos os pontos que não têm um, também em uma lista já importada. Na importação, a pergunta vem sozinha, com uma sugestão tirada do texto.

### Marcar

- **✓ Sim, ok**, **– Não dá p/ testar** e **⏳ Depois** pulam para o próximo ponto em aberto. Em **✗ Não, é bug**, o ponto fica para você escrever uma nota.
- **✗ Não, é bug** também cria um rascunho, com horário, imagem e o save mais recente. Ou seja: no jogo, Win + Shift + S, escolha a área e toque em “Não, é bug”. O caso aberto fica como está, nada é analisado. **↗ Abrir rascunho** leva até lá. Uma imagem é usada só uma vez. Se ainda houver uma antiga na área de transferência, remova-a do rascunho com ✕.
- Com o dedo: deslizar rola a lista, o texto e a nota; tocar seleciona um ponto. As barras de rolagem são mais largas para isso. Segurar o botão pressionado mostra o que ele faz, sem acioná-lo.
- As divisões entre lista, descrição e nota podem ser arrastadas; um duplo clique as restaura. Numa janela larga a tabela fica à esquerda. Numa pequena cedem primeiro os quatro botões grandes, e por fim a parte com descrição e nota rola.
- Sobre o jogo, a janela só aparece em modo janela ou sem bordas, não em tela cheia real.
- **Reabrir tudo** começa uma nova rodada: estado e notas das listas marcadas são esvaziados. Antes, tudo é guardado em `testplan_<Datum>_<Uhrzeit>.json`. Os rascunhos ficam como estão.
- Depois de cada mudança, tudo é salvo sozinho em `testplan.json`, ao lado da ferramenta. À direita, acima da nota, aparece quando foi a última vez.

### Pontos sobre casos relatados

**🔗 Vincular um caso …** é para pontos que conferem um caso já relatado. Em uma lista de texto, também funciona com a linha `Fall: 2026-12-25_232901` (o identificador é o nome do arquivo do caso).

- **✓ Sim, ok** registra lá um reteste, e o caso vira “testador diz: corrigido”. Se vários pontos pertencem ao mesmo caso, só quando todos estiverem ok. O complemento fica pronto depois (**➕ Resposta …**), e só você o envia.
- **✗ Não, é bug** abre “Retestado” com “continua” e a sua nota, em vez de criar um segundo caso. **Este é outro bug** cria um rascunho assim mesmo.
- Se você mudar a resposta, o caso recupera o status anterior, se ninguém o mudou desde então.
- Se nada estiver vinculado, mas o ponto parecer um caso já relatado, a ferramenta pergunta antes de criar um novo rascunho. Ela nunca vincula sozinha.

## 13. Depois de jogar

Se a ferramenta estiver aberta enquanto você joga, ela mostra um resumo curto depois que você fecha o Stellaris:

- Mensagens novas no `error.log`: as que não apareciam em nenhum log anterior. As marcadas vão para o rascunho, e os cinco primeiros tipos já vêm marcados. Na primeira vez ainda não há comparação.
- Último save e capturas de tela novas desde o início, do jogo (F11) e do Windows. Desmarque o que não tiver a ver.
- Se o Stellaris travou, isso aparece no topo, com data e hora. Com a caixa marcada, o relatório de falha vai para o rascunho.
- Vale a pena um rascunho? Ao clicar na linha, a ferramenta explica mensagens conhecidas em palavras simples. Ela só diz o que a própria mensagem diz. As desconhecidas ficam sem explicação.
- **→ Criar rascunho** transforma isso em um caso em “Relatórios”. O caso aberto fica como está. Mensagens que diferem em apenas um valor ficam em uma só linha do rascunho, com todos os valores. Abaixo, escolha **Um caso coletivo** ou **Um caso por causa**. O botão diz quantos rascunhos serão criados.

Para desligar: desmarque **Mostrar depois de jogar** na janela ou **Resumo pós-jogo** em **⚙ Configurações**. No modo iniciante, ele não aparece. A ferramenta não muda nada no jogo, só verifica se ele está em execução.

### Logs do jogo e partidas

O Stellaris esvazia `game.log` e `error.log` a cada início. Depois do jogo, a ferramenta guarda os dois compactados na pasta `spiellogs`, uma pasta por partida. Se ela não estava rodando, faz isso no próximo início. Em **⚙ Configurações** → **Logs do jogo** você desliga isso, ou com **Guardar os logs também em segundo plano** liga mesmo com a ferramenta fechada. Lá você também importa os backups dos scripts antigos. Os logs ficam no seu PC, porque contêm nomes de outros jogadores. **🎮 Partidas …** na aba Erros do log mostra, para cada partida, quais anos você jogou e quando. Se você carregou um save mais antigo, os anos descartados aparecem tracejados e não contam em lugar nenhum. Se foi só uma olhada rápida em um estado antigo, a ferramenta pergunta o que vale.

**Copiar os saves durante o jogo**, nas mesmas configurações, vem desligado. Ligado, a ferramenta copia cada novo save para a pasta `spielstaende` enquanto você joga, com data e hora no nome. Assim ficam guardados também os automáticos que o Stellaris sobrescreveria. As cópias ocupam espaço: um save tem em geral de 5 a 15 MB.

**📈 Economia …** na janela das partidas mostra como evoluem os impérios dos jogadores: frotas, receita, estoques, acordos comerciais e súditos com seus tributos. Escolha uma partida à esquerda e depois **▶ Avaliar**. Cada save é um ponto: quanto mais houver, mais exato fica. **Escolher saves …** também pega arquivos de outra pasta, por exemplo os do anfitrião. “O que chama a atenção” traz números, não vereditos: clique numa linha e abaixo você lê como isso pode acontecer sem maldade. Só se avalia com o Stellaris fechado.

Embaixo aparece quantos segundos um ano no jogo levou e a partir de quando passa a demorar mais. É uma pista, não uma causa: pausas e outra velocidade não estão no log. Duas partidas podem ser colocadas lado a lado. Os pontos na linha do tempo são casos que você criou enquanto jogava, e as mensagens do `error.log` trazem a data do jogo. **📊 Abrir no analisador de logs** abre a partida no navegador, com economia, guerras, classificações e mapa. Essa parte é de Grinsel e não precisa de internet. População e impérios só aparecem se o registro estiver ligado no jogo: Contacts → Adv Diplomacy → Advanced country data logging options. Acima ficam as configurações da partida a partir do save mais recente, **⚙ Configurações …** mostra todas.

## 14. Configurações

**⚙ Configurações**, no canto superior direito, existe em todos os níveis. À esquerda você escolhe a área, e tudo vale na hora.

- **Geral**: edição do mod, ortografia (**Sublinhar palavras desconhecidas**), resumo pós-jogo e **Idioma**. A escolha com bandeira (alemão, inglês, finlandês) muda toda a interface na hora (inglês = britânico); a postagem no fórum continua em inglês. O log de depuração, a avaliação de saves e o CSV continuam em alemão. Para melhorar traduções: `sprachen.json` (texto em alemão → `en`, `fi`) e depois reinicie a ferramenta.
- **Eu sou** (em “Geral”): jogador, testador da beta ou desenvolvedor. Desenvolvedores têm mais duas linhas em “Pastas”, para o estado de desenvolvimento e para a pasta de publicação. Nenhum dos dois é público, e nada deles entra em um relatório. A mesma escolha é feita com o botão no canto superior direito. Só você a vê.
- **Aparência**: cor, formato, tamanho, daltonismo, ícone e fixar na barra de tarefas. O que existe está em [a aparência em detalhes](experte.md#a-aparência-em-detalhes).
- **Pastas**: mod, Stellaris, logs, saves e versões guardadas do Stellaris. ✓ quer dizer encontrada. Se houver ⚠ depois de “Pastas”, alguma não foi encontrada. Um clique no mod, no canto superior esquerdo da janela principal, abre logo essa área.
- **Relatórios**: arquivo, tags, **Usar o Discord** e com que frequência a ferramenta olha no repositório de relatórios.
- **Manutenção**: **🔎 Verificar a configuração** mostra com ✓ e ✗ se tudo funciona e diz o que falta. **🧹 Limpar pasta de depuração** lista todas as pastas com título, data e tamanho. “⚠ sem caso” quer dizer que o caso correspondente não existe mais. As selecionadas vão, depois de uma confirmação, para a lixeira. O caso aberto e `fehler.log` sempre ficam.
  **⬆ Procurar nova versão …** só existe no pacote sem instalação do Python; senão, o Fork busca a versão nova. Antes de instalar, a ferramenta guarda o estado antigo com casos, sugestões, plano de teste e configurações em uma pasta `_sicherung_…`. Ela não mexe em imagens e saves. Antes do clique em **⬆ Instalar e reiniciar**, a janela mostra o que há de novo.
  **Procurar nova versão uma vez por dia**: o pacote pergunta isso uma vez, na segunda vez que é iniciado. Sem um Sim, nada vai para a internet. Se houver uma versão nova, no lugar do número da versão aparece uma seta com o novo número, e um clique abre a mesma janela.
  **🧹 Limpar backups antigos** mostra as pastas `_sicherung_…` com data e tamanho. As selecionadas vão, depois de uma confirmação, para a lixeira; a mais nova sempre fica.
- **Sobre o A.R.G.U.S.**: versão e informar problema.

### Idioma

**Idioma** fica em ⚙ Configurações, na área Geral. Alemão, inglês e finlandês estão completos. Se faltar um texto em outro idioma, ele aparece em inglês. O que foi traduzido por IA está marcado assim lá. **✏ Informar texto errado …**, ao lado, ajuda a melhorar: busque o texto, digite o texto certo, copie e envie você mesmo no GitHub.

## 15. Tabelas e janelas

- Tabelas: um clique em um título de coluna ordena, e o pequeno **▾** ao lado filtra. O botão direito em um título tem colunas e larguras, e o botão direito em uma linha tem a opção de copiar. O resto está em [as tabelas em detalhes](experte.md#as-tabelas-em-detalhes).
- Busca em textos: Ctrl + F em qualquer campo de texto, por ex. nas ocorrências. Enter avança, Shift + Enter volta, Esc fecha. Uma palavra selecionada já entra na busca.
- Segundo monitor: todas as janelas abrem de novo onde você as deixou. **⧉** (à direita das abas “Ocorrências” … e acima da prévia do relatório de bug) mostra o texto em uma janela própria. Ele é atualizado ali, e a janela continua aberta quando a ferramenta é minimizada. Não dá para editar o texto ali.

### O que significam as cores

A mesma regra em todo lugar. Há sempre uma palavra ou um sinal.

- Vermelho: quebrado, ou não dá mais para desfazer. Os botões para cancelar, descartar e excluir são bordô.
- Laranja: aqui você precisa fazer algo. O botão mais importante também é laranja.
- Verde: pronto.
- Azul: clicável ou selecionado.
- Cinza: só informação.

## 16. Log e problemas com a ferramenta

Embaixo, à direita, ficam **🗒** (log), **🩺** (log de depuração), **🛠 Informar problema** e o número da versão. Aponte para um símbolo para ver o nome:

- **Log**: todas as mensagens de status desde o início.
- **Log de depuração**: o que você fez na ferramenta e o que roda em segundo plano, ao vivo e só para leitura. “Mostrar” escolhe um tipo, por ex. caso; os erros aparecem sempre. Ctrl + F busca, **📂 Abrir pasta** leva aos arquivos. Quem rola para cima continua lendo em paz. As duas janelas lembram onde estavam e abrem de novo no próximo início, se estavam abertas ao fechar. A opção “Erro” mostra só o que deu errado na ferramenta, com os detalhes. Depois de um erro, o botão vermelho leva direto para lá.
- **🛠 Informar problema** é para erros na própria ferramenta, não no mod. O antigo relatório de falha está dentro dele. O botão também está em **⚙ Configurações** e no log de depuração. Depois de um erro na ferramenta, o botão mostra “⚠”. Se você relatar pelo navegador, a janela pergunta depois se deu certo e só esvazia os campos com o seu sim.
  - Um título e três campos curtos bastam. A ferramenta junta sozinha: versão, travamentos e erros de programa, o resultado de “Verificar a configuração”, algumas configurações e os últimos botões usados. O caso aberto e uma imagem só vão se você quiser.
  - A ferramenta remove chaves, logins, seu nome, o nome do seu PC, caminhos completos e endereços da sua rede. Embaixo está tudo o que sai, e você pode alterar.
  - **📋 Copiar** e **💾 Salvar …** servem para repassar; **🌐 Informar no GitHub …** cria o relatório publicamente no repo da ferramenta. Com login no GitHub, vai direto, e antes você vê título e texto. Sem login, abre o navegador: o título já está lá, e o relatório você cola com Ctrl + A e Ctrl + V. Nada é enviado sozinho.
  - **🤖 Copiar o estado para uma IA …** descreve em texto o que a ferramenta mostra agora, para uma IA que ajuda você. Você vê antes. Casos, texto digitado, chaves e caminhos não entram.
  - Depois de um travamento, a ferramenta pergunta sobre ele no próximo início. Isso também acontece quando o Windows a encerra ao desligar. Se ela nem iniciar, o relatório está em `debug/startfehler.md`.

**📂 Debug**, em “Mais” na área “Caso”, abre a pasta com todos os passos do caso atual. O que há nessa pasta e o que a ferramenta registra quando trava está na [parte de consulta para especialistas](experte.md#a-pasta-de-depuração).

## 17. Limites conhecidos

A avaliação de saves olha só o seu império e os planetas cujo ID você informa, não frotas nem impérios da IA em detalhes. Ela não consegue conferir condições com triggers (consultas) próprios do mod, por ex. `has_ancrel`, e avisa isso.
