# Sprint 1

**Sumário**
- [Sprint 1](#sprint-1)
  - [1. Introdução](#1-introdução)
  - [2. Canvas Proposta de Valor](#2-canvas-proposta-de-valor)
    - [Texto Complementar](#texto-complementar)
      - [Jobs-to-be-done](#jobs-to-be-done)
      - [Pains (Dores)](#pains-dores)
      - [Gains (Ganhos)](#gains-ganhos)
      - [Products \& Services (Produtos e Serviços)](#products--services-produtos-e-serviços)
      - [Pain Relievers (Aliviadores de dor)](#pain-relievers-aliviadores-de-dor)
      - [Gain creators (Criadores de ganhos)](#gain-creators-criadores-de-ganhos)
      - [Conclusão](#conclusão)
  - [3. Matriz de riscos](#3-matriz-de-riscos)
    - [Textos Complementares da Matriz de Risco](#textos-complementares-da-matriz-de-risco)
    - [Conclusão](#conclusão-1)
  - [4. Personas e Antipersonas](#4-personas-e-antipersonas)
    - [4.1 Personas](#41-personas)
      - [Persona 1 — Rogério Almeida](#persona-1--rogério-almeida)
      - [Background](#background)
      - [Dores, Necessidades e Desejos](#dores-necessidades-e-desejos)
      - [Mapeamento por Etapa do Processo](#mapeamento-por-etapa-do-processo)
      - [Critérios Numéricos para Revisão](#critérios-numéricos-para-revisão)
      - [Sinais Explícitos](#sinais-explícitos)
      - [Interesses e Hábitos](#interesses-e-hábitos)
      - [Nível de Letramento Digital](#nível-de-letramento-digital)
      - [Persona 2 — Patrícia Soares](#persona-2--patrícia-soares)
      - [Background](#background-1)
      - [Dores, Necessidades e Desejos](#dores-necessidades-e-desejos-1)
      - [Mapeamento por Etapa do Processo](#mapeamento-por-etapa-do-processo-1)
      - [Critérios Numéricos para Revisão](#critérios-numéricos-para-revisão-1)
      - [Sinais Explícitos](#sinais-explícitos-1)
      - [Interesses e Hábitos](#interesses-e-hábitos-1)
      - [Nível de Letramento Digital](#nível-de-letramento-digital-1)
    - [4.2 Antipersonas](#42-antipersonas)
      - [Antipersona 1 — Carla Menezes](#antipersona-1--carla-menezes)
      - [Background](#background-2)
      - [Dores, Necessidades e Desejos](#dores-necessidades-e-desejos-2)
      - [Mapeamento por Etapa do Processo](#mapeamento-por-etapa-do-processo-2)
      - [Critérios Numéricos para Revisão](#critérios-numéricos-para-revisão-2)
      - [Sinais Explícitos](#sinais-explícitos-2)
      - [Interesses e Hábitos](#interesses-e-hábitos-2)
      - [Nível de Letramento Digital](#nível-de-letramento-digital-2)
      - [Antipersona 2 — Paulo Nogueira](#antipersona-2--paulo-nogueira)
      - [Background](#background-3)
      - [Dores, Necessidades e Desejos](#dores-necessidades-e-desejos-3)
      - [Mapeamento por Etapa do Processo](#mapeamento-por-etapa-do-processo-3)
      - [Critérios Numéricos para Revisão Interna](#critérios-numéricos-para-revisão-interna)
      - [Sinais Explícitos (Falso Positivo)](#sinais-explícitos-falso-positivo)
      - [Interesses e Hábitos](#interesses-e-hábitos-3)
      - [Nível de Letramento Digital](#nível-de-letramento-digital-3)
    - [4.3 Conclusão](#43-conclusão)
  - [5. Análise e Preparação de Dados](#5-análise-e-preparação-de-dados)
    - [Introdução](#introdução)
    - [Extração de dados não estruturados](#extração-de-dados-não-estruturados)
    - [Análise dos dados](#análise-dos-dados)
      - [Introdução](#introdução-1)
      - [Metodologia e Ferramentas Utilizadas](#metodologia-e-ferramentas-utilizadas)
      - [Configuração do Ambiente](#configuração-do-ambiente)
      - [Análise Exploratória (EDA)](#análise-exploratória-eda)
        - [Análise de Qualidade dos Dados](#análise-de-qualidade-dos-dados)
      - [Análises Estatísticas](#análises-estatísticas)
        - [Análise da Variável Financeira (VL\_PAGO)](#análise-da-variável-financeira-vl_pago)
        - [Análise Temporal dos Dados](#análise-temporal-dos-dados)
      - [Análise Categórica e Distribuições](#análise-categórica-e-distribuições)
        - [Distribuição por Tipo de ART](#distribuição-por-tipo-de-art)
    - [Distribuição Geográfica](#distribuição-geográfica)
      - [Análise de Integridade e Consistência dos Dados](#análise-de-integridade-e-consistência-dos-dados)
        - [Detecção de Inconsistências Temporais](#detecção-de-inconsistências-temporais)
        - [Análise de Duplicatas](#análise-de-duplicatas)
      - [Hipóteses Investigadas](#hipóteses-investigadas)
        - [Hipótese 1: ARTs Emitidas Distante do Endereço do Profissional](#hipótese-1-arts-emitidas-distante-do-endereço-do-profissional)
        - [Hipótese 2: Concentração Temporal Anômala](#hipótese-2-concentração-temporal-anômala)
    - [Hipótese 3: Inconsistências Temporais Críticas](#hipótese-3-inconsistências-temporais-críticas)
        - [Hipótese 4: Valores Financeiros Suspeitos](#hipótese-4-valores-financeiros-suspeitos)
      - [Técnicas de Limpeza e Tratamento de Dados](#técnicas-de-limpeza-e-tratamento-de-dados)
        - [Tratamento de Datas](#tratamento-de-datas)
        - [Tratamento de Valores Numéricos](#tratamento-de-valores-numéricos)
        - [Padronização de Texto](#padronização-de-texto)
      - [Limitações e Desafios Encontrados](#limitações-e-desafios-encontrados)
        - [Desafios Técnicos](#desafios-técnicos)
        - [Limitações dos Dados](#limitações-dos-dados)
        - [Estratégias de Mitigação](#estratégias-de-mitigação)
      - [Insights e Descobertas Principais](#insights-e-descobertas-principais)
        - [Padrões Identificados](#padrões-identificados)
        - [Indicadores de Qualidade](#indicadores-de-qualidade)
        - [Oportunidades de Melhoria](#oportunidades-de-melhoria)
      - [Conclusões](#conclusões)
        - [Sobre a Metodologia Aplicada](#sobre-a-metodologia-aplicada)
        - [Sobre os Dados Analisados](#sobre-os-dados-analisados)
        - [Contribuição para a Área](#contribuição-para-a-área)
  - [6. Referências](#6-referências)

## 1. Introdução

&emsp;Este projeto tem como objetivo desenvolver uma solução baseada em inteligência artificial (DeepLearning) para apoiar o processo de fiscalização do CREA-SP. A iniciativa consiste em organizar e processar dados históricos de Anotações de Responsabilidade Técnica (ARTs) e de processos administrativos já investigados, de modo a treinar modelos capazes de identificar automaticamente fraudes, inconformidades e padrões atípicos. Além do modelo analítico, será entregue uma interface que permitirá aos auditores inserir ou carregar informações de uma ART e receber como resultado a probabilidade de irregularidade associada, acompanhada de fatores que justificam a análise.

&emsp;A relevância do projeto para o CREA-SP está em aprimorar a capacidade de fiscalização, reduzindo a dependência de denúncias externas e processos manuais. Com a solução, o parceiro de negócio poderá direcionar de forma mais eficiente seus recursos de auditoria, priorizando os casos de maior risco e aumentando a efetividade das ações de campo. Além disso, a criação de uma base estruturada e reutilizável de dados permitirá ao CREA-SP consolidar informações estratégicas para evoluções futuras e integração com outras iniciativas de inovação.

## 2. Canvas Proposta de Valor

&emsp;Proposta de valor canvas é uma ferramenta estratégica que permite testar, visualizar e aprimorar produtos e serviços por meio da compreensão das necessidades, desejos e desafios dos clientes ou usuários. Como evidenciado no artigo publicado pela G4 Educação, o intuito de se utilizar a Proposta de Valor Canvas, é entender melhor o valor do produto para os clientes, de uma forma intuitiva. Em suma, é uma declaração que transmite o que uma marca faz e como ela se difere dos concorrentes.

&emsp;Implementar essa ferramenta no projeto para o CREA possibilita tanto para a equipe desenvolvedora quanto para o cliente terem um alinhamento de expectativas mais eficaz, pois traz mais clareza sobre os interesses do cliente com o projeto, alinha a oferta com as necessidades (mostra como o projeto resolve os problemas ou potencializam os ganhos do client e evita criar soluções sem aderência), facilita a priorização de estratégias, permite uma comunicação mais objetiva (torna mais simples explicar para o cliente) e mostra lacunas não atendidas pelos concorrentes.

&emsp;Abaixo, encontra-se a proposta de valor canvas elaborada pelo Grupo 2. Vale ressaltar que, a imagem mostra apenas os tópicos principais; para uma compreensão mais aprofundada, recomenda-se a leitura do "Texto Complementar" e da "Conclusão", ambos localizados logo após a imagem. 

<p align="center">
  <img src="https://res.cloudinary.com/dwqrruflt/image/upload/canvasdevalor_hbofe5" width="500"/>
</p>

### Texto Complementar ###

#### Jobs-to-be-done ####

1. Identificar e fiscalizar possíveis casos de ARTs fraudulentas
  - Garantir a integridade do processo de registro de obras. Evitar que documentos falsos ou inconsistentes passem despercebidos. Apoiar o combate a fraudes de forma mais estruturada.

2. Mapear ARTs fraudulentas com maior assertividade
  - Reduzir erros de análise manual que comprometem o processo. Aumentar a eficiência das fiscalizações, priorizando casos críticos. Garantir que recursos sejam aplicados onde há maior risco.

3. Ampliar a transparência e rastreabilidade no processo de emissão e fiscalização de ARTs
  - Organizar registros de forma acessível e auditável. Permitir consultas rápidas e relatórios confiáveis. Aumentar a credibilidade perante órgãos reguladores e sociedade.

#### Pains (Dores) ####

4. Fiscalizações realizadas apenas por denúncias ou sorteio de obras
  - A seleção de casos ocorre de forma aleatória e pouco eficiente. Muitas situações críticas deixam de ser analisadas. O processo se torna lento e sujeito a falhas.

5. Ausência de controle centralizado sobre ARTs emitidas
  - As informações ficam dispersas em diferentes sistemas ou relatórios. A falta de integração dificulta o acompanhamento em tempo real. Isso gera lacunas no monitoramento de obras civis.

6. Engenheiros emitindo ARTs sem capacidade técnica adequada
  - Profissionais sem a qualificação necessária conseguem registrar obras. Isso compromete a qualidade técnica dos serviços prestados. Além disso, eleva os riscos de segurança e responsabilidade civil.

#### Gains (Ganhos) ####

7. Otimização do tempo da fiscalização
  - Reduz retrabalho em análises de baixo impacto. Permite focar nos casos de maior relevância. Eleva a produtividade sem aumentar custos.

8. Aumento do nível de assertividade na detecção de fraudes
  - Minimiza erros no processo de identificação de irregularidades. Aumenta a confiança nos resultados obtidos. Torna as ações mais direcionadas e eficazes.

9. Decisões mais ágeis e baseadas em dados
  - Fornece indicadores claros para priorizar ações. Evita decisões tomadas apenas pela experiência individual. Melhora a transparência e o embasamento técnico.

#### Products & Services (Produtos e Serviços) ####

10. Sistema antifraude baseado em Inteligência Artificial
  - Utiliza algoritmos para identificar padrões suspeitos. Garante maior velocidade no cruzamento de informações. Reduz a dependência exclusiva da análise manual.

11. Interface web intuitiva para melhor utilização
  - Facilita a navegação e o acesso dos usuários. Torna o sistema mais acessível para diferentes perfis. Melhora a usabilidade e reduz erros operacionais.

12. Automatização do processo de triagem
  - Classifica automaticamente os casos conforme seu risco. Elimina etapas repetitivas e manuais. Permite foco nas investigações realmente relevantes.

13. Maior controle e usabilidade de dados
  - Centraliza as informações em um ambiente único. Facilita consultas rápidas e geração de relatórios. Apoia a tomada de decisão de forma estruturada.

#### Pain Relievers (Aliviadores de dor) ####

14. Análises mais rápidas e precisas das ARTs
  - Reduz o tempo necessário para verificar documentos. Aumenta a confiabilidade das conclusões geradas. Torna o processo menos sujeito a erros humanos.

15. Maior assertividade nas análises feitas
  - Direciona recursos para fiscalizações de maior impacto. Evita desperdício de tempo em casos de baixo risco. Eleva a credibilidade do processo de fiscalização.

16. Facilidade para estabelecer prioridades nos processos de fiscalização
  - Define quais obras devem ser verificadas primeiro. Permite classificar riscos de forma objetiva. Dá mais clareza no planejamento das atividades.

#### Gain creators (Criadores de ganhos) ####

17. Aumento da confiabilidade e transparência nos registros
  - Garante que todas as informações estejam centralizadas e rastreáveis. Proporciona mais clareza na origem e no histórico de cada ART. Fortalece a credibilidade do processo perante profissionais, órgãos reguladores e sociedade.

18. Suporte à tomada de decisão mais ágil e informada
  - Oferece indicadores e relatórios estruturados em tempo real. Reduz a dependência de interpretações subjetivas ou apenas da experiência dos fiscais. Permite que decisões sejam embasadas em dados concretos e com maior rapidez.

19. Redução de riscos legais e financeiros para os envolvidos
  - Previne registros fraudulentos que possam comprometer a segurança de obras. Diminui a chance de processos judiciais e responsabilizações civis. Protege tanto os profissionais quanto as instituições de prejuízos e penalidades.

#### Conclusão ####

&emsp;A análise do Value Proposition Canvas evidencia que o cenário atual da fiscalização de ARTs apresenta dores significativas relacionadas à falta de integração, baixa assertividade na detecção de fraudes e excesso de processos manuais. Ao mesmo tempo, os fiscais e analistas têm como objetivo otimizar o tempo, apoiar suas decisões em dados confiáveis e ampliar a transparência no processo de registro e acompanhamento das obras.

&emsp;O sistema antifraude proposto, baseado em inteligência artificial e com interface intuitiva, responde de forma direta a essas necessidades. Ele centraliza informações, automatiza triagens e fornece relatórios auditáveis, atuando como um aliviador das principais dores mapeadas. Além disso, seus criadores de ganho reforçam aspectos estratégicos: aumentam a confiabilidade dos registros, reduzem riscos legais e fortalecem a tomada de decisão com dados concretos e ágeis.

&emsp;Assim, a proposta de valor não apenas corrige fragilidades existentes, mas também amplia os ganhos em produtividade e credibilidade. Dessa forma, o sistema se posiciona como um aliado para o CREA, garantindo maior eficiência no combate a fraudes e contribuindo para a integridade do setor de obras e serviços de engenharia.

## 3. Matriz de riscos
&emsp;A Matriz de Riscos, também conhecida como Matriz de Probabilidade e Impacto, é uma ferramenta de gestão que permite identificar, de forma visual, quais riscos exigem maior atenção. Por ser utilizada para priorizar riscos, sua aplicação é indicada na etapa de avaliação, sendo fundamental que a identificação dos riscos seja realizada previamente à utilização da ferramenta. 


&emsp;De acordo com Bianca Minetto Napoleão, mestre em informática formada em Engenharia de Computação pela UTFPR, a ferramenta é utilizada para ponderar desde riscos organizacionais de processos até riscos de um projeto, por exemplo. 

&emsp;Por ser uma “ferramenta viva”, ela sofrerá alterações ao decorrer do projeto para auxiliar o Grupo 2 a pautar os riscos e oportunidades gerados durante o desenvolvimento. Entretanto, apenas os componentes abordados na Matriz de Risco da Sprint 1 - primeiras duas semanas de trabalho - serão divulgados publicamente. 

&emsp;Segue abaixo a imagem com os riscos identificados na primeira Sprint e os textos complementares que aprofundam cada ponto:

<div align="center">
<p>Imagem X: Matriz de Risco - Ameaças</p>
<img src="https://res.cloudinary.com/dwqrruflt/image/upload/matrizderisco_ofsjiq">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

### Textos Complementares da Matriz de Risco ###


1. Comunicação Limitada com o Parceiro: 
    - Nível de Risco: Baixo 
    - Nível de Impacto: Baixo
    - Probabilidade: 90%
    - Contexto: Apesar de a comunicação direta entre o parceiro e o grupo estar limitada a cinco interações ao longo do desenvolvimento do projeto, a equipe já se encontra familiarizada com esse formato. Além disso, desde o início, o orientador demonstrou disponibilidade constante para esclarecer dúvidas, atender a solicitações e apoiar na resolução de eventuais imprevistos que possam surgir.
    - Plano de Mitigação: Caso ocorra algum imprevisto — seja relacionado à base de dados ou até mesmo a um desalinhamento de expectativas — o orientador será acionado imediatamente, para mitigar os riscos e buscar a solução mais adequada no menor tempo possível.

2. Atraso na Criação do Repositório GitHub
    - Nível de Risco: Médio
    - Nível de Impacto: Moderado
    - Probabilidade: 70%
    - Contexto: A criação tardia do repositório central pode comprometer a organização e dificultar a colaboração inicial entre os integrantes do grupo. Esse atraso impacta diretamente a integração do trabalho e pode gerar perda de tempo com retrabalhos.
    - Plano de Mitigação: Definir um responsável pela criação e configuração inicial do repositório logo no início do projeto, garantindo que todos os integrantes tenham acesso adequado e instruções claras de uso quando o repositório for disponibilizado ao grupo. Uma outra opção, seria os integrantes já criarem a documentação de seus artefatos em markdown. 

3. Falta de Mão de Obra – Escassa
    - Nível de Risco: Alto
    - Nível de Impacto: Muito Alto
    - Probabilidade: 70%
    - Contexto: O grupo 2 contém menos membros disponíveis dentre todos, portanto, caso exista a falta de algum integrante nos encontros de desenvolvimento e/ou na semana por questões de saúde e/ou por compromissos externos pode gerar sobrecarga em alguns membros da equipe, reduzindo a qualidade das entregas e aumentando os prazos de execução.
    - Plano de Mitigação: Realizar um planejamento detalhado de alocação de tarefas, colocando ao menos duas pessoas para realizarem o mesmo artefato reduzindo dependências críticas.

4. Atrasos no Desenvolvimento dos Artefatos
    - Nível de Risco: Alto
    - Nível de Impacto: Alto
    - Probabilidade: 50%
    - Contexto: O atraso na produção de entregáveis pode comprometer o cronograma do projeto e reduzir o tempo a testes e validações. Por conta da primeira semana a equipe já ter experienciado atrasos com prazos de entregas, o nível de probabilidade e impacto aumentou na percepção deles. 
    - Plano de Mitigação: Acompanhar o progresso das atividades através das Dailys e utilizar o Trello para fomentar correções e comunicações rápidas em caso de atrasos.

5. Modelo com Baixa Precisão
    - Nível de Risco: Alto
    - Nível de Impacto: Muito Alto
    - Probabilidade: 50%
    - Contexto: Caso o modelo desenvolvido apresente resultados com baixa precisão, a credibilidade do projeto pode ser afetada, comprometendo sua relevância prática e interesse do parceiro no projeto em desenvolvimento. A tendência desta probabilidade é cair, mas, como é um modelo novo que o grupo está começando a lidar, ela está mais alta. 
    - Plano de Mitigação: Revisar constantemente os parâmetros do modelo, impor validação cruzada, além de buscar feedback antecipado da professora de programação para detectar problemas de desempenho antes da entrega final.

6. Realizar Commit Direto na Main
    - Nível de Risco: Baixo
    - Nível de Impacto: Baixo
    - Probabilidade: 30%
    - Contexto: Commits diretos na branch principal podem gerar conflitos de código, perda de histórico e riscos de falhas em produção.
    - Plano de Mitigação: Estabelecer regras de versionamento (Git Flow), exigindo que todos os commits passem por pull requests, e revisões de código antes de serem incorporados à branch principal; todo artefato terá uma branch criada a partir da branch Dev. 

7. Dificuldade na Interpretação dos Dados
    - Nível de Risco: Médio
    - Nível de Impacto: Alto
    - Probabilidade: 30%
    - Contexto: A análise inadequada dos dados pode comprometer o desenvolvimento do projeto, levando a decisões incorretas e prejudicando a qualidade das entregas. O grupo já trabalhou com bases com bastante “poluição”, então, apesar de ter alguns termos técnicos para entender e se deparar com alguns desafios, eles serão superados rapidamente. 
    - Plano de Mitigação: Promover reuniões de estudo em grupo sobre análise de dados, além de utilizar ferramentas de visualização que auxiliem na interpretação de resultados e consultar a professora de programação quando necessário. 

8. Baixo Nível de Aderência dos Integrantes ao Projeto
    - Nível de Risco: Alto
    - Nível de Impacto: Muito Alto
    - Probabilidade: 30%
    - Contexto: O baixo engajamento dos integrantes pode gerar atrasos, falta de consistência nas entregas e sobrecarga em poucos membros da equipe. Todos os integrantes possuem compromissos profissionais fora com o Inteli, portanto, fazer a administração e estabelecer hierarquia de prioridades entre eles pode ser um desafio real a ser enfrentado pela equipe. Mas, ao mesmo tempo, cada integrante sabe da responsabilidade que tem com o projeto e parceiro. 
    - Plano de Mitigação: Estabelecer um cronograma de responsabilidades individuais e coletivas, mantendo reuniões de acompanhamento frequentes e incentivando a colaboração com base em metas claras. Caso algum integrante tenha um compromisso que afete seu trabalho no projeto, deve avisar previamente. 

9. Mão de Obra Mal Qualificada
    - Nível de Risco: Baixo
    - Nível de Impacto: Alto
    - Probabilidade: 10%
    - Contexto: A falta de qualificação técnica adequada para determinadas tarefas pode comprometer a qualidade das entregas e aumentar o retrabalho. Mas, o Grupo 2 possui integrantes com experiência de campo e habilidades técnicas necessárias para realizar o projeto - cada integrante do grupo possui uma área de destaque. 
    - Plano de Mitigação:  Compartilhamento de conhecimento dentro da equipe e apoio do orientador para suprir lacunas de dúvidas e inexperiência. 

10. Risco de Vazamento de Dados
    - Nível de Risco: Médio
    - Nível de Impacto: Muito Alto
    - Probabilidade: 10%
    - Contexto: O manuseio inadequado de informações pode resultar em exposição de dados e comprometer a credibilidade do projeto. Não apenas isso, mas também pode atingir negativamente a imagem do Inteli, CREA e a relação entre eles. 
    - Plano de Mitigação: Questionar o parceiro sobre os dados compartilhados - se caso existisse a possibilidade de vazamento qual seria o nível de impacto e risco - e entender quais são os cuidados que tanto o Inteli e o CREA possam exigir.


### Conclusão ### 

&emsp; A Matriz de Risco se mostrou uma ferramenta eficiente, uma vez que possibilitou o grupo mapear e colocar os principais riscos em pauta e, por conta disso, elaborar um plano de mitigação para evitar que o risco se concretize e/ou se torne mais problemático. 
 
## 4. Personas e Antipersonas

&emsp;Em continuação, personas são representações semi-fictícias de usuários ideais ou típicos, criadas a partir de dados reais e pesquisa qualitativa. Elas têm o objetivo de sintetizar comportamentos, necessidades, motivações e frustrações dos usuários-alvo para orientar decisões de design, produto e processos (Cooper, 1999; Nielsen Norman Group, 2020). Ao criar personas, é possível alinhar desenvolvimento e comunicação a partir de um foco claro no usuário.

&emsp;Antipersonas, por outro lado, representam perfis de usuários cujos comportamentos prejudicam, distorcem ou exploram o sistema. Diferem de “não-usuários” ou “usuários marginais”: as antipersonas estão ativamente inseridas no ecossistema, interagindo com o sistema e potencialmente degradando sua integridade, seja de forma intencional ou por incentivos mal desenhados.

&emsp;No contexto do nosso projeto com o CREA-SP, onde Anotações de Responsabilidade Técnica (ARTs) têm implicações técnicas, legais e de segurança pública, as antipersonas não devem ser vistas como caricaturas de “vilões”, mas sim como modelos operacionais de risco. Mapeá-las permite:
Orientar a curadoria e rotulagem de dados investigativos, definindo sinais comportamentais para identificar padrões suspeitos.

&emsp;Assim, o uso combinado de personas e antipersonas fortalece o projeto, pois oferece uma visão dual:
Personas mantêm o foco no atendimento adequado aos usuários legítimos, garantindo que as soluções sejam úteis, eficientes e alinhadas às necessidades reais. Enquanto, as antipersonas contribuem para o mapeamento de possíveis ataques a integridade da solução, seja esse ataque intencional ou não.

### 4.1 Personas

#### Persona 1 — Rogério Almeida

<div align="center">
<p>Imagem X: Persona 1 — Rogério Almeida</p>
<img src="https://res.cloudinary.com/djeve32p7/image/upload/v1755266627/Gemini_Generated_Image_2occj2occj2occj2_oqshsu.jpg">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

**Função:** Engenheiro Civil Autônomo — responsável por registrar e formalizar a ART de obras e serviços sob sua supervisão.  
**Idade:** 42 anos  
**Localização:** Campinas, SP  
**Perfil socioeconômico:** Classe média alta; 6–8 contratos ativos/mês  
**Formação:** Engenharia Civil (universidade pública estadual); cursos de atualização em gestão de obras e normas técnicas

#### Background
&emsp;Há quase 20 anos na construção civil, Rogério alterna projetos próprios e serviços para empresas de médio porte.  
&emsp;Criou um método de documentação com checklists e registro fotográfico para reduzir retrabalho.  
&emsp;É reconhecido por rigor técnico e por cumprir prazos.  
&emsp;Casado e pai de uma filha pequena, corre aos fins de semana e participa de encontros de engenharia em associações locais para manter networking e atualização de normas.  
&emsp;Já teve fiscalizações por divergências mínimas, o que reforçou sua busca por critérios claros e previsíveis.

#### Dores, Necessidades e Desejos
**Necessidades:**  
- Avaliação por critérios objetivos e consistentes.  
- Validar a ART antes do envio (sanity check guiado).  

**Desejos:**  
- Reputação sólida e confiança contínua dos clientes.  

**Dores:**  
- Risco de fiscalização desnecessária mesmo com documentação correta.  

#### Mapeamento por Etapa do Processo
| Etapa       | Ação de Rogério                                        | Campo/validação afetado |
|-------------|--------------------------------------------------------|-------------------------|
| **Cadastro** | Confere dados do contratante e do engenheiro; quer alerta precoce se houver inconsistência. | Campos de identificação (CREA, CPF/CNPJ) — validação imediata de inconsistências. |
| **Descrição** | Busca orientação para detalhamento mínimo.            | Campo “Descrição da obra” — aviso quando genérica; sugestão de tópicos obrigatórios. |
| **Valor** | Quer referência de faixa típica por tipo/porte de obra.   | Campo “Valor da obra” — comparação com faixa típica; justificativa se fora. |
| **Anexos** | Envia laudos e fotos exclusivos.                         | Checagem de ineditismo (hash) e indicação de anexos faltantes. |
| **Emissão** | Quer resumo final de riscos antes de confirmar.         | Painel de pendências e alertas. |

#### Critérios Numéricos para Revisão
- Descrição com termos genéricos detectados → alerta.  
- Valor fora da faixa típica da obra → solicitação de justificativa.  
- Anexos repetidos ou faltantes → bloqueio preventivo.  
- Checklist de pendências vazio antes da emissão → indicação de conformidade.

#### Sinais Explícitos
1. Descrições genéricas ou incompletas.  
2. Valor fora do intervalo de referência para o porte da obra.  
3. Reuso acidental de anexos.  
4. Falta de anexos essenciais (memorial, fotos-chave).  

#### Interesses e Hábitos
- Sistemas online de emissão.  
- Repositório digital por cliente/obra.  
- Planilhas de controle.  
- Uso diário, com picos no início e fim da semana.

#### Nível de Letramento Digital
&emsp;Alto — domina checklists digitais, integra documentos e interpreta mensagens de validação com facilidade.

#### Persona 2 — Patrícia Soares

<p align="center">

<div align="center">
<p>Imagem X: Persona 2 — Patrícia Soares</p>
<img src="https://res.cloudinary.com/djeve32p7/image/upload/v1755266627/Gemini_Generated_Image_8pswud8pswud8psw_anhzzw.jpg">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

**Função:** Fiscal de Obras do CREA-SP — realiza inspeções presenciais para verificar se a execução corresponde ao declarado na ART.  
**Idade:** 37 anos  
**Localização:** Sorocaba, SP  
**Perfil socioeconômico:** Classe média; salário fixo + adicionais por deslocamento  
**Formação:** Engenharia Civil (instituição privada); especialização em perícias técnicas

#### Background
&emsp;Com experiência prévia em construtoras, Patrícia conhece bem o custo do deslocamento improdutivo.  
&emsp;Coordena visitas considerando distância, janela de obra e prioridades.  
&emsp;É casada, pratica trilhas em grupo aos sábados e costuma revisar relatórios no domingo à tarde.  
&emsp;Seu objetivo diário é focar onde há maior probabilidade de inconformidade, equilibrando produtividade, cobertura territorial e qualidade da evidência coletada.

#### Dores, Necessidades e Desejos
**Necessidades:**  
- Lista priorizada de obras com maior risco.  
- Planejador de rota com agrupamento geográfico e janela de visita.  

**Desejos:**  
- Evidência rápida no app para confirmar/descartar suspeita in loco.  
- Indicadores claros de eficiência (irregularidades detectadas/visitas).  

**Dores:**  
- Deslocamento excessivo com baixa produtividade.  

#### Mapeamento por Etapa do Processo
| Etapa       | Ação de Patrícia                                        | Campo/validação afetado |
|-------------|---------------------------------------------------------|-------------------------|
| **Pré-campo** | Consulta ranking de risco + mapa; define rota do dia.  | Lista priorizada — filtro por município/risco. |
| **Execução** | Checa pontos críticos listados na ART.                  | Obra detalhada — motivos do risco destacados. |
| **Pós-visita** | Registra evidências e resultado da visita.             | Formulário com checklist e upload de evidência. |

#### Critérios Numéricos para Revisão
- Obras com score de risco acima do percentil 80 → prioridade máxima.  
- Agrupamento de 5 ou mais obras próximas → rota otimizada.  
- Mais de 3 inconsistências detectadas em uma única visita → auditoria detalhada.  

#### Sinais Explícitos
1. Valor declarado fora do padrão da região.  
2. Descrição genérica ou vaga.  
3. Anexos de baixa qualidade ou repetidos.  
4. Distância elevada entre engenheiro e obra.  

#### Interesses e Hábitos
- App móvel de inspeção.  
- Mapas/rotas otimizadas.  
- Upload de mídia.  
- Uso diário, com sincronização ao final de cada visita.

#### Nível de Letramento Digital
&emsp;Alto — utiliza apps móveis, anexos georreferenciados e leitura de sinalizações com destreza.

### 4.2 Antipersonas

#### Antipersona 1 — Carla Menezes

<div align="center">
<p>Imagem X: Antipersona 1 — Carla Menezes</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1755264148/Imagem_do_WhatsApp_de_2025-08-14_%C3%A0_s_10.15.39_e892445f_d4pkgp.jpg">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

**Função:** Operadora de escritório técnico (“despachante de ARTs”)  
**Idade:** 39 anos  
**Localização:** Município de médio porte no interior de SP, atendendo cidades num raio de 200–300 km  
**Perfil socioeconômico:** Classe média; receita do escritório varia conforme a sazonalidade da construção  
**Formação:** Administração (privada, concluída) + curso técnico em edificações

#### Background
&emsp;Carla começou como assistente em construtora e percebeu que a principal dor de muitos clientes era lidar com burocracia técnica (ARTs, alvarás, certidões).  
&emsp;Abriu seu próprio escritório para “resolver papelada” de forma ágil, criando templates e processos semiautomatizados.  
&emsp;Possui acordos informais com engenheiros que assinam à distância mediante repasse de honorários, permitindo a emissão de grande volume de ARTs sem presença física.  
&emsp;Com o tempo, aprendeu a evitar sinais que atraem fiscalização:
- Usa descrições genéricas para diluir risco.
- Padroniza valores para evitar discrepâncias.
- Fragmenta submissões em diferentes horários/datas.
- Prefere municípios com histórico de menor fiscalização.

#### Dores, Necessidades e Desejos
**Necessidades:**
- Manter alto fluxo de ARTs/mês para viabilizar acordos com engenheiros parceiros.
- Reduzir atrito com fiscalização.
- Garantir previsibilidade de receita.

**Desejos:**
- Ser vista como “solução ágil” no mercado.
- Minimizar interferências externas no seu processo.

**Dores:**
- Fiscalizações que atrasam ou cancelam entregas.
- Perda de clientes devido a autuações.

#### Mapeamento por Etapa do Processo
| Etapa       | Ação de Carla                                        | Campo/validação afetado |
|-------------|------------------------------------------------------|-------------------------|
| **Cadastro** | Reutiliza dados de engenheiros e clientes já salvos. | CREA, CPF/CNPJ repetidos → alerta por uso em excesso. |
| **Descrição** | Generaliza escopo para encaixar em modelo “seguro”. | Campo “Descrição da obra” – similaridade > 90% entre ARTs → alerta. |
| **Valor** | Usa valores medianos para fugir de extremos.           | Campo “Valor da obra” – desvio < 5% de um padrão → suspeita de padronização artificial. |
| **Anexos** | Reaproveita plantas/memoriais de outras obras.         | Detecção de hash duplicado em arquivos → alerta. |
| **Emissão** | Programa rajadas de submissão em horários fora do expediente. | Registro de envios múltiplos > 5 em 10 minutos → alerta. |

#### Critérios Numéricos para Revisão
- Mais de 15 ARTs/mês com mesmo engenheiro → revisão obrigatória.
- Distância engenheiro–obra > 150 km → prioridade alta de fiscalização.
- Descrições com ≥ 90% de similaridade → análise manual.
- Reaproveitamento de anexos ≥ 3 vezes → alerta.
- IP/dispositivo igual em > 80% das submissões → sinal de centralização indevida.

#### Sinais Explícitos
1. IP ou dispositivo repetido em alto volume.  
2. Rajadas de envio (> 5 ARTs em 10 min).  
3. Reuso de anexos idênticos.  
4. ARTs duplicadas por endereço.  
5. Distância elevada engenheiro–obra.  
6. Descrições genéricas idênticas.

#### Interesses e Hábitos
- Planilhas automatizadas para controle.
- Ferramentas online para submissão rápida.
- Frequência: até 5 sessões de envio/dia.

#### Nível de Letramento Digital
Alto – domina automação básica e ferramentas de produtividade.

#### Antipersona 2 — Paulo Nogueira

<div align="center">
<p>Imagem X: Antipersona 2 — Paulo Nogueira</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1755264148/Imagem_do_WhatsApp_de_2025-08-14_%C3%A0_s_10.15.39_5b6fd5dd_veguwd.jpg">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

**Função:** Engenheiro Civil Autônomo – sinalizado por engano  
**Idade:** 45 anos  
**Localização:** Ribeirão Preto, SP  
**Perfil socioeconômico:** Classe média alta; carteira de clientes estável  
**Formação:** Engenharia Civil (pública) + especialização em gestão de obras

#### Background
&emsp;Paulo é um profissional ético, com 20 anos de experiência, que atua principalmente em obras de médio porte na região.  
&emsp;Foi sinalizado pelo sistema como suspeito devido a um falso positivo: uma combinação de fatores legítimos (ex.: trabalhar para uma construtora que executa várias obras semelhantes na mesma região) gerou um padrão que o modelo interpretou como risco.  
&emsp;Ele não é o público-alvo do sistema, que foi projetado para uso interno do CREA, mas, se fosse notificado, poderia sentir desgaste e perda de confiança no órgão.

#### Dores, Necessidades e Desejos
**Necessidades:**
- Ser avaliado com base em contexto real e não apenas padrão estatístico.
- Evitar notificações indevidas.

**Desejos:**
- Preservar reputação e evitar ruído com clientes.

**Dores:**
- Receber alerta indevido que afete imagem profissional.

#### Mapeamento por Etapa do Processo
| Etapa       | Evento que causou falso positivo                     | Campo/validação envolvido |
|-------------|-------------------------------------------------------|---------------------------|
| **Cadastro** | Mesmo CNPJ construtora repetido em várias ARTs legítimas. | CPF/CNPJ → similaridade empresarial alta. |
| **Descrição** | Obras com escopos semelhantes por padrão do cliente. | Campo “Descrição da obra” – similaridade > 85%. |
| **Valor** | Valores próximos por tabela da construtora.             | Campo “Valor da obra” – desvio < 10% entre obras. |
| **Anexos** | Plantas padrão fornecidas pelo cliente.                 | Hash de arquivo duplicado. |
| **Emissão** | Envio concentrado para atender cronograma.             | Mais de 8 ARTs em 1 dia. |

#### Critérios Numéricos para Revisão Interna
- Similaridade de descrição: ≥ 85% → apenas acionar alerta se diferentes construtoras não estiverem envolvidas.
- Reuso de anexos: permitido até 5 vezes se for padrão da construtora.
- Volume alto em um dia: considerar contexto de contrato.
- Distância engenheiro–obra > 100 km → só alertar se não for atuação em região habitual.

#### Sinais Explícitos (Falso Positivo)
1. Obras padronizadas do mesmo cliente.  
2. Valores tabelados.  
3. Anexos institucionais repetidos.  
4. Alta concentração de envios por obrigação contratual.  
5. Atuação regional legítima com distâncias repetidas.

#### Interesses e Hábitos
- Ferramentas de gestão de obra e emissão de ART.
- Frequência: 3–5 ARTs/semana.

#### Nível de Letramento Digital
Alto – domina tanto software de engenharia quanto sistemas do CREA.

### 4.3 Conclusão

&emsp;A utilização conjunta de personas e antipersonas amplia a maturidade analítica e estratégica do projeto, fazendo com que o projeto atenda tanto às necessidades legítimas dos profissionais como também antecipem e neutralizem comportamentos que possam comprometer a segurança, a qualidade técnica e a credibilidade institucional.

&emsp;No contexto do projeto, essa abordagem promove um equilíbrio entre experiência do usuário e proteção do sistema, garantindo que o modelo preditivo, as interfaces e os processos internos sejam desenhados para serem realmente efetivos. Assim, personas e antipersonas deixam de ser apenas ferramentas de design e passam a ser ativos estratégicos de governança, prevenção e eficiência operacional.

## 5. Análise e Preparação de Dados

###  Introdução
&emsp;A análise e preparação de dados é uma etapa crucial no processo de desenvolvimento de modelos de machine learning e deep learning. Nesta fase, os dados brutos são coletados, limpos e transformados (Processo conhecido por ETL) para garantir que estejam prontos para serem utilizados na construção do modelo. Isso inclui a remoção de inconsistências, o tratamento de valores ausentes e a normalização dos dados. No caso do projeto VIA, será necessário também a extração de dados não estruturados referentes à documentos em pdf sobre processos de anulação de ART's. Com isso, dados não estruturados e estruturados serão comparados e então análises poderão ser feitas.

### Extração de dados não estruturados

&emsp; Para extrair e interpretar os dados de processos de anulação de ART's foi necessário construir uma arquitetura e lógica que comportasse os mais de 300 processos, alguns com mais de 300 páginas. Com isso, o grupo utilizou de ferramentas disponíveis no [Google Cloud](https://console.cloud.google.com/), como Virtual Machines para pré e pós processamento dos documentos, Buckets para armazenar os dados, bancos de dados Big Query para armazenar dados já estruturados e então Notebooks Jupyter hospedados em Workbenchs da Vertex para realizar as análises necessária.

<div align="center">
<p>Imagem X: Arquitetura para extração e análise de dados estruturados e não estruturados</p>
<img src="../../assets/arquiteturaNestruturado.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

&emsp; Com a arquitetura acima, foi possível extrair os dados não estruturados dos documentos e então compará-los com os dados estruturados, permitindo uma análise mais abrangente e insights mais profundos sobre os processos de anulação de ART's. Para isso, primeiramente foram armazenados todos os processos em um bucket do Google Cloud Storage, assim permitindo utilizar uma Virtual Machine com CPU mais potente mas com menos armazenamento, assim garantindo um processamento mais eficiente e com um grande gerenciamento de recursos, considerando que máquinas virtuais com alto armazenamento e processamento poderiam encarecero a extração, indo de 1 real por dia, para até 300 dólares por mês.

&emsp; Já na virtual machine, um script para filtrar páginas relevantes foi utilizado. Esse realizava o OCR, utilizando a biblioteca tesseract, da página, encontrava palavras específicas em cada página(a partir de regex) e então se essa tivesse algumas dessas, a página era salva como um txt para uma análise futura. O arquivo utilizado pode ser encontrado em: [Extração de páginas](../../src/Extracao/extract_pdfs.py). Mesmo sendo executado em um Virtual Machine com 8 núcleos, o processo foi otimizado para garantir eficiência e rapidez na extração dos dados, mas ainda assim era um processo demorado, isso pois para iterar sobre os 341 documentos, foram necessárias aproximadamente 23 horas de execução.

&emsp; Após a filtragem de páginas relevantes, outro script foi utilizado para realizar a leitura desses documentos a fim de encontrar as ART's que tiveram sua nulidade decretada. Para isso, iteramos sob todos os documentos(já filtrados) e enviamos para uma IA local(assim seguindo o acordo de não utilizar modelos online) para que as páginas fossem interpretadas. A cada documento era retornado um json com as seguintes informações:
```json
[
    {
        art: 00000000,
        resultado: "nulidade"/"continuidade"/"indefinido",
        pagina: 0
    },
]
```

&emsp; Com isso, os dados não extruturados se tornaram extruturados e então puderam ser utilzados para análises mais profundas juntamente aos dados estruturados. Essa análise será apresentada na seção seguinte e combinará análise de dados históricos e também de algumas hipóteses sobre os processos de anulação de ART's e possíveis características de processos que levaram à sua nulidade, ou seja, que continham alguma fraude.

### Análise dos dados

#### Introdução

&emsp;Esse tópico apresenta uma análise exploratória detalhada do banco de dados de ARTs (Anotações de Responsabilidade Técnica) do CREA-SP, demonstrando como transformamos dados brutos em informações valiosas através de técnicas modernas de análise de dados. Durante este trabalho, utilizamos o Google BigQuery como plataforma principal para processamento e o Python com suas bibliotecas especializadas para análises complementares.

&emsp;A **Análise Exploratória de Dados (EDA)**, como explica a Data Science Academy, é o processo inicial que permite ao analista entender a estrutura, padrões e principais características dos dados antes de qualquer análise complexa. É como examinar um quebra-cabeças antes de começar a montá-lo - você precisa entender as peças (dados) que tem disponível.

#### Metodologia e Ferramentas Utilizadas

**Google BigQuery:**

&emsp;Para este projeto, foi escolhido o Google BigQuery como plataforma principal de análise pelos seguintes motivos técnicos:

**Capacidade de Processamento**: O BigQuery utiliza uma arquitetura distribuída que permite consultar terabytes de dados em segundos. No nosso caso, isso foi fundamental pois trabalhamos com um volume considerável de registros de ARTs.

**SQL Otimizado**: Foi utilizado o GoogleSQL, dialeto específico do BigQuery, que oferece funções avançadas como `SAFE_CAST` para conversão segura de tipos e `APPROX_QUANTILES` para cálculos estatísticos eficientes.

**Integração com Python**: Através da biblioteca `google-cloud-bigquery`, conseguimos executar consultas diretamente do notebook Jupyter e converter os resultados em DataFrames do pandas para análises complementares.

#### Configuração do Ambiente

```python
# Configuração inicial do projeto
PROJECT = "concise-rampart-468312-k7"
DATASET = "arts_data"
TABLE = "ARTS"

# Cliente BigQuery com detecção automática de localização
bq = bigquery.Client(project=PROJECT)
SRC_LOCATION = bq.get_dataset(f"{PROJECT}.{DATASET}").location
```

&emsp;Esta configuração garantiu que todas as consultas fossem executadas na mesma região do dataset, otimizando performance e reduzindo custos.

#### Análise Exploratória (EDA)

&emsp;A Análise Exploratória (EDA) teve como objetivo entender distribuição, qualidade e relações entre variáveis antes de qualquer modelagem. As etapas e achados principais foram:

- Amostra e cobertura
  - Cobertura temporal: 2015–2025.
  - Colunas principais: 34 (profissional, obra, ART, datas, valores, status, anexos).
  - Volume analisado: base completa carregada do BigQuery + amostras locais para validações.

- Estatísticas descritivas (numéricas)
  - Para VL_PAGO calculamos: count, min, p25, mediana (p50), p75, max, mean e std.
  - Skew e curtose foram avaliados; aplicamos log1p para visualizações quando a distribuição era pesada à direita.
  - Detecção de outliers por IQR (Q1 - 1.5*IQR / Q3 + 1.5*IQR) e z-score (>3) para comparação.

- Estatísticas descritivas (categóricas)
  - Frequências e Pareto para TIPO_ART e CIDADE_PROF.
  - Cálculo de PCT_ACUM para identificar categorias que cobrem >80% do volume.

- Datas e séries temporais
  - Conversão segura de datas (SAFE.PARSE_DATE / pd.to_datetime) e análise de completude por ano/mês/dia.
  - Séries por ano e por mês para detectar sazonalidade e picos; análise de rajadas (ex.: >5 ARTs em 10 minutos).

- Qualidade e missingness
  - Mapa de missingness por coluna (proporção de nulos) e inspeção de padrões (missing completely at random vs padrões estruturais).
  - Colunas de empresa apresentaram alta proporção de nulos (muitos autônomos).

- Correlações e associações
  - Matriz de correlação (numéricas) para identificar fortes associações.
  - Cross-tabs entre tipo de ART, cidade e faixas de valor para entender variação por categoria.

##### Análise de Qualidade dos Dados

&emsp;Um dos primeiros passos em qualquer EDA é entender a qualidade dos dados. Como ressalta a Hashtag Treinamentos, a verificação de qualidade dos dados ajuda a identificar problemas como valores ausentes ou inconsistências que precisam ser resolvidos.

&emsp;Uma consulta SQL complexa foi desenvolvida para calcular a proporção de valores nulos em cada coluna:

```sql
WITH base AS (
  SELECT
    COUNT(1) AS total,
    SUM(IF(`ENDERECO_EMP` IS NULL, 1, 0)) AS ENDERECO_EMP,
    SUM(IF(`BAIRRO_EMP` IS NULL, 1, 0)) AS BAIRRO_EMP,
    -- ... para todas as colunas
  FROM `concise-rampart-468312-k7.arts_data.ARTS`
)
SELECT col, null_cnt / total AS null_ratio
FROM base
UNPIVOT(null_cnt FOR col IN (ENDERECO_EMP, BAIRRO_EMP, ...))
ORDER BY null_ratio DESC
```

**Principais Descobertas sobre Qualidade dos Dados:**

1. **Dados da Empresa**: As colunas relacionadas à empresa (`NR_EMP`, `ENDERECO_EMP`, etc.) apresentaram alta taxa de nulidade, indicando que muitos profissionais trabalham como autônomos ou pessoas físicas.

2. **Datas de Baixa**: Muitas ARTs não possuem data de baixa, sugerindo que ainda estão ativas ou foram baixadas recentemente.

3. **Observações**: Campo `OBSERVACAO_ART` com muitos valores ausentes, indicando que nem todas as ARTs necessitam de observações específicas.

#### Análises Estatísticas

##### Análise da Variável Financeira (VL_PAGO)

&emsp;Para entender o comportamento financeiro das ARTs, técnicas estatísticas robustas foram aplicadas usando funções específicas do BigQuery:

```sql
SELECT
  COUNT(`VL_PAGO`) AS qtd_valores,
  MIN(SAFE_CAST(`VL_PAGO` AS FLOAT64)) AS min_val,
  APPROX_QUANTILES(SAFE_CAST(`VL_PAGO` AS FLOAT64), 4)[OFFSET(1)] AS p25,
  APPROX_QUANTILES(SAFE_CAST(`VL_PAGO` AS FLOAT64), 4)[OFFSET(2)] AS p50,
  APPROX_QUANTILES(SAFE_CAST(`VL_PAGO` AS FLOAT64), 4)[OFFSET(3)] AS p75,
  MAX(SAFE_CAST(`VL_PAGO` AS FLOAT64)) AS max_val,
  AVG(SAFE_CAST(`VL_PAGO` AS FLOAT64)) AS media
FROM `concise-rampart-468312-k7.arts_data.ARTS`
WHERE `VL_PAGO` IS NOT NULL
```

**O que essa análise revela:**
- **Quartis**: Permitiram identificar que 25% das ARTs têm valores abaixo de um determinado patamar, 50% abaixo da mediana, etc.
- **Outliers**: Valores extremamente altos ou baixos que podem indicar erros de digitação ou casos especiais
- **Distribuição**: Se os valores seguem uma distribuição normal ou apresentam assimetria

##### Análise Temporal dos Dados

&emsp;Uma das análises mais interessantes foi o comportamento temporal das ARTs. Criamos uma consulta para extrair padrões mensais e anuais:

```sql
SELECT 
  CREASP,
  COUNT(*) as total,
  EXTRACT(MONTH FROM SAFE.PARSE_DATE('%d/%m/%Y', DT_PGTO)) as month,
  EXTRACT(YEAR FROM SAFE.PARSE_DATE('%d/%m/%Y', DT_PGTO)) as year
FROM `concise-rampart-468312-k7.arts_data.ARTS`
WHERE DT_PGTO IS NOT NULL
GROUP BY CREASP, month, year
ORDER BY total DESC
```

**Insights Temporais Descobertos:**
1. **Sazonalidade**: Identificação de picos de atividade em determinados meses
2. **Tendências Anuais**: Crescimento ou decréscimo no número de ARTs ao longo dos anos
3. **Padrões de Profissionais**: Alguns profissionais apresentam concentração de atividades em períodos específicos

#### Análise Categórica e Distribuições

##### Distribuição por Tipo de ART

&emsp;Analisamos os diferentes tipos de ART para entender o perfil das atividades:

```sql
SELECT DISTINCT TIPO_ART, COUNT(*) as QTD 
FROM `concise-rampart-468312-k7.arts_data.ARTS` 
GROUP BY TIPO_ART 
ORDER BY QTD DESC
```

&emsp;Esta análise revelou que tipo de trabalho é mais comum entre os profissionais registrados.

<div align="center">
<p>Imagem X: Quantidade de Profissionais por Título</p>
<img src="../../assets/quantidadetitulo.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

&emsp;O gráfico acima mostra a que grande parte das arts registradas são de engenheiros civís, representando 43% da base total. O que pode ser relacionado com o tipo de ART. Com isso, analisamos também os tipos de ARTs.

<div align="center">
<p>Imagem X: Gráfico de Pareto - Tipo de ART</p>
<img src="../../assets/paretotipo.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

O que o gráfico acima mostra:

Valores principais (leituras do gráfico):

- "Obra/Serviço": 12.897.355 ARTs — responde por ~79,9% do total.
- "Múltipla Receituário Agronômico": 2.485.456 ARTs — ao somar com a primeira chega a ~95,3% acumulado.
- "Múltipla Obra/Serviço": 448.832 ARTs — acumulado ~98,1%.
- "Cargo/Função": 308.931 ARTs — acumulado 100%.
Interpretação prática:

&emsp;Com isso faz sentido que engenharia civil seja representado pelo curso das pessoas que emitem a maior parte das ARTs, pois quase 80% delas são de OBRA/SERVIÇO.

### Distribuição Geográfica

&emsp;Para entender a distribuição geográfica dos profissionais:

```sql
SELECT DISTINCT CIDADE_PROF, COUNT(*) AS QTD 
FROM `concise-rampart-468312-k7.arts_data.ARTS` 
GROUP BY CIDADE_PROF 
ORDER BY QTD DESC
```

<div align="center">
<p>Imagem X: Distribuição Geográfica</p>
<img src="../../assets/geografica.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

**Descobertas Geográficas:**
- Concentração de profissionais em grandes centros urbanos
- Identificação de regiões com menor atividade técnica
- Possível correlação entre desenvolvimento econômico regional e atividade profissional

#### Análise de Integridade e Consistência dos Dados

##### Detecção de Inconsistências Temporais

&emsp;Uma análise crítica foi verificar a consistência lógica entre datas. Desenvolvemos uma consulta para identificar casos onde a data de pagamento é posterior à data de baixa:

```sql
SELECT COUNT(*) 
FROM `concise-rampart-468312-k7.arts_data.ARTS` 
WHERE SAFE.PARSE_DATE('%d/%m/%Y', CAST(DT_PGTO AS STRING)) > 
      SAFE.PARSE_DATE('%d/%m/%Y', CAST(DT_BAIXA AS STRING))
```

&emsp;Essa análise é fundamental pois uma ART não deveria ter pagamento após sua baixa - isso indicaria problemas no sistema ou nos dados.

##### Análise de Duplicatas

&emsp;Implementamos verificações para identificar possíveis duplicatas baseadas em critérios específicos:

```sql
SELECT NR_ART, COUNT(*) as ocorrencias
FROM `concise-rampart-468312-k7.arts_data.ARTS`
GROUP BY NR_ART
HAVING COUNT(*) > 1
```

#### Hipóteses Investigadas

##### Hipótese 1: ARTs Emitidas Distante do Endereço do Profissional

&emsp;ARTs emitidas em locais muito distantes do endereço cadastrado do profissional podem indicar irregularidades ou uso inadequado do registro profissional?

**Distribuição geográfica das ARTs:** mesma cidade vs. cidade diferente

<div align="center">
<p>Imagem X: Proporção de ARTs por cidade</p>
<img src="../../assets/hipotese1.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzidos pelos autores, 2025</sub>
</div>
<br>

- O que fizemos: comparamos o município declarado do profissional (CIDADE_PROF) com o município onde a obra foi registrada (CIDADE_OBRA). Contamos quantas ARTs caem em "mesma cidade" e em "cidade diferente" para ter uma visão direta da mobilidade registrada.
- Resultado chave: 62,6% das ARTs estavam registradas em cidades diferentes da cidade declarada do profissional — isto é, a maior parte das ARTs não ocorre na mesma cidade em que o profissional se declarou.
- O que isso significa: por si só, distância não é prova de irregularidade. Muitos profissionais trabalham regionalmente — imagine um eletricista especializado que é chamado para obras em várias cidades. A diferença média de valores entre ARTs locais e à distância foi desprezível, o que sugere que os valores não variam por distância.
- Conclusão sobre a hipótese: Não confirmada isoladamente.
- Como aplicamos isso no projeto: distância vira um sinal auxiliar de risco (input para score), não um gatilho único. Ou seja, iremos combinar "mobilidade" com outros sinais (reuso de anexos, rajadas de submissão, outliers de valor) para priorizar investigações.
- Próximos passos: investigar profissionais com >90% de ARTs em outras cidades e cruzar com especialidade e padrão de anexos.

##### Hipótese 2: Concentração Temporal Anômala

&emsp;Picos concentrados de atividade em períodos específicos podem indicar práticas irregulares ou manipulação do sistema?

<div align="center">
<p>Imagem X: Evolução temporal das ARTs no CREA-SP (2015-2024)</p>
<img src="../../assets/hipotese2.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

- O que fizemos: agregamos ARTs por ano e plotamos a série temporal; analisamos variações interanuais e procuramos por picos atípicos.
- Resultado chave: há uma tendência de crescimento até 2024, mas a série mostra variação ano a ano — alguns anos sobem mais, outros caem. O aparente colapso em 2025 reflete provavelmente dados incompletos (a extração foi parcial), não uma queda real.
- O que isso significa: existe variação legítima entre anos (fatores de mercado, políticas, economia), não um padrão claro de manipulação massiva.
- Conclusão sobre a hipótese: Parcial — não encontramos evidência de manipulação temporal massiva nos agregados anuais, mas há variação interanual significativa que merece investigação mais detalhada.
- Como aplicamos isso no projeto: implementar análise em nível mensal e por profissional para detectar rajadas (por exemplo, >5 ARTs em 10 minutos) e adicionar alertas em janelas curtas. Antes de interpretar quedas/altas, verificar completude dos dados (especialmente anos recentes).
- Próximos passos: refinar a análise temporal (mensal/dia/hora), checar lacunas na base (exportação/ingestão) e correlacionar picos com outros sinais.

### Hipótese 3: Inconsistências Temporais Críticas

&emsp;ART's com alta diferença entre a data de pagamento e data de baixa, podem apresentar algum padrão de fraude?

<div align="center">
<p>Imagem X: Distribuição do tempo entre pagamento e baixa das ARTs </p>
<img src="../../assets/hipotese3.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

- O que fizemos: para cada ART com ambas as datas, calculamos a diferença em dias entre a data de baixa e a data de pagamento e agrupamos em faixas de prazo para entender o comportamento predominante.
- Resultado chave: a distribuição observada mostra a maioria das baixas com demora superior a 180 dias.
- Estatísticas extraídas da visualização:
  - Rápidas (≤30 dias): 681.22k registros — 15,9%
  - Normais (31–180 dias): 1.048,24k registros — 24,5%
  - Demoradas (>180 dias): 2.552,46k registros — 59,6%
  - Total (aproximado pela soma das faixas): 4.281,92k registros
- O que isso significa: mais da metade das ARTs leva mais de 180 dias entre pagamento e baixa — isso pode refletir atrasos administrativos, processos retroativos ou problemas na entrada/validação das datas; nem todo caso é fraude, mas a quantidade é relevante.
- Conclusão sobre a hipótese: Parcialmente confirmada — existe uma parcela significativa de registros com comportamento temporal atípico que justifica uso como sinal de auditoria, embora muitas ocorrências possam ter explicações administrativas válidas.
- Como aplicamos isso no projeto: tratar "delta entre pagamento e baixa" como métrica de triagem — ARTs nas faixas mais longas entram em fila prioritária para revisão manual; combinar esse sinal com outros (mobilidade, outliers de valor, reuso de anexos) para reduzir falsos positivos.
- Próximos passos: automatizar o cálculo do delta, definir faixas de severidade, integrar ao painel de priorização e investigar causas administrativas (processos retroativos, validação) antes de rotular como suspeita.

##### Hipótese 4: Valores Financeiros Suspeitos

&emsp;Valores extremamente baixos ou altos podem indicar erros de digitação, fraudes ou situações especiais não documentadas?

<div align="center">
<p>Imagem X: Indicadores de Qualidade dos dados</p>
<img src="../../assets/hipotese4.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

- O que fizemos: convertemos o campo de valor para numérico, calculamos quartis e IQR para identificar outliers e medimos indicadores de qualidade (valor zero, outliers, inconsistências temporais, mobilidade geográfica).
- Resultado chave: uma parcela relevante dos registros apresenta valores atípicos ou zero, o que exige atenção para qualidade e risco.

Estatísticas extraídas da visualização:

- ARTs em cidade diferente: 78,10%  
- Valores classificados como outlier (IQR): 36,94%  
- ARTs com valor zero: 13,93%  
- Inconsistências temporais (delta pagamento/baixa): 3,08%

- O que isso significa: mais de um terço dos registros têm valores fora do intervalo esperado segundo IQR — isso pode ser por obras muito pequenas/grandes, erros de digitação ou manipulação deliberada. A presença significativa de valores zero (≈13,9%) também é um sinal de qualidade de dados que precisa justificativa antes da emissão. A taxa de inconsistências temporais é menor, mas combinada com outliers e mobilidade pode apontar casos suspeitos.

- Conclusão sobre a hipótese: Confirmada — valores financeiros atípicos e valores zero são sinais relevantes de risco e de baixa qualidade de dados.

- Como aplicamos isso no projeto:
  - Implementar validação de faixa por tipo/porte de ART no formulário (alerta e obrigatoriedade de justificativa para valores 0 ou fora do intervalo esperado).
  - Priorizar em auditoria ARTs nos quartis extremos e especialmente aqueles com valor zero.
  - Correlacionar outliers com outros sinais (mobilidade, reuso de anexos, rajadas de emissão, inconsistências temporais) para reduzir falsos positivos e priorizar investigações humanas.

- Próximos passos:
  - Definir limites por tipo de ART (faixas esperadas) usando percentis por categoria.
  - Exigir justificativa/arquivo comprobatório para valor zero antes da emissão.
  - Integrar estes indicadores ao score de risco e ao painel de priorização de fiscalizações.

#### Técnicas de Limpeza e Tratamento de Dados

##### Tratamento de Datas

&emsp;Um desafio significativo foi o tratamento das datas, que estavam em formato brasileiro (DD/MM/YYYY). Utilizamos a função `SAFE.PARSE_DATE` do BigQuery:

```sql
SAFE.PARSE_DATE('%d/%m/%Y', DT_PGTO) as data_pagamento_formatada
```

&emsp;A função `SAFE` garante que erros de conversão não interrompam a consulta, retornando NULL para datas inválidas.

##### Tratamento de Valores Numéricos

&emsp;Para a análise financeira, foi necessário converter strings em números usando `SAFE_CAST`:

```sql
SAFE_CAST(`VL_PAGO` AS FLOAT64)
```

##### Padronização de Texto

&emsp;Implementamos padronização para campos categóricos usando funções SQL:

```sql
UPPER(TRIM(CIDADE_PROF)) as cidade_padronizada
```

#### Limitações e Desafios Encontrados

##### Desafios Técnicos

1. **Volume de Dados**: O processamento de grandes volumes exigiu otimização constante das consultas
2. **Consistência de Tipos**: Muitos campos numéricos estavam armazenados como strings
3. **Encoding**: Alguns caracteres especiais necessitaram tratamento específico

##### Limitações dos Dados

1. **Dados Faltantes**: Alta proporção de nulos em alguns campos críticos
2. **Padronização**: Falta de padronização em campos de texto livre
3. **Dados Históricos**: Possíveis mudanças nos padrões de coleta ao longo do tempo

##### Estratégias de Mitigação

&emsp;Para cada limitação identificada, foram desenvolvidas estratégias específicas:

**Para Dados Faltantes**: Análise do padrão de ausência para determinar se são estruturais (como empresas para autônomos) ou problemáticos

**Para Inconsistências**: Implementação de validações cruzadas entre campos relacionados

**Para Performance**: Uso de técnicas como `APPROX_QUANTILES` em vez de cálculos exatos quando apropriado

#### Insights e Descobertas Principais

##### Padrões Identificados

1. **Concentração Profissional**: Identificação de profissionais com alta atividade em períodos específicos
2. **Distribuição Geográfica**: Clara concentração de atividades em regiões metropolitanas
3. **Sazonalidade**: Padrões mensais consistentes na emissão de ARTs

##### Indicadores de Qualidade

1. **Taxa de Completude**: Variação significativa entre diferentes campos
2. **Consistência Temporal**: Maioria dos dados apresenta consistência lógica
3. **Padrões Suspeitos**: Identificação de casos que merecem investigação adicional

##### Oportunidades de Melhoria

1. **Validação de Entrada**: Implementação de validações mais rigorosas no sistema
2. **Padronização**: Necessidade de padronizar campos de texto livre
3. **Auditoria Automática**: Possibilidade de implementar verificações automáticas de consistência

#### Conclusões

##### Sobre a Metodologia Aplicada

&emsp;A combinação de BigQuery com Python mostrou-se extremamente eficaz para este tipo de análise. O BigQuery permitiu o processamento rápido de grandes volumes de dados, enquanto o Python ofereceu flexibilidade para análises específicas e visualizações complementares.

**Aprendizados Técnicos Principais:**

1. **SQL Avançado**: A utilização de funções como `SAFE_CAST`, `APPROX_QUANTILES` e `UNPIVOT` mostrou-se fundamental para análises robustas
2. **Otimização de Consultas**: A importância de estruturar consultas pensando em performance
3. **Validação de Dados**: A necessidade de implementar múltiplas camadas de validação

##### Sobre os Dados Analisados

&emsp;O dataset de ARTs do CREA-SP demonstrou ser uma fonte rica de informações sobre a atividade profissional na engenharia. Apesar das limitações identificadas, a estrutura dos dados permite análises valiosas tanto para fins regulatórios quanto para estudos de mercado.
##### Contribuição para a Área

&emsp;Este trabalho demonstra como técnicas modernas de análise de dados podem ser aplicadas a sistemas regulatórios, contribuindo para:

- **Transparência**: Melhor compreensão dos dados públicos
- **Eficiência**: Identificação automática de padrões e inconsistências  
- **Qualidade**: Melhoria contínua dos sistemas de informação

&emsp;A análise exploratória realizada estabelece uma base sólida para análises mais avançadas e serve como modelo para aplicação em outros conjuntos de dados similares.

&emsp;Este projeto exemplifica a importância da EDA no ciclo de vida da ciência de dados, demonstrando como um entendimento profundo dos dados é fundamental para qualquer análise subsequente. Como destaca a IBM, o principal propósito da EDA é ajudar a olhar para os dados antes de fazer quaisquer suposições, identificando erros óbvios e compreendendo melhor os padrões existentes.

## 6. Referências

- Cooper, A. (1999). *The Inmates Are Running the Asylum: Why High-Tech Products Drive Us Crazy and How to Restore the Sanity*. Sams Publishing.

- Nielsen Norman Group (2020). *Personas*. Disponível em: [https://www.nngroup.com/articles/persona/](https://www.nngroup.com/articles/persona/)

- Mulder, S., & Yaar, Z. (2006). *The User is Always Right: A Practical Guide to Creating and Using Personas for the Web*. New Riders.

- Adlin, T., & Pruitt, J. (2010). *The Essential Persona Lifecycle: Your Guide to Building and Using Personas*. Morgan Kaufmann.

- Beyer, H., & Holtzblatt, K. (1997). *Contextual Design: Defining Customer-Centered Systems*. Morgan Kaufmann.

- Data Science Academy. "A Importância da Análise Exploratória de Dados (EDA) no Sucesso de Projetos de Data Science". Setembro 2024. Disponível em: https://blog.dsacademy.com.br/a-importancia-da-analise-exploratoria-de-dados-eda-no-sucesso-de-projetos-de-data-science/

- Google Cloud. "Visão geral da análise do BigQuery". Agosto 2024. Disponível em: https://cloud.google.com/bigquery/docs/query-overview?hl=pt-br

- Hashtag Treinamentos. "Análise Exploratória de Dados: guia completo para iniciantes". Outubro 2024. Disponível em: https://www.hashtagtreinamentos.com/analise-exploratoria-de-dados

- IBM. "O que é análise exploratória de dados?". Outubro 2021. Disponível em: https://www.ibm.com/br-pt/think/topics/exploratory-data-analysis

- NAPOLEÃO, Bianca Minetto. Matriz de Riscos (Matriz de Probabilidade e Impacto). Ferramentas da Qualidade, 26 jun. 2019. Disponível em: https://ferramentasdaqualidade.org/matriz-de-riscos-matriz-de-probabilidade-e-impacto/.