# Sprint 2

**Sumário**
- [Sprint 2](#sprint-2)
  - [1. User Stories (Privacy by design)](#1-user-stories-privacy-by-design)
    - [1.1 Mapeamento das User Stories](#11-mapeamento-das-user-stories)
    - [1.2 Justificativa das Estimativas de Esforço](#12-justificativa-das-estimativas-de-esforço)
    - [1.4 Conclusão](#14-conclusão)
  - [2. Wireframes](#2-wireframes)
    - [2.1 Wireframes Desenvolvidos](#21-wireframes-desenvolvidos)
      - [Tela de Login](#tela-de-login)
      - [Decisões de Design:](#decisões-de-design)
      - [Privacy by Design:](#privacy-by-design)
      - [Tela de Criar Conta](#tela-de-criar-conta)
      - [Decisões de Design:](#decisões-de-design-1)
      - [Privacy by Design:](#privacy-by-design-1)
      - [Tela de Consulta de ART](#tela-de-consulta-de-art)
      - [Decisões de Design:](#decisões-de-design-2)
      - [Privacy by Design:](#privacy-by-design-2)
    - [2.2 Conclusão](#22-conclusão)
    - 
  - [3. Modelo de Rede Neural (V1)](#3-modelo-de-rede-neural-v1)
    - [3.1 Relatório Modelo classificação de título principal](#31-relatório-modelo-classificação-de-título-principal)
      - [Passo à passo](#passo-à-passo)
        - [Preparação dos dados](#preparação-dos-dados)
        - [Treinamento do modelo](#treinamento-do-modelo)
          - [Etapa 1: Treinamento do modelo base](#etapa-1-treinamento-do-modelo-base)
        - [Etapa 2: Aprimoramento Inicial](#etapa-2-aprimoramento-inicial)
        - [Etapa 3: Regularizações](#etapa-3-regularizações)
        - [Etapa 4: Avaliação Final](#etapa-4-avaliação-final)
      - [Próximos passos](#próximos-passos)
    - [3.2. Modelo por Distância](#32-modelo-por-distância)
      - [3.2.1. Carregamento da base](#321-carregamento-da-base)
      - [3.2.2. Tratamento da Base](#322-tratamento-da-base)
      - [3.2.3. Cálculo da distância](#323-cálculo-da-distância)
      - [3.2.4. Aplicação do Modelo](#324-aplicação-do-modelo)
      - [3.2.5. Ajustes dos hiperparâmetros](#325-ajustes-dos-hiperparâmetros)
      - [3.2.6. Resultados obtidos](#326-resultados-obtidos)
      - [3.2.7. Futuras melhorias](#327-futuras-melhorias)

## 1. User Stories (Privacy by Design)

&emsp;As *user stories* traduzem as necessidades reais das personas em funcionalidades verificáveis. Cada história segue o princípio **INVEST** (Independentes, Negociáveis, Valiosas, Estimáveis, Small e Testáveis) e adota o formato **“Como um [tipo de usuário], quero [ação] para que [benefício esperado]”**, com critérios e testes de aceitação no padrão **Dado / Quando / Então**.  

&emsp;O enfoque de **privacidade desde a concepção (Privacy by Design)** está presente em todas as histórias, seguindo princípios como: minimização de dados, consentimento contextual, transparência (“Como calculamos”, KPIs), segurança por padrão, retenção limitada e justiça (amostragem de controle para mitigar viés).

### 1.1 Mapeamento das User Stories

- **US-1** fornece a base de segurança e auditoria (autenticação, perfis e logs), essencial para as demais.  
- **US-2** aprimora a qualidade dos dados enviados, evitando retrabalho.  
- **US-3** foca na transparência e explicabilidade dos resultados.  
- **US-4** otimiza o trabalho de campo, priorizando casos e rotas de forma justa.  
- **US-5** garante coleta segura de evidências, preservando privacidade e validade jurídica.

| ID | Persona | Descrição concisa | Critérios de aceitação (testáveis) | Testes de aceitação (Dado/Quando/Então) | Notas (PbD) | Prioridade | Esforço |
|----|----------|------------------|------------------------------------|-----------------------------------------|--------------|-------------|----------|
| **US-1** | Patrícia (Fiscal) | Como fiscal, quero fazer login com autenticação multifator e acesso conforme perfil para proteger dados sensíveis e garantir rastreabilidade das ações. | MFA obrigatório; bloqueio após 5 tentativas; perfis Fiscal, Analista e Admin; logs imutáveis (WORM) com usuário, ação, hora, IP e entidade; minimização de PII; alertas automáticos de falhas e acessos fora do horário. | T1: Usuário erra senha 5x → conta bloqueada e log gerado; T2: Fiscal tenta acessar área de Admin → acesso negado e log registrado; T3: Admin filtra logs por usuário → resultados corretos; T4: Dado sensível exibido a perfil comum → valor mascarado; T5: 3 falhas em 10min → alerta no dashboard; T6 (exceção): queda de conexão no MFA → token expira e login reinicia. | Privacidade por padrão; minimização; segurança ponta a ponta. | P0 (bloqueadora) | **5 pts (Médio)** |
| **US-2** | Rogério (Engenheiro) | Como engenheiro, quero validar minha ART em ambiente seguro (sandbox) antes da emissão para evitar erros e retrabalho. | Bloqueio se faltar memorial ou fotos obrigatórias; texto ≥ 200 caracteres e sem termos proibidos; anexos duplicados ou baixa resolução geram alerta; checklist completo para liberar simulação; validação ≤ 3s (p95). | T1: Falta memorial → bloqueia e exibe mensagem; T2: Texto com termos proibidos → exige correção; T3: Anexo duplicado → envio bloqueado; T4: Checklist incompleto → sistema indica pendências; T5: 95% das 100 ARTs validam ≤ 3s; T6 (exceção): erro de upload → informa falha e permite reenviar. | Minimização de dados; transparência no feedback; prevenção de uso indevido. | P1 | **5 pts (Médio)** |
| **US-3** | Rogério & Patrícia | Como usuário, quero entender a pontuação de risco e os fatores que a influenciam para poder confiar e justificar decisões de forma transparente. | Probabilidade (%) com rótulos (Baixo/Médio/Alto); Top-3 a Top-5 fatores com peso e direção (↑/↓); página “Como calculamos” explicando método e limitações; dados minimizados; exportação PDF/CSV; renderização ≤ 1s (p95). | T1: Score 0,84 → exibe “84% — Alto”; T2: Painel de fatores → mostra 3–5 com direção e peso; T3: Link “Como calculamos” → mostra método claro; T4: PII ocultada na exibição; T5: Exportação gera arquivo com dados e fatores; T6 (exceção): falha de renderização → mensagem de indisponibilidade. | Transparência; explicabilidade; justiça no uso de IA. | P1 | **8 pts (Alto)** |
| **US-4** | Patrícia (Fiscal) | Como fiscal, quero uma fila priorizada e uma rota sugerida com base em risco e proximidade, para otimizar o trabalho sem comprometer a imparcialidade. | Exibe apenas ARTs com risco ≥ P80; filtros por município, tipo e janela; roteirização automática para ≥5 obras próximas; atualização ≤ 60s; amostragem aleatória 5–10% (anti-viés). | T1: Fila mostra apenas ≥ P80; T2: Obras próximas → rota com sequência e distância; T3: Novas ARTs → fila atualiza ≤60s; T4: Plano semanal → 5–10% como amostra de controle; T5 (exceção): falha no GPS → usa último ponto válido e alerta usuário. | Minimização (uso de localização só para rota); justiça (amostragem); transparência nos critérios. | P1 | **5 pts (Médio)** |
| **US-5** | Patrícia (Fiscal) | Como fiscal, quero capturar fotos e notas vinculadas à ART, mesmo offline, com criptografia e geolocalização opcional, para garantir evidências seguras e privacidade. | Captura offline com sincronização posterior; criptografia TLS ≥1.2 e AES-256; EXIF limpo; geolocalização opt-in; hash SHA-256 e log de auditoria; limite 10MB por arquivo. | T1: Sem rede → fotos ficam na fila e sincronizam ao reconectar; T2: Arquivo >10MB → erro e sugestão de recompressão; T3: Foto com EXIF → remove metadados sensíveis; T4: Evidência salva → hash registrado no log; T5: Apenas 1 foto → marca insuficiente; T6 (exceção): erro de criptografia → cancela envio e notifica usuário. | Consentimento (geo opt-in); segurança ponta a ponta; privacidade por padrão. | P1 | **8 pts (Alto)** |

#### Dependências entre histórias
- **US-1** deve ser implementada primeiro (base de segurança e autenticação).  
- **US-2** e **US-3** dependem dela para validações seguras e explicabilidade.  
- **US-4** e **US-5** dependem das anteriores para uso de dados auditáveis e protegidos.

### 1.2 Justificativa das Estimativas de Esforço

As estimativas de esforço utilizam **story points** para indicar complexidade relativa.  
Os níveis foram definidos considerando **complexidade técnica**, **riscos de privacidade/segurança**, **dependências** e **volume de testes**.

- **3 pontos (Baixo)** → Implementação simples, poucas integrações, risco mínimo.  
- **5 pontos (Médio)** → Integrações moderadas, testes de segurança e dependências limitadas.  
- **8 pontos (Alto)** → Alta complexidade, múltiplas integrações, privacidade crítica e testes intensivos.  
- **13 pontos (Muito Alto)** → Funcionalidade ampla e crítica, exige planejamento e fatiamento futuro.

### 1.4 Conclusão

&emsp;As cinco histórias formam um backlog enxuto e de alto impacto, promovendo **segurança desde a base (US-1)**, **qualidade e explicabilidade (US-2 e US-3)**, **eficiência e justiça na execução (US-4)** e **proteção de dados em campo (US-5)**.  
&emsp;A sequência proposta — **US-1 → US-2/3/4 → US-5** — garante maturidade incremental: primeiro a segurança, depois a confiabilidade dos dados e, por fim, a operação segura e auditável.  
&emsp;Com linguagem mais centrada no usuário, testes cobrindo exceções e justificativas proporcionais, o artefato atinge um equilíbrio sólido entre usabilidade, privacidade e responsabilidade.

## 2. Wireframes

&emsp;Wireframes são representações visuais de baixa fidelidade utilizadas no processo de design de interfaces. Seu objetivo é mapear a estrutura, os fluxos e a disposição dos elementos principais de uma tela antes do desenvolvimento de protótipos mais detalhados ou do código final.  
De acordo com **Garrett (2011)**, wireframes ajudam a alinhar a visão de negócio, a experiência do usuário (UX) e os requisitos técnicos, servindo como um "esqueleto" da aplicação.  

&emsp;Neste projeto, os wireframes foram desenvolvidos com foco em **Privacy by Design (PbD)**, abordagem proposta por **Cavoukian (2009)** que defende a privacidade como requisito desde a concepção dos sistemas. Os princípios do PbD, como **minimização de dados, transparência, consentimento e segurança por padrão**, foram incorporados em cada tela para garantir que as necessidades das personas sejam atendidas de forma ética e responsável.

### 2.1 Wireframes Desenvolvidos 

#### Tela de Login

&emsp;A tela de login tem como objetivo permitir que usuários autenticados (fiscais, engenheiros ou administradores) acessem o sistema de forma segura.  

<div align="center">
<p>Imagem X: Tela de Login</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1756515668/Imagem_do_WhatsApp_de_2025-08-29_%C3%A0_s_21.36.47_c90f3d5e_rsrkom.jpg">
</div>


#### Decisões de Design:
- Campos obrigatórios: **Email** e **Identidade Funcional** (evitando coleta de dados não necessários, princípio da **minimização de dados**).  
- Uso de **MFA (autenticação multifator)** previsto nas User Stories, ainda que não representado visualmente no wireframe, como salvaguarda essencial para segurança.  
- Exibição de mensagem sobre **uso de cookies** com link para a Política de Privacidade, reforçando **transparência** e **consentimento informado**.  

#### Privacy by Design:
- **Privacidade por padrão**: apenas informações mínimas são solicitadas (email e credenciais funcionais).  
- **Transparência**: aviso sobre cookies logo na tela inicial, evitando práticas ocultas.  
- **Segurança ponta a ponta**: alinhamento com requisitos de MFA e RBAC presentes no backlog.


#### Tela de Criar Conta
&emsp;A tela de criação de conta foi desenhada para novos usuários do sistema, com campos essenciais.  

<div align="center">
<p>Imagem X: Tela de Criar Conta</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1756515668/Imagem_do_WhatsApp_de_2025-08-29_%C3%A0_s_21.34.31_1ee8354d_lgqebz.jpg">
</div>


#### Decisões de Design:
- Solicitação de apenas três dados: **Nome, Email e Identidade Funcional**, garantindo **minimização da coleta**.  
- Exibição de aviso sobre cookies antes da criação da conta, permitindo que o usuário **opte conscientemente** por prosseguir.  
- Possibilidade de redirecionar para tela de login, evitando redundância.  

#### Privacy by Design:
- **Minimização de dados**: apenas dados estritamente necessários são coletados.  
- **Consentimento informado**: checkbox de aceite visível antes de concluir a criação da conta.  
- **Transparência**: reforço da Política de Privacidade e menção à trilha de auditoria no rodapé, conectando com a rastreabilidade prevista nas User Stories.  


#### Tela de Consulta de ART
&emsp;A tela de consulta de ART foi desenhada para que fiscais e engenheiros validem informações de Anotações de Responsabilidade Técnica (ART) e visualizem a probabilidade de fraude ou inconsistência.  

<div align="center">
<p>Imagem X: Tela de Consulta</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1756515707/Imagem_do_WhatsApp_de_2025-08-29_%C3%A0_s_21.34.20_7aaa3a66_w5usyy.jpg">
</div>

#### Decisões de Design:
- Campo único para **número da ART** como chave de consulta, evitando exposição de dados desnecessários.  
- Exibição dos resultados em painel estruturado, com **campos mascarados** (como CREA e endereço) para proteger informações sensíveis.  
- Campo de **observações** para adicionar anotações, integrando o fluxo de fiscalização sem expor dados adicionais.  
- **Output do modelo** apresentado de forma clara e objetiva, evitando ambiguidades.  

#### Privacy by Design:
- **Minimização**: apenas a ART consultada é exibida, sem carga massiva de dados de terceiros.  
- **Transparência**: resultados apresentados em formato explicativo, alinhados ao princípio da **explicabilidade** do PbD.  
- **Segurança por padrão**: informações sensíveis aparecem mascaradas, reforçando o controle de acesso e a confidencialidade.  
- **Responsabilização (accountability)**: menção à trilha de auditoria no rodapé reforça a rastreabilidade de acessos e ações.  

### 2.2 Conclusão

&emsp;Os wireframes apresentados cumprem o papel de estruturar de forma clara e objetiva as funcionalidades principais do sistema: **login seguro, criação de conta com consentimento e consulta de ART com explicabilidade e proteção de dados**.  

&emsp;A incorporação dos princípios de **Privacy by Design** — minimização de dados, consentimento informado, transparência, segurança por padrão e accountability — garante que as necessidades das personas sejam atendidas não apenas em termos funcionais, mas também em relação à privacidade e segurança.


## 3. Modelo de Rede Neural (V1)

### 3.1 Relatório Modelo classificação de título principal

&emsp; Retomando o objetivo principal de quebrar o problema principal em problemas menores, essa camada do modelo futuro será responsável pela identificação de títulos principais dos engenheiros responsáveis pela elaboração dos documentos. Assim, a partir dos vetores dos textos de descrição da obra, será possível identificar qual título principal se relaciona a cada documento, facilitando a identificação de possíveis fraudes por exorbitância.

**Passo à passo**

**Preparação dos dados**

1. Generalização das classes alvo:

&emsp; No banco de dados disponibilizado pelo cliente, mais de 450 possíveis "TITULOS_PRINCIPAIS" foram encontrados. Isto é, os engenheiros podem ter muitas possíveis formações. Contudo, algo observado nos próprios processos fornecidos pelo CREA, muitas vezes vários engenheiros podem fazer as mesmas coisas, então algumas dessas classes foram unidas. Para observar como esse processo foi feito acesse [Generalização de Classes](../../src/Tratamento/). Esse script gera um parquet com duas colunas, TITULO_PADRONIZADO e TITULO_PRINCIPAL, a partir disso, foi possível guardar esse arquivo em um bucket do Google Cloud, gerar uma tabela de padronização de títulos e, a partir de uma query, criar uma view que alinhasse cada ART ao seu titulo já padronizado:

```sql
SELECT DISTINCT TITULO_PADRONIZADO, OBSERVACAO_ART, STATUS_ART
       FROM {TABLE_FQN}
              WHERE OBSERVACAO_ART IS NOT NULL
                     AND STATUS_ART = 'BAIXADA'
              LIMIT 20000
```

&emsp; Isso foi feito para que o modelo pudesse aprender mais facilmente a generalizar padrões das observações das ART's. Pois, com dados muito granulares, esse processo poderia ser muito complexo, mas com a solução aplicada, os valores unicos foram de mais de 450 para em torno de 150.

2. Vetorização de coluna de texto

&emsp; Para isso, foi seguido uma abordagem baseada em vetorização da coluna "DESCRICAO_ART" para permitir que o modelo entenda essa coluna. Para este fim, a técnica Word2Vec foi utilizada para criar embeddings dos textos, capturando o contexto e as relações semânticas entre as palavras, assim diferentes frases, escritas de maneiras diferentes, carregando diferentes significados, podem convergir em várias classificações. Outros algoritmos de vetorização, como TF-IDF e FastText e bag-of-words, também foram considerados, porém, ao estudarmos tanto o banco de dados quanto as melhores aplicações, a técnica Word2Vec se destacou como a mais promissora pois consegue se adaptar melhor a diferentes contextos e nuances da linguagem.

**Treinamento do modelo**

&emsp; O treinamento do modelo vai ser separado em 4 etapas a fim de facilitar a documentação:

1. **Treinamento do modelo base**: Nesta etapa, um modelo base será treinado utilizando a abordagem tradicional e rápida.

2. **Aprimoramento Inicial**: Etapa, algums técnicas aplicadas para melhorar métricas de avaliação do modelo.

3. **Regularização**: Nesta etapa, técnicas de regularização serão aplicadas para evitar overfitting e melhorar a generalização do modelo.

4. **Avaliação Final**: Por fim, o modelo será avaliado em um conjunto de dados de teste, e métricas de desempenho serão coletadas para verificar a eficácia do modelo.

#### Etapa 1: Treinamento do modelo base

&emsp;Para utilizar a abordagem tradicional e rápida, um modelo base foi treinado utilizando a técnica de aprendizado supervisionado. O modelo foi alimentado com um conjunto de dados rotulado, onde as descrições das ARTs estavam associadas aos seus respectivos títulos principais. O objetivo era que o modelo aprendesse a mapear as características das descrições para os títulos correspondentes. Para isso apenas 3 camadas foram utilizadas:

 - Embedding: A primeira camada foi responsável por transformar as palavras em vetores de alta dimensão, permitindo que o modelo capturasse as relações semânticas entre as palavras utilizando o modelo word2vec como base para os vetores. A camada de embedding é responsável por transformar as palavras em vetores de alta dimensão, permitindo que o modelo capture as relações semânticas entre as palavras.

 - LSTM: Uma espécie de RNN(Rede Neural Recorrente), responsável por lidar com dados sequênciais(textos, séries temporais, etc). Isto é dados onde uma primeira entrada pode mudar o sentido da última. No caso de descrições de ARTs, a ordem das palavras e a estrutura da frase são fundamentais para entender o significado completo, isso pois uma primeira palavra unida com uma ultima pode mudar completamente o sentido de uma frase. Isso é necessário pois em entradas muito longas o gradiente de atualização dos pesos e bias pode "explodir", assumindo valores muito altos ou nulos, impedindo o modelo de aprender os padrões dos dados(e por isso não entendendo contextos longos e complexos). Isso se deve a como os pesos são atualizados entre as camadas(em uma formula mais simples):


   $$ W:=W+\eta \frac{\partial L}{\partial W}$$


Com isso, caso 
$$\frac{\partial L}{\partial W}$$ 
seja extremamente alto ou muito baixo, os pesos começam a se ajustar de forma inadequada, levando a um desempenho ruim do modelo. Para mitigar esse problema, técnicas como o LSTM foram implementadas, permitindo que o modelo aprenda a longo prazo e capture dependências mais complexas nas sequências de texto.

 - **Camada de Saída**: A camada final do modelo é responsável por gerar as previsões. Ela utiliza uma função de ativação softmax para produzir uma distribuição de probabilidade sobre os títulos principais, permitindo que o modelo selecione o título mais provável com base na descrição da ART, nessa foi escolhido como função de perda a sparse categorical crossentropy, isso pois ela é necessária em problemas de categorização multiclasse por label encoding. O calculo é realizado pela formula

 $$L = - \sum_{c=1}^{C} y_{true,(c)} \log(y_{pred}^{(c)})$$

&emsp; Além disso, as seguintes métricas foram utilizadas para avaliação do modelo:

 - Acurácia: Mede a proporção de previsões corretas em relação ao total de previsões. Isso pois para chegar a acurácia, é utilizado o seguinte cálculo:
  
 $$\text{Acurácia} = \frac{\text{Verdadeiros Positivos} + \text{Verdadeiros Negativos}}{\text{Total}}$$

Essa métrica foi utilizada para avaliar a performance geral do modelo e foi aplicada diretamente no modelo.

 - F1-Score: Considera tanto a precisão quanto a revocação, sendo uma métrica mais robusta para classes desbalanceadas. Ela é calculada pela fórmula:
  
 $$\text{F1-Score} = 2 \cdot \frac{\text{Precisão} \cdot \text{Revocação}}{\text{Precisão} + \text{Revocação}}$$

Essa métrica foi utilizada para avaliar a performance do modelo em classes desbalanceadas. Mas não foi aplicada no treino do modelo. Apenas foi utilizada para avaliar a performance de teste.

 - Recall: Mede a capacidade do modelo de identificar corretamente as instâncias positivas. É calculado pela fórmula:

 
 $$\text{Recall} = \frac{\text{Verdadeiros Positivos}}{\text{Verdadeiros Positivos} + \text{Falsos Negativos}}$$

&emsp; Com essas camadas, o modelo teve dificuldade em generalizar os dados e em compreender padrões nas classes minoritárias, gerando previsões imprecisas e enviesadas. Como é possível ver no gráfico de loss, o modelo está "decorando" e não prevendo corretamente, provavelmente porque não conseguiu aprender as características das classes minoritárias.

<div align="center">
<p>Imagem X: Loss durante o treinamento do modelo base</p>
<img src="../../assets/first_model.png" alt="Loss durante o treinamento do modelo base">
</div>

&emsp;Com isso, primeiramente, foi decidido tentar realizar ajustes acerca do desbalanceamento das classes, o que levou à segunda etapa.

#### Etapa 2: Aprimoramento Inicial

&emsp; O primeiro passo a se fazer foi definido como tentar balancear classes, mas não aplicando um _oversampling_ ou _downsampling_, mas sim utilizando técnicas de _class weighting_. A ideia por trás do _class weighting_ é atribuir pesos diferentes às classes durante o treinamento, de modo que o modelo preste mais atenção às classes minoritárias. Isso é feito ajustando a função de perda para penalizar mais os erros nas classes menos representadas. Com isso, espera-se que o modelo aprenda a identificar melhor essas classes e, consequentemente, melhore sua performance geral. 

&emsp; A fim de entender como esse novo parâmetro afeta o treinamento, foi realizado um treino com _class weighting_ e comparado com o treinamento anterior, porém com mais épocas, para que fosse possível observar as diferenças no comportamento do modelo. Com isso, foi observado o seguinte padrão de loss e val_loss:

<div align="center">
<p>Imagem Y: Loss durante o treinamento do modelo com class weighting</p>
<img src="../../assets/mid2_model.png" alt="Loss durante o treinamento do modelo com class weighting">
</div>

&emsp; Com isso, foi possível observar que o uso de _class weighting_ apenas, na verdade, apenas piorou, de certa forma o modelo. Dessa vez, definitivamente o modelo apenas decorou o padrão dos dados de treino, não chegando a nenhum padrão ideal para os dados de validação(sendo possível observar pelo aumento da val_loss, nunca sendo menor que o valor inicial). Então, a fim de entender se, talvez, o modelo estivesse aplicando pesos muito altos para as classes minoritárias, foi decidido aplicar "Dropouts" e congelar os vetores da camada de embeding, para que assim o modelo não se tornasse tão dependente dessas características específicas de novas entradas e realmente aprendesse a generalizar.

&emsp; A técnica de Dropout consiste em desativar aleatoriamente uma fração das unidades de uma camada durante o treinamento, forçando o modelo a aprender representações mais robustas e a não depender de características específicas dos dados de treino. Com isso, espera-se que o modelo generalize melhor para novos dados e, consequentemente, melhore seu desempenho em tarefas de validação. Com isso, duas camadas de "Dropout" foram adicionadas ao modelo, uma após a camada Embedding e outra após a camada LSTM. Isso pois essas camadas são responsáveis por capturar diferentes níveis de abstração nos dados, e a aplicação de Dropout pode ajudar a evitar o overfitting, permitindo que o modelo aprenda a generalizar melhor. Com isso, os resultados alcançados foram:

<div align="center">
<p>Imagem Z: Loss durante o treinamento do modelo com Dropout</p>
<img src="../../assets/lossDrop.png" alt="Loss durante o treinamento do modelo com Dropout">
</div>

&emsp; Agora que temos certeza de que o modelo está com as classes levemente balanceadas, o resultado apresentado significa que o modelo ainda está apresentando overfitting, pois a diferença entre a loss de treino e a loss de validação continua alta e o loss de validação sobe enquanto o loss de treino diminui. Por isso, alguns outros hiperparâmetros e regularizações foram testados para tentar mitigar esse problema.

#### Etapa 3: Regularizações

&emsp; Mesmo após aplicar o método de Dropout, o modelo ainda apresentava sinais de overfitting. Para tentar mitigar esse problema, foram testadas algumas técnicas adicionais. Primeiramente, a camada de Dropout seguinte à camada de Embeding foi substituida por uma camada de Spatial Dropout 1D. Enquanto o Dropout convencional desativa aleatoriamente unidades individuais, o Spatial Dropout 1D desativa unidades inteiras em uma dimensão, o que é mais adequado para dados sequenciais, como texto. Essa abordagem ajuda a preservar a estrutura espacial dos dados e a melhorar a generalização do modelo. Com isso o resultado encontrado foi:

<div align="center">
<p>Imagem Y: Loss durante o treinamento do modelo com Spatial Dropout 1D</p>
<img src="../../assets/lossGru.png" alt="Loss durante o treinamento do modelo com Spatial Dropout 1D">
</div>

&emsp; Com isso, o modelo apresentou uma melhora na generalização, com a loss de validação iniciando uma diminuição da distância em relação à loss de treino, porém ainda estando muito irregular. Com isso, outra camada substituida foi a camada de LSTM, apesar de ser excencial em modelos de PLN, ela foi substituida por uma camada Bidirectional GRU. A camada GRU (Gated Recurrent Unit) é uma variante das LSTMs que possui uma estrutura mais simples e menos parâmetros, o que pode ajudar a reduzir o overfitting. Além disso, a camada Bidirectional permite que o modelo tenha acesso ao contexto tanto anterior quanto posterior de uma sequência, melhorando a captura de dependências de longo alcance nos dados. Isso foi feito pois o LSTM podia estar causando a instabilidade entre dados de treino e teste, chegando então à esses resultados:

<div align="center">
<p>Imagem X: Loss durante o treinamento do modelo com Bidirectional GRU</p>
<img src="../../assets/GRUloss.png" alt="Loss durante o treinamento do modelo com Bidirectional GRU">
</div>

&emsp; Com isso, o modelo apresentou uma melhora significativa no padrão para a loss de validação, que agora se mantém mais próxima da loss de treino, indicando uma melhor generalização do modelo, mas ainda sendo altamente instável. Isso pode indicar que talvez, dado o vetor das observações, o modelo ainda esteja lutando para capturar padrões consistentes nos dados de validação. Por isso vamos agora tentar priorizar vetores/tokens que possuam mais significado, para isso utilizaremos uma layer de Global Max Pooling. Com isso alcançamos uma redução significativa na dimensionalidade dos dados, mantendo as características mais relevantes e melhorando a eficiência de aprendizado do modelo, mas uma queda da acurácia, chegando à 22%.
 Então foi decidido aplicar Reduce LR on Plateau para tentar estabilizar o treinamento e melhorar a acurácia.

##### Etapa 4: Avaliação Final

&emsp; Com a aplicação do Reduce LR on Plateau, o modelo conseguiu manter a taxa de loss de validação abaixo da taxa de loss de treino, indicando uma melhora na generalização. Além disso, a acurácia do modelo aumentou para 41%, 
porém o modelo continua apresentando instabilidade durante o treinamento, com flutuações significativas na loss de validação. Isso sugere que ainda há espaço para melhorias na arquitetura do modelo e nas técnicas de regularização utilizadas.

&emsp; As métricas finais alcançadas foram:

| Classe                   | Precision | Recall | F1-Score | Support |
|---------------------------|-----------|--------|----------|---------|
| ENGENHEIRO AGRIMENSURA    | 0.12      | 0.60   | 0.21     | 10      |
| ENGENHEIRO AGRONOMIA      | 0.12      | 0.39   | 0.19     | 38      |
| ENGENHEIRO AMBIENTAL      | 0.12      | 0.27   | 0.16     | 33      |
| ENGENHEIRO CIVIL          | 0.94      | 0.20   | 0.33     | 1060    |
| ENGENHEIRO COMUNICAÇÕES   | 0.06      | 0.60   | 0.10     | 5       |
| ENGENHEIRO ELÉTRICA       | 0.74      | 0.30   | 0.43     | 353     |
| ENGENHEIRO FLORESTAL      | 0.09      | 0.50   | 0.15     | 8       |
| ENGENHEIRO MECÂNICA       | 0.72      | 0.38   | 0.50     | 361     |
| ENGENHEIRO PRODUÇÃO       | 0.02      | 0.21   | 0.04     | 14      |
| ENGENHEIRO QUIMICO        | 0.06      | 0.53   | 0.10     | 15      |
| ENGENHEIRO SEGURANÇA      | 0.03      | 0.56   | 0.05     | 9       |
| OUTRAS                    | 0.17      | 0.09   | 0.11     | 47      |
| TECNÓLOGO EM MECÂNICA     | 0.01      | 0.14   | 0.02     | 7       |
| TÉCNICO EM EDIFICAÇÕES    | 0.02      | 0.57   | 0.04     | 14      |
| TÉCNICO EM ELÉTRICA       | 0.13      | 0.77   | 0.22     | 26      |
| **Accuracy**              |           |        | 0.27     | 2000    |
| **Macro Avg**             | 0.22      | 0.41   | 0.18     | 2000    |
| **Weighted Avg**          | 0.77      | 0.27   | 0.36     | 2000    |

#### Próximos passos

&emsp; A partir dos resultados obtidos, algumas ações podem ser consideradas para melhorar ainda mais o desempenho do modelo:

1. **Aprimoramento da Arquitetura**: Testar diferentes arquiteturas de rede neural, como Transformers, que têm se mostrado eficazes em tarefas de PLN.
2. **Ajuste de Hiperparâmetros**: Realizar uma busca mais aprofundada por hiperparâmetros ideais, utilizando técnicas como Grid Search ou Random Search.
3. **Aumento de Dados**: Implementar técnicas de aumento de dados para criar um conjunto de treinamento mais robusto e diversificado.
4. **Análise de Erros**: Realizar uma análise detalhada dos erros cometidos pelo modelo para identificar padrões e áreas de melhoria.

### 3.2. Modelo por Distância

&emsp;Nesta seção documentamos, passo a passo, o fluxo completo do notebook "distance_model". O objetivo é explicar as decisões técnicas, o racional por trás de cada etapa e descrever como cada trecho de código transforma os dados e contribui para o modelo final.

#### 3.2.1. Carregamento da base

- Objetivo: obter um conjunto de dados representativo e balanceado para treinar um classificador que utilize a distância entre cidade do profissional e cidade da obra como preditor de anulação (proxy de fraude).
- Decisão de amostragem: selecionamos 1200 registros de ARTs não anuladas e 1200 registros anulados. Motivo:
  - Desequilíbrio de classes é um problema comum em detecção de fraude. Treinar com classes extremamente desbalanceadas (muito mais negativos que positivos) causa modelos tendenciosos para a classe majoritária.
  - Uma abordagem simples e controlada para demonstrar pipeline e comportamento do modelo é criar um dataset balanceado por under-sampling da classe majoritária, no nosso caso tinhamos apenas 1200 ARTs rotuladas como fraudulentas, então ajustamos a quantidade das não fraudulentas reduzindo sua amostragem.


- SELECT * FROM ... WHERE STATUS_ART != 'ANULADA' LIMIT 1200
  - Recupera até 1200 registros classificados como não anuladas (classe negativa).
  - LIMIT usado para controlar volume e tempo de execução no notebook.
- SELECT * FROM ... WHERE STATUS_ART = 'ANULADA' LIMIT 1200
  - Recupera até 1200 registros de ARTs anuladas (classe positiva).
- pd.concat([df, df_anul])
  - Junta as duas amostras em um único DataFrame para análise e modelagem.

Riscos e observações:
- Under-sampling descarta informação; reportar esse trade-off no relatório e, em trabalho futuro, comparar com abordagens que mantêm mais dados.

#### 3.2.2. Tratamento da Base

- Objetivo: padronizar campos relevantes (CEP, cidades/UF), garantir integridade geográfica e prover features para cálculo de distância.
- Racional geral: dados administrativos costumam vir com formatações heterogêneas (strings com pontuação, floats com ".0", nulos). Normalizações simples aumentam taxa de merge com bases externas (centroides), reduzindo distâncias perdidas (NaN).

&emsp;Principais transformações e por quê:

1. Normalização de CEP (_normalize_cep):
   - Problema: alguns CEPs vieram como números (ex.: 12345000.0), strings com traço (12.345-000) ou incompletos.
   - Solução aplicada:
     - Tratamos NaN → None: evita exceções downstream.
     - Convertemos floats terminados em ".0" (ex.: "12345000.0") para inteiro textual.
     - Removemos não-dígitos com regex para eliminar traços/pontos/espaços.
     - Preenchemos com zeros à esquerda quando possível (ex.: "12345" → "00012345") para preservar informações em casos de formatação truncada.
     - Retornamos None se comprimento inválido (>8 ou 0).

2. Normalização de cidade/UF (_norm_key_city_uf):
   - Problema: variação de acentuação, caixa e espaços impede joins com bases de municípios.
   - Solução:
     - Unidecode para remover acentos.
     - strip() e upper() para uniformizar.
     - Combinar UF e cidade em uma chave "UF|CIDADE" para join determinístico.

3. Carregamento de centróides (_load_centroids):
   - Fonte: CSV público com município, UF, lat e lon.
   - Objetivo: obter coordenadas representativas (centróides) para cada município/UF, permitindo cálculo de distância entre município do profissional e município da obra sem depender de CEP ou endereço preciso.
   - Tratamentos:
     - Detecção automática de nomes de colunas (robustez para diferentes CSVs).
     - Conversão numérica de lat/lon com coerção (erros → NaN).
     - Mapeamento de código de UF para sigla quando necessário (UF_BY_COD).
     - Construção da chave normalizada (consistente com _norm_key_city_uf).
     - Remoção de duplicatas por chave.
   - Usar centróides é uma aproximação robusta quando endereços ponto-a-ponto não estão disponíveis; é suficiente para identificar mobilidade municipal.

4. Merge e cálculo de distância:
   - Merge left com centroids para lat/lon do profissional (lat_prof/lon_prof) e da obra (lat_obra/lon_obra).
   - Cálculo de distância geodésica via geopy.geodesic:
     - Função _dist_km retorna NaN se coordenadas faltantes.
     - Retornamos DISTANCIA_KM em quilômetros.
   - Diagnóstico:
     - Imprime resumo das distâncias (describe) para avaliar distribuição.
     - Identifica causas de distância faltante (município não mapeado) e mostra exemplos.
   - Racional: fornecer métricas de qualidade (quantos registros perderam distância) e permitir correções (corrigir nomes de municípios, enriquecer base de centróides).

Decisões de projeto:
- Não imputar distância quando faltam coordenadas, pois imputação por média mascararia problemas de mapeamento e introduziria viés.
- Manter colunas de "causa_prof"/"causa_obra" para auditoria e rotas de correção futuras.

#### 3.2.3. Cálculo da distância

- Objetivo: transformar informações textuais de cidade/UF em uma variável numérica (DISTANCIA_KM) que represente mobilidade geográfica entre profissional e obra.
- Passos:
  - Normalizar chaves cidade+UF.
  - Join com centróides.
  - Calcular distância geodésica (geodesic) entre latitudes/longitudes dos centróides.
- Por que usar distância municipal e não endereço exato:
  - Endereços exatos não estão padronizados e nem sempre disponíveis.
  - Centròides municipais funcionam como proxy para mobilidade regional (mesma cidade ≈ distância ≈ 0).
  - Simplifica e evita ruído de coordenadas mal geocodificadas.

#### 3.2.4. Aplicação do Modelo

- Objetivo: avaliar se a distância sozinha é um preditor útil para anulações (proxy de fraude).
- Abordagem: treinar uma rede neural simples (Sequential) usando apenas DISTANCIA_KM como entrada.
- Pré-processamento:
  - Criação do target:
    - FRAUDE = (STATUS_ART == 'ANULADA').astype(int)
    - Simples e transparente: rótulo binário.
  - X = df[['DISTANCIA_KM']].fillna(0)
    - Escolha de fillna(0): facilita treinar sem erros; flag de ausência deve ser mantida se interpretar NaNs for importante (p.ex. criar is_distance_missing).
  - StandardScaler:
    - Distância é escalada porque redes neurais convergem melhor com features centradas e com variância padronizada.

- Problema e variável‐alvo:

&emsp;Nós mapeamos diretamente o status para um rótulo binário porque o objetivo operacional é separar casos anulados de não anulados. Essa escolha mantém o problema simples e evita ambiguidade de rótulo. Também facilita o uso de métricas clássicas de classificação binária (precision/recall/F1/AUC).

- Seleção de features

&emsp;Nós começamos com uma única variável interpretável para isolar o valor preditivo da distância como proxy de mobilidade. Isso cria um baseline claro: se a distância, sozinha, não sustenta um modelo minimamente útil, sabemos que será preciso enriquecer o espaço de features. Essa estratégia reduz confusão sobre o que está “carregando” o modelo e facilita explicação a auditorias.

- Escalonamento

&emsp;StandardScaler antes da rede
Redes treinadas com gradiente descendente convergem melhor quando as features estão centradas e com variância unitária. Isso estabiliza o otimizador, reduz sensibilidade a escala e evita que o bias inicial domine a atualização dos pesos.

- Arquitetura da rede

&emsp;Topologia pequena: Dense(16, ReLU) → Dropout(0.3) → Dense(8, ReLU) → Dropout(0.3) → Dense(1, Sigmoid)

&emsp;Com apenas uma feature, uma rede grande seria desnecessária e aumentaria o risco de overfitting. Duas camadas densas pequenas dão capacidade para modelar limiares e curvaturas simples (por exemplo, “risco cresce após X km”).

&emsp;ReLU nas escondidas: evita saturação e acelera o treino, além de ser padrão robusto em redes rasas.

&emsp;Sigmoid na saída: produz probabilidade para a classe positiva, compatível com binary_crossentropy.

&emsp;Dropout(0.3): regularização explícita para desestimular memorizar ruído (especialmente importante com dataset pequeno e uma única feature).

&emsp;Inicialização padrão (Glorot): suficiente para redes rasas; não foi priorizada a afinação da inicialização para manter o escopo enxuto.

- Função de perda e métrica primária: binary_crossentropy

&emsp;É a perda canônica para classificação binária probabilística; penaliza predições muito confiantes quando incorretas e favorece calibração.

&emsp;accuracy como métrica de monitoramento
Usada por praticidade nos logs de treino, mas não como critério final de sucesso (em fraude, accuracy pode ser enganosa). A avaliação decisiva é feita com precision, recall, F1 e AUC.

- Otimizador e taxa de aprendizado

&emsp;Adam adapta os passos por parâmetro (momento + RMSProp), converge rápido e costuma ser robusto com dados ruidosos. A taxa 0.01 foi escolhida para agilizar experimentação; reconhecemos que pode ser alta e, por isso, monitoramos val_loss. A busca posterior confirmou que 0.01 funcionou bem dado o restante da configuração.

- Balanceamento

&emsp;Mantivemos class_weight para amortecer pequenas variações e porque, no mundo real, a classe positiva (fraude/anulação) costuma ser minoritária e mais custosa. Isso preserva desde já uma prática coerente com o cenário operacional.

- Particionamento e validação

&emsp;Holdout + validation_data durante o treino
Acompanhamos val_loss para detectar over/underfitting e decidir se menos épocas podem ser melhores (o que o tuning acabou confirmando). É um mecanismo simples e eficaz de controle de generalização.

- Épocas e tamanho de lote (configuração inicial)

&emsp;50 épocas oferecem tempo de convergência sem treinos longos; 25 como batch pequeno melhora a frequência de atualização dos pesos em bases menores, o que pode ajudar a escapar de mínimos ruins. O tuning posterior recalibrou ambos para um ponto mais eficiente.

- Limiar de decisão

&emsp;Mantivemos 0.5 para comparabilidade entre execuções. Para operação, pretendemos calibrar o limiar visando maximizar F1 ou fixar recall/precision conforme o custo de erro definido pelo negócio (ex.: priorizar alto recall para não perder fraudes, desde que o volume de falsos positivos seja gerenciável).

Observações críticas:
- Usar apenas DISTANCIA_KM limita severamente a capacidade preditiva: distância é apenas um sinal entre muitos possíveis. Este experimento mostra o poder (ou limitação) daquela feature isolada.
- Interpretabilidade: modelos simples são preferíveis para justificar decisões a auditores; aqui a rede demonstra pipeline, mas modelos lineares (logistic regression) podem ser mais transparentes.

#### 3.2.5. Ajustes dos hiperparâmetros

- Objetivo: explorar combinação de parâmetros do modelo (neurônios, learning_rate, activation, batch_size, epochs) para melhorar as métricas.
- Estratégia:
  - KerasClassifier wrapper + RandomizedSearchCV para busca aleatória com cv=3.
  - Espaço de busca reduzido para manter tempo computacional controlado.
- Por que RandomizedSearch (vs GridSearch):
  - Em espaços grandes, RandomizedSearch encontra boas regiões com menos avaliações.
  - Prático quando recursos computacionais são limitados e demora menos para executar.
- Cuidados e validação:
  - Uso de class_weight no fit para respeitar balanceamento.
- Métricas:
  - scoring="f1" escolhido porque f1 balanceia precisão e recall — adequado para problemas de fraude em que tanto falsos negativos quanto falsos positivos têm custo.
- Avaliação final:
  - Melhor modelo reavaliado no conjunto de teste; calcular ROC AUC, classification_report e matriz de confusão.

- Estratégia de busca: RandomizedSearchCV vs. Grid Search

&emsp;O espaço de hiperparâmetros (neurônios, taxa de aprendizado, ativação, batch, épocas) cresce combinatoriamente. A busca aleatória encontra boas regiões com menos avaliações, o que reduz tempo computacional sem perda relevante de qualidade em problemas pequenos.

- Validação cruzada

&emsp;Três folds oferecem um bom compromisso entre variância da estimativa e custo de processamento na nossa base. Com dados limitados, aumentar muito o número de folds gera custo alto com ganhos marginais.

- Métrica de seleção

&emsp;O F1 combina precision e recall, refletindo o trade-off essencial em fraude (custo de falso negativo e de falso positivo). Accuracy foi evitada porque pode mascarar desempenho em classes com custos diferentes ou desequilíbrio.

- Hiperparâmetros explorados e por quê

&emsp;Número de neurônios (capacidade do modelo):
Testamos faixas pequenas (p.ex., 4–32/64) porque há apenas uma feature; muita capacidade superajusta sem ganho real. O melhor veio com 8 neurônios, coerente com a baixa complexidade necessária para modelar uma fronteira simples com uma única variável.

&emsp;Ativação (relu vs. alternativas):
ReLU é robusta, não satura na região positiva e facilita o fluxo de gradiente. Ativações saturantes (como tanh/sigmoid) tendem a aprender mais devagar e são menos estáveis neste cenário.

&emsp;Taxa de aprendizado (learning_rate):
Exploramos valores práticos (p.ex., 1e-4 a 1e-2); 0.01 performou melhor na nossa combinação, indicando que passos mais largos aceleraram a convergência sem instabilidade dada a arquitetura pequena e o batch vencedor.

&emsp;Tamanho do batch:
Valores médios (32–128) costumam aproveitar vetorização e produzir gradientes mais estáveis. O melhor foi 64, ponto de equilíbrio entre ruído de gradiente (que ajuda generalização) e eficiência computacional.

&emsp;Número de épocas:
O melhor foi 20, sugerindo que o aprendizado satura cedo e épocas adicionais aumentam overfitting sem ganho. Isso foi consistente com o comportamento de val_loss.

&emsp;Dropout:
Mantivemos fixo em 0.5 para reduzir o espaço de busca e garantir um nível de regularização estável, já que o foco do tuning estava nos hiperparâmetros mais sensíveis para esse problema (capacidade, taxa de aprendizado e regime de otimização).

- Resultado do tuning e sua coerência

&emsp;Melhor combinação: {neurons: 8, learning_rate: 0.01, epochs: 20, batch_size: 64, activation: 'relu'}

&emsp;O que não tunamos (e por quê)

&emsp;Inicialização e otimizadores alternativos:
Mantivemos a inicialização padrão (Glorot) e Adam por serem sólidos defaults em redes rasas. Explorar muitas combinações aqui aumentaria a busca sem expectativa de ganho significativo dado uma única feature.

- Riscos e mitigação

&emsp;Risco de superajuste ao validation scheme
Com dados pequenos, a própria validação cruzada pode induzir viés se repetida muitas vezes. Mantivemos cv=3, busca parcimoniosa e arquitetura pequena para reduzir esse risco.

- Sinal insuficiente
&emsp;Como o tuning foi feito sobre uma única feature, existe teto de desempenho. O tuning mapeia hiperparâmetros estáveis, mas não cria sinal novo; por isso, priorizamos enriquecer features nos próximos passos.

#### 3.2.6. Resultados obtidos

- Best params (busca): {'neurons': 8, 'learning_rate': 0.01, 'epochs': 20, 'batch_size': 64, 'activation': 'relu'} — busca plausível para experimento, mas não resolve o problema de signals.
- Best F1 (CV): 0.509 — indica desempenho moderado em CV, mas não garante generalização.
- Classification report (teste, suporte 360/360):
    - Classe 0 (não anulada): precision 0.44, recall 0.07, f1 0.13 → modelo quase nunca identifica negativos (alto FN).
    - Classe 1 (anulada): precision 0.49, recall 0.91, f1 0.64 → modelo tende a rotular quase tudo como positivo.
    - Accuracy 0.49, macro F1 0.38 — desempenho global ruim.
- Matriz de confusão (720 amostras):
    - TN = 27, FP = 333, FN = 34, TP = 326 → o modelo prevê 1 em 659/720 casos; falsos positivos muito altos.

<div align="center">
<p>Imagem X: loss - val_loss</p>
<img src="../../assets/image.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

&emsp;Ao analisarmos o desempenho do nosso modelo, observamos primeiramente o comportamento do treinamento e da validação ao longo das épocas. A função de perda (loss) no conjunto de treino apresentou uma redução gradual, o que indica que o modelo estava, de fato, aprendendo os padrões presentes nos dados utilizados para o ajuste dos pesos. No entanto, a função de perda de validação (val_loss) não seguiu a mesma tendência estável. Ela apresentou oscilações consideráveis, sugerindo que o modelo não conseguiu generalizar bem. Isso significa que, embora ele tenha aprendido algo com os dados de treino, teve dificuldades em manter esse aprendizado consistente quando avaliado com novos exemplos.

<div align="center">
<p>Imagem X: Matriz de confusão</p>
<img src="../../assets/matriz.png" alt="Arquitetura para extração e análise de dados estruturados e não estruturados">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

&emsp;Quando analisamos a matriz de confusão, percebemos um comportamento importante: a maior parte das previsões foi concentrada na classe fraude. Dos 360 exemplos reais da classe não fraude, apenas 27 foram corretamente classificados, enquanto 333 foram confundidos com fraude. Já para os exemplos de fraude, o modelo teve um desempenho melhor, acertando 326 casos e errando 34. Isso nos mostra que o modelo aprendeu a identificar bem os exemplos de fraude, mas praticamente deixou de lado os de não fraude, o que gera um desequilíbrio nas previsões.

&emsp;Esse desequilíbrio fica ainda mais evidente quando olhamos para o classification report. Para os casos de não fraude, a precisão (precision) foi de 0.44, mas o recall foi muito baixo, apenas 0.07. Isso significa que, embora o modelo até acerte algumas vezes quando prevê não fraude, ele raramente consegue reconhecer de fato esses exemplos. O F1-score, que combina precisão e recall, ficou em apenas 0.13, confirmando essa dificuldade. Já para os casos de fraude, os resultados foram melhores: o recall chegou a 0.91, o que mostra que a maioria dos exemplos de fraude foi detectada corretamente. Porém, a precisão foi de 0.49, indicando que houve muitos falsos positivos, ou seja, várias previsões de fraude que na realidade eram não fraude. O F1-score, nesse caso, foi de 0.64, superior ao da classe não fraude, mas ainda insuficiente para caracterizar um bom desempenho.

&emsp;A acurácia global do modelo foi de 49%, o que, na prática, é equivalente a adivinhar aleatoriamente em um problema de duas classes. Esse resultado é confirmado pela métrica AUC-ROC, que ficou em 0.49. Como o AUC varia de 0 a 1 e valores próximos de 0.5 representam desempenho aleatório, percebemos que nosso modelo não conseguiu aprender padrões significativos para diferenciar fraudes de não fraudes.

&emsp;De forma geral, os resultados nos mostram que o modelo ficou enviesado para a detecção de fraude. Ele até conseguiu identificar a maior parte dos exemplos de fraude, mas às custas de praticamente ignorar os de não fraude. Isso pode estar relacionado a um possível desbalanceamento nos dados ou à dificuldade do modelo em encontrar padrões mais sutis que diferenciem as duas situações.

&emsp;Diante disso, concluímos que será necessário rever algumas etapas do processo. Podemos, por exemplo, testar técnicas de balanceamento de classes, ajustar o pré-processamento dos dados ou mesmo explorar arquiteturas mais complexas de rede neural. Nosso objetivo é alcançar um modelo que não apenas acerte bem os casos de fraude, mas que também seja capaz de reconhecer os de não fraude, garantindo maior equilíbrio e confiabilidade nas previsões.

#### 3.2.7. Futuras melhorias

1. Enriquecimento de features
   - Incluir: valor da ART, tipo de ART, reuso de anexos (hash_count), delta pagamento→baixa, número de ARTs por profissional nos últimos 12 meses, burst_submissions.
   - Por quê: fraudes são multissinais; modelos multivariados detectam padrões complexos.

2. Tratar NaNs de distância de forma explícita
   - Em vez de fillna(0), criar flag is_distance_missing e imputar com média/mediana ou modelo de imputação.
   - Por quê: NaNs têm significado (municipio não mapeado), que deve ser preservado.

3. Amostragem e validação
   - Testar técnicas alternativas: stratified k-fold, uso de SMOTE, calibração de probabilidades e verificação em conjuntos temporais (time split).
   - Por quê: fraude é um problema temporal; validação temporal evita vazamento.

4. Interpretabilidade
   - Usar modelos explanáveis (logistic regression com L1, SHAP para árvores) para produzir justificativas legíveis para auditores.
   - Por quê: explicabilidade é requisito regulatório e operacional para auditores.

5. Integração operacional
   - Transformar pipeline em funções reusáveis e manter artefatos (scaler, encoders) versionados.
   - Implantar monitoramento (drift detection) e painel para priorização.

6. Qualidade dos dados geográficos
   - Melhorar base de centróides, integrar geocoding por CEP/ViaCEP quando disponível, revisar nomes de municípios com fuzzy matching.
   - Por quê: reduzir NaNs e melhorar precisão de DISTANCIA_KM.

7. Experimentos com modelos alternativos
   - Testar regressão logística, RandomForest, XGBoost e comparar AUC/F1/calibration.
   - Por quê: modelos tree-based costumam capturar interações com poucas transformações e fornecem importâncias de variável interpretáveis.

&emsp;O notebook implementa um pipeline didático e reprodutível: coleta amostral balanceada, limpeza de campos críticos (CEP, cidade/UF), criação de variável DISTANCIA_KM via centróides e treino de um classificador neural simples para avaliar sinal único de mobilidade. As escolhas foram justificadas para reduzir ruído, permitir interpretação técnica e manter replicabilidade; as limitações (under-sampling, imputação de NaNs, uso de única feature) estão explicitadas e servem de guia para trabalhos futuros
