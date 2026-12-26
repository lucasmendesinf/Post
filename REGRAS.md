# Regras de postagem — Instagram @lig.flow

> Este é o arquivo que você (Lucas) edita para mudar o comportamento das postagens automáticas.
> Pode editar direto no GitHub, pelo navegador ou celular (ícone de lápis). A próxima execução já segue a versão nova.

## Agenda da semana

| Dia | Assunto | Formato |
| --- | --- | --- |
| Segunda a sábado | **LigFlow** | alterna **post único** e **carrossel** (6 telas) |
| Domingo | **Vídeo LigFlow** | o mesmo vídeo vai para o **Reels** e para os **stories** |

> Desde 17/11/2026 a marca do Metricool publica no Instagram **@lig.flow**. Os posts da Calutec estão **pausados**
> (as regras e modelos da Calutec continuam aqui para quando voltarem a ter um perfil próprio).

## Configuração

- **Perfil:** Instagram @lig.flow (marca Metricool 7780320, fuso America/Sao_Paulo)
- **Horário:** o melhor horário do dia segundo o Metricool, entre 10h e 20h, com pelo menos 2h de antecedência.
- **Modo de publicação:** `publicar`
  - `publicar` = agenda e o post sai sozinho no horário.
  - `rascunho` = fica como rascunho no Metricool e só sai depois que eu aprovar.

## Visual (não mudar sem combinar)

### Cor de fundo: uma diferente a cada post (LigFlow, desde 17/12/2026)

> Combinado com o Lucas em 16/12/2026. Substitui a alternância de semana branca e semana preta.

- Cinco cores: **vermelho** `#EE3124`, **amarelo** `#FFCF22`, **laranja** `#FF8A00`, **branco** `#FFFFFF`, **preto** `#000000`.
- **Não repetir a cor de nenhum dos 3 posts anteriores**, contando o vídeo de domingo (ele também aparece no feed). Entre as que sobram,
  preferir a usada há mais tempo.
- A cor vale para a arte inteira. No carrossel, a capa manda; as telas de dentro podem alternar com as outras cores da paleta.
- O estilo `4-quadrinhos` usa várias cores nos quadros: conta como a cor da margem (preto, branco ou outra).
- **Texto por cima:** preto em vermelho, amarelo, laranja e branco (`#111111` no branco); branco ou amarelo em preto.
  Branco sobre vermelho ou laranja só em letra ou traço bem grande. Nunca branco sobre amarelo, nem vermelho sobre laranja.
- **Logo:** em preto, `{{LOGO_TRANSPARENTE}}`; em branco, `{{LOGO_CLARO}}`; em vermelho, amarelo ou laranja, `{{LOGO_TRANSPARENTE}}`
  dentro de uma pastilha preta de cantos arredondados (senão some).
- **Vídeo de domingo:** o gerador só tem fundo branco e preto. Alternar com o vídeo anterior (13/12/2026 foi branco, então 20/12 é preto).
  Se a cor do vídeo repetir a de sábado, tudo bem.
- Anotar a cor no começo da coluna "Modelo" do `HISTORICO.md` (ex.: "amarelo · estilo 1-cartaz · ..."). Nas linhas antigas, "claro" = branco e "escuro" = preto.

### LigFlow (segunda a sábado)
- Assinatura nas artes e vídeos: **@lig.flow**.
- Estilo do dia: ver "Estilos visuais". Modelos clássicos (uso raro) de post único em `kit/modelos/ligflow/` (`painel`, `celular`, `manchete`, `notificacoes`) e carrossel em `kit/modelos/ligflow/carrossel/1.html` a `6.html`.
- Paleta: vermelho `#EE3124`, laranja `#FF8A00`, amarelo `#FFCF22`, branco, preto; apoio cinza `#B7B7B7`, cartões sobre preto `#1D1D1D` com borda `#343434`.
- Logo do LigFlow (`kit/logo-ligflow.png`).

### Calutec — sites e sistemas (quinta a sábado)
- Modelos em `kit/modelos/calutec/`: `painel` (topo laranja, painel no meio, lista embaixo), `celular` (fundo laranja com celular mostrando um site) e `escuro` (fundo preto #1A1A1A com lista numerada).
- Laranja da logo `#FD5002`, branco `#FFFFFF`, preto `#1A1A1A`, apoio pêssego `#FFF6F0` / `#FFD3B8` / `#FFB27A`.
- Logo da Calutec (`kit/logo-calutec.png`) no quadrado preto arredondado, com "CALUTEC / SOLUÇÕES" ao lado.
- No modelo `painel`, o painel do meio pode mostrar um sistema (dashboard) ou um site (janela de navegador), conforme o tema. Sem números inventados: só barras e rótulos.

### Vídeo (domingo)
- Gerador: `kit/video/` (cenas animadas no estilo do vídeo de referência de 31/10). 1080×1920, 30 fps, 20 a 35 segundos.
- Tema `ligflow` (vermelho) enquanto a Calutec estiver pausada.
- Fundo branco: o roteiro leva `"fundo": "claro"` (cartões claros e logo com "LIG" escuro). Fundo preto: sem esse campo. Alterna a cada domingo.
- Sempre termina com a cena final: logo + 2 ou 3 frases curtas + "Chama no direct" + @lig.flow.
- **Música:** a faixa do vídeo de referência (`kit/video/musica.m4a`) vai embutida em todo vídeo gerado,
  então sai igual no Reels e nos stories. Nunca publicar vídeo sem áudio. Para trocar a música, substitua esse arquivo.

### Para todos
- Fonte: a do estilo do dia (ver "Estilos visuais"). Saira só no visual clássico, na Calutec e no vídeo. Tamanho dos posts 1080×1350 (4:5).
- Sem emoji nas artes. Sem fotos de pessoas.
- Pode trocar textos, número de itens e cores de destaque dentro da paleta do assunto.

## Estilos visuais (obrigatório no LigFlow, desde 16/12/2026)

> Pedido do Lucas em 16/12/2026: os criativos estavam muito parecidos; cada post precisa sair **totalmente diferente** do outro.
> Trocar só o desenho não basta. Esta seção vale mais do que qualquer outra regra de visual que a contradiga.

Cada post usa **um estilo** da lista. Exemplos prontos (HTML + PNG) em `kit/modelos/ligflow/estilos/`:

| Estilo | Como é | Fonte |
| --- | --- | --- |
| `1-cartaz` | uma palavra gigante ocupando a arte, sem ilustração | Anton |
| `2-conversa` | tela de conversa com balões, sem título; sempre com "conversa ilustrativa" | Inter |
| `3-editorial` | página de revista: frase longa em minúsculas, muito espaço vazio, fios finos | DM Serif Display |
| `4-quadrinhos` | tirinha em quadros coloridos, retícula, onomatopeia, celular com expressão | Bangers |
| `5-fliperama` | tela de jogo antigo em pixel (texto sem acento: a fonte não desenha bem maiúscula acentuada) | Press Start 2P |
| `6-rabisco` | desenho à mão, como num guardanapo, com setas | Caveat Brush |
| `7-placa` | sinalização de trânsito: placas de proibição, advertência em losango, painéis de orientação com setas, marco "KM N/6" | Overpass |
| `8-terminal` | tela de terminal: prompt `consultor@lig.flow:~$`, comandos e saídas `[ok]`, cursor amarelo piscando, abas no topo, uma palavra de resultado gigante | JetBrains Mono |

- **Não repetir o estilo de nenhum dos últimos 5 posts** (posts de segunda a sábado, coluna "Modelo" do `HISTORICO.md`). Na prática, um estilo por dia da semana, variando a ordem a cada semana.
- Ao voltar a um estilo, mudar a composição: os arquivos são referência de linguagem, não molde para trocar o texto.
- Pode criar estilo novo (colagem, infográfico, tela de sistema, jornal, etiqueta...), desde que não lembre nenhum dos outros. Salvar na mesma pasta e incluir na tabela.
- **Proibido em todos os estilos novos** (é o que deixava tudo igual): título em Saira itálico caixa alta com a última linha em vermelho; logo no canto superior + pílula do outro lado; rodapé com fio, @lig.flow e "Chama no direct →"; objeto inclinado + título + lista.
- O visual clássico (Saira, modelos de `kit/modelos/ligflow/` e `claro/`) sai no máximo **1 vez a cada 10 posts**. O último foi em 16/12/2026.
- **Carrossel:** as 6 telas seguem o estilo do dia, com composições diferentes entre si. "Arraste" e numeração entram na linguagem do estilo.
- **O que fica igual:** a paleta, a logo (pequena, em qualquer posição) e a assinatura @lig.flow. A cor de fundo muda a cada post (ver "Cor de fundo"); qualquer estilo pode sair em qualquer cor.
- **Teste antes de publicar:** montar a capa do dia ao lado das capas dos últimos 5 posts e olhar. Se parecer da mesma série, refazer.

## Variação das artes (obrigatório)

O feed não pode parecer a mesma imagem repetida.

- **Nunca** usar o mesmo modelo/layout do post anterior do mesmo assunto, nem repetir um layout usado nos **últimos 3 posts** daquele assunto (ver coluna "Modelo" do `HISTORICO.md`).
- Sempre que possível, **criar um layout novo** (composição diferente: posição do título, ilustração, fundo, disposição dos elementos), mantendo a paleta e a logo do assunto. Layout novo que ficar bom é salvo em `kit/modelos/<ligflow|calutec>/<nome>.html` para entrar no rodízio.
- Ideias de composição para variar: celular/tela do sistema, manchete tipográfica com faixa diagonal, notificações empilhadas, lista numerada grande, comparativo lado a lado, pergunta gigante centralizada, número/ícone gigante, janela de navegador, fundo invertido (claro/escuro dentro da paleta).
- **Carrossel:** a capa também varia (não repetir a capa centralizada com logo + selo + título); as telas de dentro podem usar layouts diferentes entre si.
- Olhar também os 3 posts anteriores do **outro** assunto: o post do dia não pode parecer igual ao que está do lado no feed.

## O que pode ser dito

### LigFlow (fatos aprovados)
- Até **10 chamadas simultâneas**.
- O consultor **só fala com quem atendeu**; quem não atende fica para trás.
- Você **sobe sua lista de leads**; se ninguém atende, o sistema **parte sozinho para o próximo lote** de números.
- **Radar de Leads:** busca empresas por segmento, cidade e bairro e monta a lista pronta para discar.
- **Identifica caixa postal / secretária eletrônica.**
- **Gravação e transcrição** das ligações.
- **Agendar retornos e reuniões** com Google Agenda.
- **Relatórios** de chamadas, minutos e custos por consultor.
- Lista de bloqueio (não ligar para quem pediu para não receber ligação).

### Calutec — sites e sistemas (serviços aprovados)
- **Sites** institucionais e responsivos (funcionam no celular).
- **Landing pages** para campanhas e vendas.
- **Sistemas sob medida** para gestão: estoque, vendas e caixa, pedidos e delivery, relatórios.
- Sistemas para mais de uma empresa ou unidade no mesmo sistema.

## O que NÃO fazer

- Não inventar números, porcentagens, clientes ou depoimentos.
- Não citar nomes de clientes da Calutec sem estar escrito aqui.
- Estimativas (ex.: "~1 min por tentativa no celular", "até 10x mais tentativas") só com a nota "estimativa" visível na arte.
- Não citar preço, plano, prazo de entrega ou promoção sem estar escrito aqui.
- Não falar mal de concorrentes pelo nome.
- Não repetir o mesmo tema dos últimos 7 posts do mesmo assunto (ver `HISTORICO.md`).

## Legenda

- Português do Brasil, tom direto.
  - LigFlow: de consultor para consultor.
  - Calutec: de dono de negócio para dono de negócio.
- Estrutura: gancho (1 linha) → como funciona / benefício (2 a 5 linhas) → CTA.
  - CTA LigFlow: "Quer ver funcionando? Chama no direct 👇"
  - CTA Calutec: "Quer um orçamento? Chama no direct 👇"
- Pode usar emoji com moderação na legenda (máx. 4).
- Hashtags no final, 5 a 8:
  - LigFlow: base `#prospecção #vendas #telemarketing #consultor #crm #ligflow`
  - Calutec: base `#desenvolvimentoweb #sites #sistemas #landingpage #empreendedorismo #calutec`

## Público

- LigFlow: consultores e equipes que prospectam por telefone (consórcio, seguros, crédito, B2B), donos de escritório e supervisores de vendas.
- Calutec: donos de pequenas e médias empresas (comércio, distribuidoras, restaurantes, serviços) que precisam de site ou de um sistema de gestão.
