 Sprint 3

**Sumário**
- [Sprint 3](#sprint-3)
  - [1. Análise Pestel](#1-análise-pestel)
    - [1.1 Detalhamento dos blocos](#11-detalhamento-dos-blocos)
    - [1.2 Resumo Executivo](#12-resumo-executivo)
    - [1.3 Estratégias de Mitigação e Aproveitamento](#13-estratégias-de-mitigação-e-aproveitamento)
      - [Político](#político)
      - [Econômico](#econômico)
      - [Sociocultural](#sociocultural)
      - [Tecnológico](#tecnológico)
      - [Ambiental](#ambiental)
      - [Legal](#legal)
    - [1.4 Conclusão](#14-conclusão)
  - [2. Business Model Canvas](#2-business-model-canvas)
  - [2.1 Detalhamento dos blocos](#21-detalhamento-dos-blocos)
  - [2.2 Conclusão](#22-conclusão)
  - [3. Documentação do Protótipo de Alta Fidelidade](#3-documentação-do-protótipo-de-alta-fidelidade)
    - [3.1 Ferramenta do protótipo (Lovable)](#31-ferramenta-do-protótipo-lovable)
    - [3.2 Objetivos](#32-objetivos)
    - [3.3 Design System](#33-design-system)
    - [3.4 Acessibilidade](#34-acessibilidade)
    - [3.5 Privacy by Design](#35-privacy-by-design)
  - [4. Relatório de Otimização e Avaliação de Métricas](#4-relatório-de-otimização-e-avaliação-de-métricas)
    - [4.1 Melhorias Implementadas no Modelo de Rede Neural](#21-melhorias-implementadas-no-modelo-de-rede-neural)
      - [4.1.1 Balanceamento de Classes (Classes Balanceadas + Pesos Desbalanceados)](#211-balanceamento-de-classes-classes-balanceadas--pesos-desbalanceados)
      - [4.1.2 Função de Perda: Sparse Categorical Crossentropy com Label Smoothing (0.05)](#212-função-de-perda-sparse-categorical-crossentropy-com-label-smoothing-005)
      - [4.1.3 Bayesian Search (Otimização de Hiperparâmetros)](#213-bayesian-search-otimização-de-hiperparâmetros)
      - [4.1.4 Otimizador: AdamW](#214-otimizador-adamw)
      - [4.1.5 Arquitetura da Rede](#215-arquitetura-da-rede)
      - [4.1.6 Conexão com a Avaliação de Métricas](#216-conexão-com-a-avaliação-de-métricas)
- [5. Referências](#5-referências)

## 1. Análise Pestel

&emsp;A análise PESTEL, de acordo com a Mereo Hub, é uma ferramenta de planejamento estratégico usada para avaliar o macroambiente em que uma organização está inserida. Em outras palavras, foca em analisar os fatores externos que moldam o ambiente corporativo. O termo representa seis fatores chaves que podem impactar um negócio:

P – Político: estabilidade governamental, políticas fiscais, regulamentações, leis trabalhistas, incentivos.


E – Econômico: inflação, câmbio, PIB, desemprego, taxa de juros, poder de compra.


S – Sociocultural: hábitos de consumo, demografia, valores sociais, educação, cultura.


T – Tecnológico: inovação, automação, digitalização, infraestrutura tecnológica.


E – Ecológico (ambiental): mudanças climáticas, sustentabilidade, normas ambientais.


L – Legal: legislações específicas, direitos do consumidor, normas de proteção de dados, compliance.
Podemos assim dizer que, a análise tem uma perspectiva mais orientada para o futuro, buscando identificar tendências e mudanças no ambiente que podem afetar a instituição no longo prazo. 

<div align="center">
<p>Imagem 1: Análise PESTEL</p>
<img src="../../assets/pestel.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

### 1.1 Detalhamento dos blocos

**1. Fatores Políticos – Impacto Potencial: Positivo e Negativo**  
- **Positivo:** Incentivos à transformação digital e combate a fraudes podem facilitar adoção da solução pelo CREA e acesso a recursos governamentais.  
- **Negativo:** Instabilidade política pode reduzir continuidade de apoio; mudanças nas prioridades de órgãos públicos podem afetar parcerias estratégicas.  
- **Probabilidade:** Média-Alta  
- **Estratégias:**  
  - Manter articulação institucional e relatórios de impacto para defender o projeto em qualquer cenário político.  
  - Alinhar o projeto a políticas nacionais de inovação e combate à corrupção.  
  - **Impacto no BMC:** Garante continuidade de financiamento (Fontes de Receita) e estabilidade para atividades-chave.  

**2. Fatores Econômicos – Impacto Potencial: Positivo e Negativo**  
- **Positivo:** Em cenários de restrição orçamentária, o projeto proporciona **otimização de processos e redução de custos**, valorizando a eficiência do CREA.  
- **Negativo:** Crises econômicas podem reduzir arrecadação de ARTs, afetando investimentos e expansão. Oscilações cambiais encarecem licenças e infraestrutura tecnológica.  
- **Probabilidade:** Alta  
- **Estratégias:**  
  - Estruturar custos escaláveis, usando nuvem e módulos incrementais.  
  - Buscar **linhas de financiamento e parcerias público-privadas**.  
  - Priorizar tecnologias que tragam **retorno operacional mensurável**, como redução de 30–40% em auditorias manuais.  
  - **Impacto no BMC:** Influencia **Estrutura de Custos**, **Fontes de Receita**, e define **Atividades-Chave** mais eficientes.  

**3. Fatores Socioculturais – Impacto Potencial: Positivo com risco de resistência**  
- **Positivo:** Maior transparência gera apoio social e fortalece a imagem do CREA.  
- **Negativo:** Profissionais podem perceber o sistema como punitivo, gerando resistência cultural.  
- **Probabilidade:** Alta  
- **Estratégias:**  
  - Campanhas educativas, incluindo **exemplos de sucesso** do sistema.  
  - Inclusão de associações e sindicatos no processo de validação.  
  - **Impacto no BMC:** Apoio social fortalece relacionamento com clientes e legitima a proposta de valor.  

**4. Fatores Tecnológicos – Impacto Potencial: Predominantemente Positivo**  
- **Positivo:** IA e Big Data aumentam precisão na detecção de fraudes; plataformas em nuvem reduzem barreiras de infraestrutura.  
- **Negativo:** Necessidade de atualização constante dos modelos; risco de segurança cibernética.  
- **Probabilidade:** Alta  
- **Estratégias:**  
  - Arquitetura modular e monitoramento contínuo.  
  - Parcerias com universidades para inovação contínua.  
  - Investir em cibersegurança, incluindo **logs e auditorias em tempo real**.  
  - **Impacto no BMC:** Aumenta confiabilidade da **proposta de valor**, otimiza **atividades-chave** e garante segurança nos **recursos-chave**.  

**5. Fatores Ambientais – Impacto Potencial: Positivo (indireto)**  
- **Positivo:** Pode apoiar fiscalização de obras irregulares, fortalecendo credibilidade e sustentabilidade.  
- **Negativo:** Impacto direto limitado; custos energéticos de servidores não são relevantes.  
- **Probabilidade:** Média  
- **Estratégias:**  
  - Explorar integração futura com fiscalização ambiental.  
  - Comunicar contribuição à sustentabilidade.  
  - **Impacto no BMC:** Gera valor agregado indireto na **proposta de valor** e na reputação institucional.  

**6. Fatores Legais – Impacto Potencial: Positivo e Negativo**  
- **Positivo:** Conformidade com LGPD fortalece credibilidade.  
- **Negativo:** Dados sensíveis exigem controle rigoroso; falhas podem gerar multas.  
- **Probabilidade:** Alta  
- **Estratégias:**  
  - Anonimização, criptografia, auditorias externas e explicabilidade algorítmica.  
  - **Impacto no BMC:** Protege **recursos-chave**, garante **confiança nos clientes** e minimiza riscos na **estrutura de custos**.  

### 1.2 Resumo Executivo

| Fator       | Impacto Potencial                                                                 | Probabilidade | Estratégias                                                                                       |
|-------------|-----------------------------------------------------------------------------------|---------------|--------------------------------------------------------------------------------------------------|
| Político    | Positivo: apoio a políticas de inovação; Negativo: instabilidade política         | Média-Alta    | Articulação institucional contínua; Relatórios de impacto; Alinhamento com agendas públicas      |
| Econômico   | Positivo: aumento da eficiência; Negativo: crises reduzem arrecadação             | Alta          | Estruturar custos escaláveis; Buscar fomento; Enfatizar retorno econômico indireto               |
| Social      | Positivo: sociedade valoriza transparência; Negativo: resistência dos profissionais | Alta          | Campanhas educativas; Explicabilidade da IA; Envolver associações profissionais                   |
| Tecnológico | Positivo: avanços em IA; Negativo: risco de obsolescência                        | Alta          | Arquitetura modular; Parcerias com universidades; Investir em cibersegurança                     |
| Ambiental   | Positivo (indireto): apoio à fiscalização ambiental; Negativo: impacto direto baixo | Média         | Explorar integração futura; Comunicar contribuição à sustentabilidade                            |
| Legal       | Positivo: conformidade fortalece credibilidade; Negativo: riscos legais           | Alta          | Garantir conformidade total; Auditorias externas; Implementar explicabilidade algorítmica        |

### 1.3 Estratégias de Mitigação e Aproveitamento

&emsp;Com base na análise PESTEL realizada, foram elaboradas estratégias para mitigar riscos e aproveitar as oportunidades identificadas em cada dimensão:

#### Político
- **Mitigação**:  
  - Manter articulação institucional com gestores públicos para garantir apoio contínuo mesmo diante de mudanças políticas.  
  - Produzir relatórios periódicos de impacto e transparência, que evidenciem o valor público do projeto.  
- **Aproveitamento**:  
  - Posicionar o sistema como alinhado às agendas governamentais de inovação, digitalização e combate à corrupção, aumentando a probabilidade de apoio político e acesso a recursos.

#### Econômico
- **Mitigação**:  
  - Estruturar o projeto com custos escaláveis (nuvem, módulos incrementais), reduzindo a dependência de grandes investimentos iniciais.  
  - Diversificar fontes de financiamento com apoio de instituições como FINEP, BNDES e FAPESP.  
- **Aproveitamento**:  
  - Demonstrar que a solução gera eficiência e economia em contextos de restrição orçamentária, reforçando sua relevância para a sustentabilidade financeira do CREA.  

#### Sociocultural
- **Mitigação**:  
  - Desenvolver campanhas educativas para profissionais registrados, reforçando que a tecnologia valoriza a ética e não é meramente punitiva.  
  - Promover transparência algorítmica e inclusão de associações/sindicatos no processo de validação para reduzir resistências.  
- **Aproveitamento**:  
  - Reforçar o papel do CREA como defensor da transparência e segurança para a sociedade, fortalecendo sua reputação institucional.  

#### Tecnológico
- **Mitigação**:  
  - Implementar arquitetura modular para facilitar atualização contínua dos algoritmos e evitar obsolescência.  
  - Investir em governança de dados e cibersegurança, prevenindo vulnerabilidades.  
- **Aproveitamento**:  
  - Estabelecer parcerias com universidades e centros de pesquisa, ampliando o acesso a inovação e know-how técnico.  
  - Explorar os avanços de IA e Big Data para oferecer diferenciais competitivos e maior acurácia no combate a fraudes.  

#### Ambiental
- **Mitigação**:  
  - Monitorar e otimizar o uso de recursos tecnológicos (servidores, energia), minimizando impactos ambientais indiretos.  
- **Aproveitamento**:  
  - Expandir futuramente a aplicação da IA para fiscalização de licenciamento ambiental e obras sustentáveis, fortalecendo o posicionamento do CREA em prol da sustentabilidade.  

#### Legal
- **Mitigação**:  
  - Garantir plena conformidade com a LGPD, aplicando anonimização, criptografia e controle rigoroso de acesso a dados.  
  - Realizar auditorias externas periódicas para validar as práticas de governança de dados.  
- **Aproveitamento**:  
  - Utilizar a conformidade legal como diferencial de credibilidade e confiança, reforçando a imagem institucional do CREA-SP.  
  - Incluir mecanismos de explicabilidade algorítmica, permitindo que o sistema seja usado como referência ética e legal.  


### 1.4 Conclusão

**Principais Oportunidades:**

- Reforçar a imagem do CREA-SP como instituição moderna e transparente.


- Aumentar a eficiência fiscalizatória em um contexto econômico de restrição de recursos.


- Ganhar legitimidade social pelo combate a fraudes e inconformidades.


**Principais Riscos:**

- nstabilidade política que afete o apoio ao projeto.


- Volatilidade econômica que reduza capacidade de investimento.


- Questões legais de proteção de dados e resistência de parte dos profissionais.


**Direcionamento Estratégico:**

- Garantir alinhamento político e legal, enfatizando transparência.


- Apostar na aplicabilidade da IA e em comunicação clara com a sociedade e os profissionais.


&emsp;Buscar inovação contínua e sustentabilidade econômica do projeto.
Diante do contexto da ferramenta e de sua aplicabilidade, incorporá-la à realidade do projeto revela-se de extrema importância. O CREA, por ser uma autarquia pública — dotada de autonomia administrativa, financeira e técnica, mas ainda vinculada ao ente público que a instituiu —, mantém relativa independência em sua gestão, mas continua mais suscetível a mudanças em políticas e diretrizes externas do que instituições privadas, sobretudo em aspectos regulatórios. 

## 2. Business Model Canvas

&emsp;O Business Model Canvas (BMC) é uma ferramenta estratégica de gestão que permite visualizar, de forma simplificada, todos os elementos fundamentais de um modelo de negócio.
Ele foi desenvolvido por Alexander Osterwalder e Yves Pigneur com o objetivo de ajudar empreendedores, empresas e equipes de inovação a compreender como uma ideia gera valor para clientes e como pode ser sustentável financeiramente.
Por meio de um quadro dividido em nove blocos, o BMC mostra como o negócio cria, entrega e captura valor. Dessa forma, ele facilita a análise, comunicação e melhoria contínua do modelo de negócio.
No contexto deste projeto, o BMC será aplicado para estruturar os principais pontos que sustentam a proposta, desde os clientes até as fontes de receita e estrutura de custos.

<div align="center">
<p>Imagem 2: Business Model Canvas</p>
<img src="https://res.cloudinary.com/djeve32p7/image/upload/v1756204534/Businees_Model_Canvas_qtbjcc.png">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

## 2.1 Detalhamento dos blocos

**Segmentos de Clientes**

&emsp;O cliente central do projeto é o CREA, que necessita de maior eficiência e segurança na validação das ARTs. No entanto, o impacto vai além: engenheiros e empresas se beneficiam da maior transparência no processo, reduzindo riscos de envolvimento em fraudes. Além disso, a sociedade é um cliente indireto, já que a solução contribui para a segurança em obras e serviços de engenharia, prevenindo acidentes e garantindo que apenas profissionais habilitados estejam envolvidos em atividades técnicas.

**Propostas de Valor**

 &emsp;A proposta de valor principal está na automatização da detecção de fraudes nas ARTs por meio de inteligência artificial. Isso permite que o CREA otimize processos internos, diminua custos com auditorias manuais e aumente a confiabilidade do sistema. Para engenheiros e empresas, a solução agrega valor ao tornar os registros mais transparentes e menos suscetíveis a irregularidades. Para a sociedade, traz segurança e credibilidade, reforçando a confiança nas construções e serviços regulamentados.

**Canais**

 &emsp;O sistema será disponibilizado principalmente por meio da plataforma digital integrada ao sistema do CREA, de fácil acesso para fiscais e técnicos. Além disso, relatórios digitais periódicos fornecerão informações detalhadas sobre fraudes detectadas, e uma API permitirá integração com outros sistemas de fiscalização, ampliando a capacidade de monitoramento. Dessa forma, os canais foram desenhados para priorizar agilidade, escalabilidade e integração institucional.

**Relacionamento com Clientes**

 &emsp;Por se tratar de um projeto crítico para a imagem e funcionamento do CREA, o relacionamento deve ser pautado em confiança, transparência e suporte contínuo. Isso inclui atendimento técnico especializado, treinamentos para fiscais e engenheiros, e relatórios periódicos sobre a eficácia da solução. A comunicação clara e direta fortalece a parceria com o CREA e garante que a solução seja percebida não apenas como uma ferramenta, mas como um aliado estratégico.

**Fontes de Receita**

 &emsp;A principal fonte de receita será proveniente de contratos de licenciamento e manutenção da solução junto ao CREA. Adicionalmente, há oportunidades de expansão para outros conselhos profissionais, como o CAU (arquitetura) ou o CRM (medicina), que também lidam com documentos de responsabilidade técnica. Essa possibilidade abre espaço para escalabilidade horizontal, aproveitando a mesma tecnologia em diferentes áreas regulamentadas.

**Recursos-Chave**

&emsp;Os recursos essenciais para viabilizar o projeto incluem:

- Tecnologia: infraestrutura de servidores, nuvem e banco de dados para sustentar o sistema de IA.

- Dados históricos de ARTs: fundamentais para treinar e validar os modelos preditivos de fraude.

- Equipe multidisciplinar: composta por cientistas de dados, desenvolvedores, especialistas em compliance e regulatórios do CREA.

- Parcerias estratégicas: que reforçam credibilidade e possibilitam inovação contínua.


**Atividades-Chave**

&emsp;As atividades principais do projeto incluem o desenvolvimento e atualização constante dos algoritmos de IA, o monitoramento contínuo das ARTs registradas no sistema, a integração com os sistemas do CREA e a adequação às mudanças regulatórias. Além disso, será essencial investir em atividades de treinamento e capacitação dos fiscais para uso correto da ferramenta, garantindo maior aderência e impacto real.

**Parcerias Principais**

&emsp;Para garantir a robustez e evolução do projeto, as parcerias principais serão estabelecidas com:

- CREA, como cliente e parceiro institucional.

- Universidades e centros de pesquisa, que podem apoiar na evolução da inteligência artificial.

- Empresas de tecnologia em nuvem e segurança cibernética, que asseguram escalabilidade e proteção dos dados.

- Órgãos de fiscalização governamentais, que podem integrar o sistema em um ecossistema de combate a fraudes mais amplo.

**Estrutura de Custos**

&emsp;A estrutura de custos será composta principalmente por:

- Infraestrutura tecnológica (servidores, nuvem, armazenamento seguro).

- Equipe técnica e de suporte, essencial para operação e evolução do sistema.

- Integração com sistemas do CREA, o que pode demandar customizações específicas.

## 2.2 Conclusão

&emsp;O uso do Business Model Canvas neste projeto possibilitou uma visão clara e integrada de como a solução pode ser aplicada de maneira sustentável e estratégica. A partir do Canvas, foi possível identificar os clientes prioritários, as propostas de valor que realmente fazem diferença, os recursos e atividades essenciais, além de mapear as fontes de receita e custos envolvidos.

&emsp;Esse exercício garante que o projeto não seja apenas tecnicamente viável, mas também tenha potencial de impacto positivo em três dimensões:

- Institucional, fortalecendo o papel do CREA como órgão regulador.

- Profissional, trazendo mais transparência para engenheiros e empresas.

- Social, aumentando a segurança da população ao reduzir fraudes em ARTs.

&emsp;Além disso, o BMC traz benefícios práticos para a equipe e para os stakeholders:

- Facilita o alinhamento estratégico, garantindo que todos compreendam os objetivos centrais do projeto.

- Dá clareza sobre prioridades de execução, ajudando a organizar atividades e recursos.

- Serve como ferramenta de comunicação visual simples, permitindo que diferentes públicos compreendam rapidamente o modelo de negócio.

&emsp;Por outro lado, é importante reconhecer também os riscos e limitações. O Business Model Canvas é uma representação de momento e deve ser revisitado e atualizado conforme mudanças regulatórias, tecnológicas ou de mercado. Além disso, há dependência de acesso a dados históricos e de parcerias institucionais, o que pode impactar a velocidade de implementação. Mas mesmo com suas limitações é inegável a contribuição que o BMC pode trazer ao projeto, pois o BMC não apenas estrutura a ideia, mas também funciona como um instrumento dinâmico, que orienta as próximas etapas do projeto e aumenta suas chances de sucesso a longo prazo.

## 3. Documentação do Protótipo de Alta Fidelidade

### 3.1 Ferramenta do protótipo (Lovable)
&emsp; O protótipo de alta fidelidade foi construído no Lovable, uma plataforma de prototipação com recursos de geração e edição assistida que facilita criar telas navegáveis, organizar componentes e validar responsividade rapidamente. Para este projeto, o Lovable viabilizou iterações curtas com foco em clareza de fluxo (consulta de ART), consistência visual (design system aplicado) e registro de decisões (anotações junto as telas), antes do handoff para implementação.

&emsp;Como o Lovable foi utilizado neste protótipo:
- Montagem das cinco telas essenciais (inicial, cadastro, login, consulta e resultado) com navegação clicável de ponta a ponta.
- Componentização de padrões (campos, botões, cartões e faixa de status) para manter consistência entre telas.
- Configuração de estados principais (carregando, erro, vazio, sucesso).
- Validação visual de responsividade (mobile - desktop) e captura de prints para documentação.
- Organização de anotações de design/acessibilidade diretamente no contexto das telas, acelerando alinhamentos.

### 3.2 Objetivos

&emsp;Este protótipo de alta fidelidade entrega o fluxo essencial:
1. Tela inicial (entrada do sistema e caminhos principais).  
2. Criar conta (cadastro) e Login (controle de acesso institucional).  
3. Consulta de ART (formulário simples).  
4. Resultado da consulta (dados estruturados da ART e status).

### 3.3 Design System
&emsp; Base adotada: Material Design 3 (MD3), com visual neutro e ênfase em formulários, leitura e alto contraste.

Por quê MD3 neste contexto:
- Acessibilidade e boas práticas nativas (foco visível, hierarquia tipográfica, alvos de toque, densidade de informação), alinhado as Diretrizes de Acessibilidade para Conteúdo Web (Web Content Accessibility Guidelines - WCAG) 2.1/2.2 e ao Modelo de Acessibilidade em Governo Eletrônico (eMAG).  
- Padronização de tokens (cores, tipografia, espaçamento, raios/sombras) e componentes (inputs, botões, cartões) facilita escalar mantendo consistência.  
- Cross-platform (web/mobile) e implementação simples.  
- Neutralidade visual adequada a contexto público: foco em clareza, legibilidade e evidências, não em branding forte.

Tokens principais:
- Tipografia: família sem serifa, com corpo confortável para leitura e títulos com ênfase moderada; hierarquia clara entre títulos, subtítulos e texto.  
- Cores: paleta neutra com superfícies claras e texto escuro; botões e chamadas com alto contraste; estados de foco/realce utilizam cor institucional de fácil identificação.  
- Espaçamentos: escala consistente de pequenos a grandes, garantindo respiro entre campos e agrupamentos; campos têm altura confortável ao toque.  
- Raios e sombras: cantos levemente arredondados; sombras discretas para separar cartões do fundo sem poluir visualmente.

### 3.4 Acessibilidade
&emsp; A acessibilidade foi tratada como requisito de produto e critério de aceite desde o protótipo: priorizamos percepção, operação e compreensão do conteúdo por diferentes perfis de uso (teclado, leitor de tela, baixa visão e telas pequenas). Validamos o foco visível, a leitura da área “Output” por leitores de tela e a clareza das mensagens. As decisões de interface seguem as Diretrizes de Acessibilidade para Conteúdo Web (Web Content Accessibility Guidelines — WCAG) 2.1/2.2 e o Modelo de Acessibilidade em Governo Eletrônico (eMAG), garantindo inclusão desde o desenho da UI.

- Contraste adequado em elementos críticos.
- Foco e teclado: foco sempre visível e ordem de tabulação natural, sem armadilhas.
- Rotulagem e semântica: rótulos acima dos campos; placeholders apenas como apoio.
- Leitores de tela: uso de `aria-*` quando necessário; área “Output” com `aria-live` apropriado.
- Alvos de toque com dimensões e espaçamento confortáveis.
- Mensagens de erro textuais (não apenas cor) + ícone, orientando a correção.
- Padrões locais: `lang="pt-BR"` e máscaras/validações adequadas.

### 3.5 Privacy by Design
&emsp; A privacidade foi considerada desde o desenho da UI: exibimos apenas os atributos indispensáveis da ART a atividade de fiscalização (minimização), restringimos consulta e registro de observações a perfis autenticados por identidade funcional (controle de acesso) e providenciamos transparência por meio do status destacado em “Output” e da trilha no campo “Observação”. A sessão evita carregar dados sensíveis sem ação explícita do usuário. Essas medidas asseguram que a interface apoie políticas institucionais sem expor informações além do necessário.

### 3.6 Consistência com o wireframe
&emsp;O hi-fi permaneceu fiel ao wireframe em hierarquia de páginas, posicionamento do botão de ação principal (Call to Action — CTA) e distribuição do conteúdo, preservando o padrão de formulário a esquerda e cartão de resultado a direita nas telas de consulta, além de títulos e rótulos previstos. Ajustamos, de forma intencional, a faixa de status “Output” no topo do cartão para tornar o pós-ação inequívoco, incluímos o campo “Observação” para registro estruturado do auditor, refinamos densidade e espaçamentos para melhorar leitura em desktop e mobile e padronizamos títulos de seção (por exemplo, Informações da ART). Como desvio planejado, o wireframe original previa apenas dados estáticos; o produto final contemplará a sinalização de risco e a explicabilidade do modelo. O layout já reserva área e padrões para esses elementos, permitindo a evolução sem retrabalho.
### 3.7 Responsividade (mobile - desktop)
- Mobile-first: em telas pequenas, conteúdo em uma coluna; botões usam largura total e cartões ficam empilhados.
- Tablets/desktop: quando há espaço, a consulta exibe formulário a esquerda e cartão de resultado a direita; cartões mantêm largura máxima confortável para leitura.
- Tipografia e interação: tamanho base legível; títulos escalam de forma proporcional; áreas clicáveis permanecem confortáveis em todos os tamanhos de tela.
- Comportamentos comuns: estados de carregamento, erro e vazio mantêm a mesma lógica e posicionamento entre tamanhos de tela.

### 3.8 Telas
#### 3.8.1 Tela inicial (Seleção de caminho)

<div align="center">
<p>Imagem 3: Captura de Tela</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1757689345/Captura_de_tela_2025-09-12_120210_jtcgot.png">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

&emsp;Decisões: entrada limpa; “Criar Conta” (primário) + “Login” (neutro) destacam acesso autenticado; “Consultar ART” aparece como ação rápida condicionada a política futura.

#### 3.8.2 Cadastro

<div align="center">
<p>Imagem 4: Captura de Tela</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1757689161/Captura_de_tela_2025-09-12_115814_eixk5x.png">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

&emsp;Decisões: formulário mínimo (Nome, E-mail, Identidade Funcional); consentimento/cookies antes da submissão; validações (máscara de e-mail; regras para identidade)

#### 3.8.3 Login

<div align="center">
<p>Imagem 5: Captura de Tela</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1757689161/Captura_de_tela_2025-09-12_115830_mzpqt1.png">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

&emsp;Decisões: campos essenciais; link para política; CTA claro; link para criar conta; tabulação/foco testados.

#### 3.8.4 Consultar ART

<div align="center">
<p>Imagem 6: Captura de Tela</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1757689161/Captura_de_tela_2025-09-12_115753_rkxqjk.png">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

&emsp;Decisões: campo único reduz carga cognitiva; CTA destacado; estado vazio à direita com placeholders antecipa o que virá.

&emsp;Link para nosso protótipo de alta fidelidade no lovable: https://ui-canvas-vibe.lovable.app/

### 3.9 Limitações do protótipo (MVP)
&emsp;Por se tratar de um Produto Mínimo Viável (MVP), este protótipo apresenta limitações deliberadas para acelerar aprendizado:
- Sem integrações reais: dados de ART exibidos como exemplo; não há conexão com back-end.
- Autenticação simulada: telas de login/cadastro representam o fluxo e as regras visuais, mas não executam logon único (Single Sign-On/SSO) ou autenticação multifator (MFA) reais.
- Estados e mensagens: sucesso/erro/vazio são simulados para validar linguagem e posicionamento, não a lógica final.
- Risco/explicabilidade: a área para score de risco e fatores explicativos está reservada, mas ainda sem cálculo integrado.
- Acessibilidade auditada parcialmente: heurística aplicada; auditorias completas serão feitas na versão integrada.
- Segurança e privacidade: diretrizes refletem o comportamento da interface do usuário; controles efetivos (logs, perfis, expiração de sessão) dependem da implementação.
- Performance e telemetria: não há métricas reais de carregamento; instrumentação será adicionada no desenvolvimento.

&emsp;Implicação: os resultados de usabilidade aqui são válidos para navegação, legibilidade e entendimento do fluxo, mas não substituem testes funcionais com dados reais.

### 3.10 Conclusão
&emsp;O protótipo de alta fidelidade cumpre o objetivo central de oferecer uma interface clara e acessível para consulta de ARTs, reduzindo a carga cognitiva do auditor e já preparada para incorporar sinais de risco gerados por IA com explicabilidade; as decisões de Design System (Material Design 3), hierarquia tipográfica, contraste, padronização de componentes e tratamento consistente de estados (carregando/erro/vazio/sucesso), somadas a Privacy by Design (minimização de dados, controle de acesso por perfil), alinham o produto às diretrizes WCAG/eMAG. Os principais trade-offs foram intencionais: priorizamos uma estética neutra e funcional, legibilidade e previsibilidade de comportamento, em vez de personalização visual, e postergamos a exposição do score de risco e dos fatores explicativos para a próxima iteração, preservando desde já área e padrões para integrá-los sem retrabalho. Na prática, isso melhora o trabalho do auditor porque o fluxo enxuto (tela inicial - login/cadastro - consulta - resultado) elimina passos desnecessários, torna explícito o que fazer e onde olhar, estabiliza a localização de CTAs e mensagens de estado, e facilita a documentação de evidências no campo “Observação”, reduzindo tempo de busca, erros operacionais e retrabalho, e favorecendo decisões rápidas e fundamentadas.

### 4. Relatório de Otimização e Avaliação de Métricas

#### 4.1 Melhorias Implementadas no Modelo de Rede Neural

#### 4.1 Melhorias Implementadas no Modelo de Rede Neural

&emsp;Antes da avaliação formal das métricas de desempenho, foram realizadas melhorias estruturais e metodológicas no modelo de rede neural. Essas alterações visaram aprimorar a capacidade de generalização, lidar melhor com o desbalanceamento de classes e refinar a função de perda e otimização. Abaixo estão descritas as principais mudanças, suas fundamentações técnicas, explicações matemáticas e impactos esperados no desempenho do modelo.

##### 4.1.1 Balanceamento de Classes (Classes Balanceadas + Pesos Desbalanceados)

**Descrição Técnica**  
&emsp;O treinamento foi realizado forçando a amostragem balanceada entre classes, de modo a garantir que o modelo tivesse exposição suficiente tanto para casos de fraude quanto para casos legítimos. No entanto, na função de perda, foram mantidos pesos desbalanceados, refletindo a importância relativa das classes.

**Justificativa Matemática**  
&emsp;A função de perda ponderada pode ser escrita como:

$\mathcal{L} = -\frac{1}{N} \sum_{i=1}^N w_{y_i} \cdot \log(p_{y_i})$

&emsp;onde $w_{y_i}$ é o peso da classe real da amostra $i$. Dessa forma, mesmo com amostragem balanceada, a penalização dos erros é maior para classes minoritárias (fraudes), evitando que o modelo negligencie esses casos.

**Motivação para escolha da técnica**  
&emsp;Essa técnica de balanceamento de classes foi escolhida porque permite expor o modelo a exemplos suficientes da classe minoritária sem gerar overfitting por replicação excessiva, como poderia ocorrer em métodos de oversampling sintético. Apenas ajustar pesos sem balancear a amostragem poderia resultar em batches com pouca representatividade de fraudes, prejudicando o aprendizado. Assim, essa combinação equilibra a exposição e a penalização de erros, oferecendo melhor performance em recall e F1-score em cenários desbalanceados.

**Impacto no Modelo**  
- Reduz risco de viés para a classe majoritária.  
- Melhora recall da classe minoritária (fraudes).  
- Favorece equilíbrio entre precisão e recall, impactando positivamente o F1-score.  


##### 4.1.2 Função de Perda: Sparse Categorical Crossentropy com Label Smoothing (0.05)

**Descrição Técnica**  
&emsp;Foi utilizada a função de perda `SparseCategoricalCrossentropy` com **label smoothing** de 0.05. Isso significa que, ao invés de tratar a classe verdadeira como probabilidade 100%, foi atribuída uma pequena incerteza distribuída nas demais classes.

**Justificativa Matemática**  
&emsp;No label smoothing, o rótulo one-hot $y$ é ajustado para:

$
y' = (1 - \epsilon) \cdot y + \frac{\epsilon}{K}
$

&emsp;onde $\epsilon = 0.05$ e $K$ é o número de classes. Isso reduz a confiança absoluta do modelo, evitando overfitting.

**Motivação para escolha da técnica**  
&emsp;O label smoothing foi escolhido visando reduzir a confiança excessiva do modelo sem comprometer sua capacidade de aprendizado, o que é especialmente importante em problemas de fraude com rótulos potencialmente ruidosos. Alternativas como L1/L2 mais agressivos ou early stopping poderiam limitar a capacidade de aprendizado da classe minoritária, enquanto técnicas como focal loss adicionam complexidade de parametrização. Dessa forma, o label smoothing oferece uma regularização suave e eficaz, aumentando a robustez e a generalização do modelo.

**Impacto no Modelo**  
- Reduz sensibilidade a ruídos nos rótulos.  
- Melhora generalização em dados de teste.  
- Aumenta robustez, reduzindo overconfiança das previsões (softmax saturado).  


##### 4.1.3 Bayesian Search (Otimização de Hiperparâmetros)

**Descrição Técnica**  
&emsp;Foi aplicada uma busca Bayesiana para otimização de hiperparâmetros, em substituição a grid search ou random search. O método utiliza um modelo probabilístico para selecionar os próximos pontos a serem avaliados, explorando regiões promissoras do espaço de busca.

**Justificativa Matemática**  
&emsp;A otimização Bayesiana se baseia em um modelo de função objetivo $f(x)$, aproximado por um processo Gaussiano. A escolha do próximo ponto é feita pela função de aquisição:

$x_{next} = \arg\max_x \, \alpha(x; f)$

&emsp;onde $\alpha$ busca balancear exploração e exploração.

**Motivação para escolha da técnica**  
&emsp;A escolha pelo Bayesian Search se justifica pela eficiência em explorar o espaço de hiperparâmetros de forma inteligente, ao contrário do Grid Search, que é computacionalmente caro, ou do Random Search, que pode perder regiões promissoras. A modelagem probabilística permite selecionar pontos com maior potencial de melhorar métricas críticas como F1-score e AUC-ROC, reduzindo o número de iterações necessárias e oferecendo melhor aproveitamento dos recursos computacionais.

**Impacto no Modelo**  
- Encontrar combinações mais eficazes de hiperparâmetros em menos iterações.  
- Maior eficiência computacional.  
- Possibilidade de atingir configurações de rede que maximizem métricas como F1-score e AUC-ROC.  


##### 4.1.4 Otimizador: AdamW

**Descrição Técnica**  
&emsp;Foi adotado o otimizador **AdamW**, uma variação do Adam que incorpora weight decay de forma desacoplada, melhorando a regularização do modelo.

**Justificativa Matemática**  
&emsp;Enquanto o Adam tradicional aplica L2 regularization diretamente nos gradientes, o AdamW atualiza os pesos como:

$\theta_{t+1} = \theta_t - \eta \left( \frac{\hat{m}_t}{\sqrt{\hat{v}_t} + \epsilon} + \lambda \theta_t \right)$

&emsp;onde $\lambda$ é o coeficiente de decaimento. Isso separa claramente o ajuste por gradiente da regularização, evitando sobreajuste.

**Motivação para escolha da técnica**  
&emsp;AdamW foi selecionado porque combina a rapidez e estabilidade do Adam com uma regularização explícita, desacoplada do gradiente, o que é crucial para evitar overfitting em redes profundas com dados desbalanceados. Alternativas como SGD convergem mais lentamente e requerem ajuste manual de learning rate, enquanto RMSProp não oferece a mesma regularização eficiente. Adam puro poderia levar a sobreajuste, tornando AdamW a escolha ideal para este contexto.

**Impacto no Modelo**  
- Melhor convergência em redes profundas.  
- Redução de overfitting.  
- Estabilidade no treinamento com dados desbalanceados.  


##### 4.1.5 Arquitetura da Rede

- **Camada de Entrada**  
  Recebe as sequências de tokens.  
- **Embedding (Word2Vec)**  
  Representação distribuída das palavras em um espaço vetorial contínuo.  
- **GRU Bidirecional (com regularização L2)**  
  Capta dependências sequenciais em ambas direções, com penalização para evitar overfitting.  
- **Layer Normalization**  
  Normaliza ativações por camada, acelerando e estabilizando o treinamento.  
- **Dropout**  
  Desativa aleatoriamente unidades durante o treino, evitando coadaptação excessiva.  
- **Camada de Saída Softmax (com regularização L2)**  
  Produz distribuição de probabilidade entre classes.  

**Motivação para escolha da arquitetura**  
&emsp;A arquitetura foi escolhida para capturar eficientemente o contexto sequencial e semântico dos dados. A combinação de Word2Vec e GRU bidirecional permite modelar relações contextuais em ambas as direções, sendo mais eficiente que LSTM ou embeddings one-hot que não capturam semântica profunda. Layer Normalization e Dropout foram incluídos para reduzir overfitting sem comprometer o aprendizado, e a camada de saída Softmax com regularização L2 garante previsões calibradas, especialmente importantes em cenários de classes desbalanceadas.

**Impacto no Modelo**  
- Melhor captura de contexto semântico (embedding + GRU bidirecional).  
- Redução de overfitting (L2 + dropout).  
- Maior estabilidade no treinamento (layer normalization).  
- Saídas mais calibradas para classificação (softmax regularizado).  

##### 4.1.6 Conexão com a Avaliação de Métricas

&emsp;Essas melhorias foram aplicadas com o objetivo de aumentar **recall** e **F1-score**, garantindo que fraudes sejam detectadas de forma mais consistente, sem comprometer drasticamente a precisão. Além disso, mecanismos de regularização (label smoothing, dropout, AdamW, L2) foram adicionados para reforçar a **capacidade de generalização**, ponto que será avaliado de forma crítica na próxima seção de **Avaliação de Métricas**.  

&emsp;As melhorias introduzidas visam equilibrar **capacidade preditiva**, **generalização** e **eficiência computacional**. Ao combinar técnicas de balanceamento de classes, ajustes na função de perda, otimização bayesiana de hiperparâmetros e uma arquitetura robusta de rede neural, espera-se obter ganhos significativos em métricas centrais como recall, F1-score e AUC-ROC. A seguir, a análise detalhada das métricas fornecerá evidências quantitativas desses avanços.

#### 4.2 Resultados Obtidos

##### 4.2.1 Apresentação das Novas Métricas
&emsp; Após a aplicação das técnicas de otimização, o modelo apresentou avanços significativos em métricas de classificação. A **acurácia** atingiu 0.80, indicando que 80% das previsões totais foram corretas. O **macro F1-score** alcançou 0.78, representando um equilíbrio no desempenho entre classes, especialmente relevante em cenários desbalanceados. Já o **AUC Macro** de 0.95 demonstrou excelente capacidade de separação entre classes, mesmo quando há sobreposição de padrões.  

&emsp; Além das métricas globais, os resultados por classe foram expressivos: a classe 0 (não anulada) subiu de F1 = 0.13 para F1 = 0.86, enquanto a classe 1 (anulada) passou de 0.64 para 0.84. Isso mostra que o modelo não apenas melhorou na detecção de fraudes, mas também reduziu drasticamente os falsos positivos em registros legítimos.

##### 4.2.2 Correlação das Técnicas com as Melhorias
&emsp; As melhorias observadas no desempenho do modelo estão diretamente relacionadas às técnicas aplicadas durante o processo de otimização. O balanceamento de classes aliado a pesos desbalanceados foi fundamental para corrigir o viés inicial do modelo, que praticamente ignorava a classe 0 (não anulada). Essa estratégia garantiu maior exposição a registros legítimos durante o treinamento e aumentou a penalização nos erros cometidos sobre essa classe, o que explica o salto do F1-score de 0.13 para 0.86.  

&emsp; A introdução do **label smoothing** (0.05) contribuiu para reduzir a superconfiança do modelo nas predições, evitando que ele tratasse cada previsão como absoluta. Esse ajuste trouxe maior calibração às probabilidades geradas pela camada softmax, impactando positivamente o **AUC macro**, que atingiu 0.95. Esse ganho mostra que o modelo passou a separar melhor as diferentes classes, mesmo em situações de maior sobreposição.  

&emsp; A aplicação da **busca Bayesiana** para otimização de hiperparâmetros foi decisiva para alcançar um equilíbrio entre aprendizado e generalização. Diferentemente de uma busca exaustiva ou aleatória, a abordagem bayesiana direciona os experimentos para regiões mais promissoras do espaço de busca, encontrando combinações eficazes de dropout, número de unidades e taxa de aprendizado. Essa técnica resultou em ganhos expressivos no **macro F1** e na **acurácia**, que evoluiu de 49% para 80%.  

&emsp; O uso do **otimizador AdamW** também desempenhou papel relevante ao desacoplar o weight decay da atualização dos gradientes. Isso trouxe maior estabilidade no processo de convergência, permitindo que o modelo alcançasse melhores resultados sem sofrer com overfitting. Na prática, essa regularização extra foi responsável por aumentar a confiabilidade do modelo em dados de teste, refletindo diretamente na acurácia.  

&emsp; Por fim, a **arquitetura GRU bidirecional com regularizações (dropout, L2 e normalização por camada)** foi a responsável por capturar de forma mais eficaz as dependências temporais e semânticas presentes nos dados, sem sacrificar a generalização. Essa combinação garantiu que o modelo mantivesse bom desempenho mesmo em classes com menor suporte, como a classe 3, cujo F1 chegou a 0.63.  

&emsp; Em resumo, cada técnica contribuiu de maneira específica para as melhorias obtidas:  
- **Balanceamento de classes + pesos desbalanceados** → recuperação da classe 0.  
- **Label smoothing** → maior calibração das predições (AUC macro).  
- **Busca Bayesiana** → escolha de hiperparâmetros mais eficazes, elevando F1 e acurácia.  
- **AdamW** → estabilidade e melhor convergência.  
- **Arquitetura GRU + regularizações** → maior robustez e equilíbrio entre classes.


##### 4.2.3 Resumo Executivo e Comparação com o Modelo Anterior
&emsp; A tabela a seguir resume a evolução das métricas, comparando o modelo inicial e o modelo otimizado:

<div align="center"> 

| Métrica / Classe             | Modelo Inicial | Modelo Otimizado |
|-------------------------------|----------------|------------------|
| Melhor F1 (CV)               | 0.51           | 0.77             |
| Acurácia (teste)             | 0.49           | 0.80             |
| Macro F1 (teste)             | 0.38           | 0.78             |
| AUC Macro (teste)            | —              | 0.95             |
| Classe 0 (F1)                | 0.13           | 0.86             |
| Classe 1 (F1)                | 0.64           | 0.84             |
| Classe 2 (F1)                | —              | 0.81             |
| Classe 3 (F1)                | —              | 0.63             |

</div>

&emsp; Nota-se que o modelo inicial tinha desempenho muito limitado, com viés para a classe “anulada” e incapacidade de identificar adequadamente registros não anulados. A versão otimizada dobrou o macro F1 e aumentou substancialmente a acurácia, mostrando-se muito mais confiável e balanceada.

#### 4.3 Visualizações e Análise dos Resultados  

&emsp;Nesta seção, apresentamos as principais visualizações elaboradas a partir dos dados coletados, com o objetivo de facilitar a compreensão dos resultados obtidos. As representações gráficas permitem identificar padrões, tendências e correlações que não seriam facilmente percebidas apenas por meio de tabelas ou descrições textuais. A análise das visualizações complementa os achados quantitativos e fornece suporte para a geração de insights relevantes ao projeto.

##### 4.3.1 Training and Validation Loss
&emsp;Este gráfico mostra a evolução da função de perda (loss) durante o treinamento (linha azul) e a validação (linha laranja). Observa-se uma tendência decrescente em ambas as curvas, indicando que o modelo aprendeu padrões relevantes nos dados sem apresentar sinais significativos de overfitting.  

&emsp;**Relevância para o projeto:** o gráfico de validation loss confirma que o modelo está generalizando bem, ou seja, não está apenas “decorando” os exemplos de treino, mas aprendendo padrões que podem ser aplicados na detecção de fraudes reais.  

<div align="center"> 
<p>Imagem 7: Training and Validation Loss</p> 
<img src="https://res.cloudinary.com/djeve32p7/image/upload/v1757684827/image_8_uarw4o.png"> 
<sub>Material produzido pelos autores, 2025</sub> 
</div> 
<br>

#### 4.3.2 Curvas ROC (Receiver Operating Characteristic)
&emsp;As curvas ROC ilustram o desempenho do modelo para cada classe, mostrando a relação entre a taxa de verdadeiros positivos (TPR) e a taxa de falsos positivos (FPR).  

&emsp;Todas as classes apresentaram AUCs acima de 0.90, destacando a classe engenheiro agrônomo (AUC = 0.98).  

&emsp;**Relevância para o projeto:** nesse gráfico quanto maior o AUC, mais o modelo consegue diferenciar entre atividades legítimas e suspeitas. Isso é essencial para reduzir tanto falsos positivos (evitando alarmes indevidos) quanto falsos negativos (fraudes que passam despercebidas).  

<div align="center"> 
<p>Imagem 8: Curvas ROC</p> 
<img src="https://res.cloudinary.com/djeve32p7/image/upload/v1757684828/image_7_oju0le.png"> 
<sub>Material produzido pelos autores, 2025</sub> 
</div> 
<br>

#### 4.3.3 Matriz de Confusão
&emsp;A matriz de confusão detalha o desempenho do modelo para cada classe, mostrando os acertos (diagonal principal) e os erros (fora da diagonal). Nota-se uma forte concentração de acertos em engenheiro civil e engenheiro eletricista. Alguns erros de classificação entre engenheiro mecânico e engenheiro civil ainda aparecem.  

&emsp;**Relevância para o projeto:** a matriz evidencia onde o modelo é mais confiável e onde ainda pode melhorar. Isso permite calibrar ajustes futuros e direcionar técnicas de *data augmentation* ou balanceamento de dados.  

<div align="center"> 
<p>Imagem 9: Matriz de Confusão</p> 
<img src="https://res.cloudinary.com/djeve32p7/image/upload/v1757684828/image_6_r1tarp.png"> 
<sub>Material produzido pelos autores, 2025</sub> 
</div> 
<br>

#### 4.3.4 Distribuição das Classes no Conjunto de Teste
&emsp;Este gráfico mostra a quantidade de amostras reais em cada classe. Observa-se um desequilíbrio significativo: engenheiro civil domina o conjunto de dados, enquanto engenheiro agrônomo tem bem menos exemplos.  

&emsp;**Relevância para o projeto:** o desbalanceamento de classes pode afetar a performance do modelo, levando a um viés para a classe majoritária. Identificar isso é fundamental para aplicar técnicas de balanceamento (*oversampling*, *undersampling* ou geração sintética de dados).  

<div align="center"> 
<p>Imagem 10: Distribuição das Classes no Conjunto de Teste</p> 
<img src="https://res.cloudinary.com/djeve32p7/image/upload/v1757684828/image_5_zvjmch.png"> 
<sub>Material produzido pelos autores, 2025</sub> 
</div> 
<br>

#### 4.3.5 Distribuição das Classes nas Predições
&emsp;Este gráfico mostra como o modelo distribuiu suas predições entre as classes.  

&emsp;Há uma boa correspondência com a distribuição real (gráfico anterior), mas percebe-se uma leve tendência do modelo em superestimar engenheiro civil e subestimar engenheiro agrônomo.  

&emsp;**Relevância para o projeto:** garante que o modelo não está colapsando em apenas uma classe. Porém, o viés em direção à classe majoritária reforça a necessidade de balanceamento dos dados para maior equidade nas predições.  

<div align="center"> 
<p>Imagem 11: Distribuição das Classes nas Predições</p> 
<img src="https://res.cloudinary.com/djeve32p7/image/upload/v1757684828/image_4_pkat8y.png"> 
<sub>Material produzido pelos autores, 2025</sub> 
</div> 
<br>


#### 4.4 Conclusão e Insights

&emsp;A avaliação das métricas e visualizações confirma que o modelo otimizado apresenta excelente desempenho geral, com ganhos expressivos em relação à versão inicial. Os principais resultados incluem:  

- &emsp;**Baixa perda em validação →** indica boa capacidade de generalização.  
- &emsp;**Altos valores de AUC (>0.90) →** o modelo distingue com alta precisão comportamentos legítimos e suspeitos.  
- &emsp;**Melhor equilíbrio entre classes →** reduziu o viés para a classe majoritária e ampliou a sensibilidade nas demais.  

&emsp;No contexto do projeto, esses avanços se traduzem em **maior confiabilidade operacional** na detecção de fraudes, reduzindo tanto **falsos negativos** (fraudes não detectadas) quanto **falsos positivos** (investigações desnecessárias). Esse equilíbrio fortalece a tomada de decisão das áreas de negócio e auditoria, aumentando a eficiência e a segurança do processo.  

##### **Análise dos Erros e Oportunidades de Melhoria**

&emsp;Apesar dos resultados satisfatórios, a análise da **matriz de confusão** e da **distribuição das predições** revela alguns padrões de erro relevantes:  

- &emsp;**Superestimação da classe “engenheiro civil”** e **subestimação da classe “engenheiro agrônomo”**, reflexo do desbalanceamento de dados.  
- &emsp;**Erros recorrentes entre engenheiro civil e engenheiro mecânico**, possivelmente devido à sobreposição semântica e à ausência de atributos discriminativos mais fortes.  

&emsp;Para mitigar essas falhas, recomenda-se:  
1. Aplicar técnicas de **balanceamento de classes**, como *SMOTE* ou *undersampling*.  
2. Investir em **feature engineering** para criar variáveis que capturem diferenças sutis entre categorias.  
3. Explorar **modelos ensemble** (como *XGBoost* ou *Stacking*) para suavizar o impacto de vieses individuais.  

##### **Síntese Executiva**

&emsp;O modelo otimizado representa um salto significativo de performance — com aumento de mais de 100% no *macro F1* e *acurácia* acima de 0.80 — e mostra-se tecnicamente robusto e aplicável a cenários reais.  

&emsp;Em termos práticos, isso significa **maior precisão na triagem de registros**, **redução de custos operacionais** e **fortalecimento da governança de dados**. Assim, o sistema proposto se consolida como uma **ferramenta confiável e escalável** para apoiar o combate a fraudes no contexto do CREA, equilibrando performance técnica e valor estratégico.  


# 5. Referências

1. ROHR, R. Análise Pestel: o que é, por que usar e como fazer. Disponível em: <https://mereo.com/hub/analise-pestel/>.

2. WIKIPEDIA. Business model canvas. Disponível em: https://en.wikipedia.org/wiki/Business_model_canvas
. Acesso em: 8 set. 2025. (Últ. edição em 20 fev. 2025).

3. SEBRAE. Business Model Canvas: o guia completo – sobre o Business Model Canvas. Disponível em: https://canvas-apps.pr.sebrae.com.br/sobre
. Acesso em: 8 set. 2025.

4. CHUNG, Junyoung; GULCEHRE, Caglar; CHO, KyungHyun; BENGIO, Yoshua. Empirical Evaluation of Gated Recurrent Neural Networks on Sequence Modeling. 2014. Disponível em: https://arxiv.org/abs/1412.3555
. Acesso em: 12 set. 2025.

5. DEY, Rahul; SALEM, Fathi M. Gate-Variants of Gated Recurrent Unit Neural Networks. 2017. Disponível em: https://arxiv.org/pdf/1701.05923
. Acesso em: 12 set. 2025.

6. SNOEK, Jasper; LEE, Hugo; ADAMS, Ryan P. Practical Bayesian Optimization of Machine Learning Algorithms. 2012. Disponível em: https://arxiv.org/abs/1206.2944
. Acesso em: 12 set. 2025.

7. FRAZIER, Peter I. A Tutorial on Bayesian Optimization. 2018. Disponível em: https://arxiv.org/abs/1807.02811
. Acesso em: 12 set. 2025.

8. MÜLLER, Roman. When Does Label Smoothing Help? 2019. Disponível em: https://arxiv.org/abs/1906.02629
. Acesso em: 12 set. 2025.

9. ZHANG, Chao; YUAN, Liang; LI, Yifan; LIU, Zhiqiang; WANG, Qian; LI, Yiming; LIU, Wei. Delving Deep into Label Smoothing. 2020. Disponível em: https://arxiv.org/pdf/2011.12562
. Acesso em: 12 set. 2025.

10. LI, Wenlong; LI, Yiming; LIU, Wei. Regularization via Structural Label Smoothing. 2020. Disponível em: https://proceedings.mlr.press/v108/li20e/li20e.pdf
. Acesso em: 12 set. 2025.

11. LOSHCHILOV, Ilya; HUTTER, Frank. Decoupled Weight Decay Regularization. 2017. Disponível em: https://arxiv.org/abs/1711.05101
. Acesso em: 12 set. 2025.

12. PYTORCH DOCUMENTATION. AdamW Optimizer. Disponível em: https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html
. Acesso em: 12 set. 2025.
