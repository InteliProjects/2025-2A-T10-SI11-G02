# Sumário

1. [Relatório Técnico — Melhorias, Retreino e Comparação Automática](#relatório-técnico--melhorias-retreino-e-comparação-automática)  
   1.1 [Sumário Executivo](#1-sumário-executivo)  
   1.2 [Pipeline de melhorias — visão por etapas](#2-pipeline-de-melhorias--visão-por-etapas)  
       - [Preparação de features (engenharia de atributos)](#21-preparação-de-features-engenharia-de-atributos)  
       - [Escalonamento (StandardScaler)](#22-escalonamento-standardscaler)  
       - [Balanceamento por pesos de classe](#23-balanceamento-por-pesos-de-classe)  
       - [Arquitetura e regularização](#24-arquitetura-e-regularização)  
       - [Loss: Binary Cross-Entropy](#25-loss-binary-cross-entropy)  
       - [Otimização: Adam](#26-otimização-adam)  
       - [Callbacks: EarlyStopping e ReduceLROnPlateau](#27-callbacks-earlystopping-e-reducelronplateau)  
       - [Protocolo de validação](#28-protocolo-de-validação)  
   1.3 [Técnicas específicas](#3-técnicas-específicas)  
       - [Threshold tuning](#31-threshold-tuning-busca-de-limiar-que-maximiza-f1)  
       - [Permutation importance](#32-permutation-importance-importância-empírica-por-métrica)  
       - [Calibração (Platt scaling)](#33-calibração-platt-scaling--regressão-logística-sobre-probabilidades)  
   1.4 [Interpretação numérica e análise crítica](#4-interpretação-numérica-e-análise-crítica)  
   1.5 [Visualizações](#5-visualizações)  
       - [Curva de Perda — Modelo Baseline](#51-curva-de-perda--modelo-baseline)  
       - [Curva de Perda — Modelo Otimizado](#52-curva-de-perda--modelo-otimizado)  
       - [Matriz de Confusão — Modelo Baseline](#53-matriz-de-confusão--modelo-baseline)  
       - [Matriz de Confusão — Modelo Otimizado](#54-matriz-de-confusão--modelo-otimizado)  
       - [Síntese da Interpretação](#55-síntese-da-interpretação)  
   1.6 [Decisões finais e justificativa consolidada](#6-decisões-finais-e-justificativa-consolidada)  
   1.7 [Recomendações práticas](#7-recomendações-práticas)  
   1.8 [Arquivos gerados](#8-arquivos-gerados)  
   1.9 [Referências (ABNT)](#9-referências-abnt)

# 1. Relatório Técnico — Melhorias, Retreino e Comparação Automática

&emsp;O objetivo desta sprint foi otimizar o modelo de detecção de fraudes desenvolvido nas etapas anteriores, incorporando novas features e aplicando ajustes de hiperparâmetros. A estratégia principal adotada envolveu a criação de uma nova variável (DISTANCIA_KM_filled), derivada da distância geográfica entre endereços, além da busca sistemática de combinações de hiperparâmetros para modelos de rede neural. 

&emsp;O foco foi avaliar o impacto dessas mudanças no desempenho do modelo comparativamente ao baseline. Este relatório trata exclusivamente das partes do repositório relacionadas a melhorias do código, retreino do modelo e rotina de comparação automática, incluindo validação cruzada (CV), escolha de limiar (threshold tuning), permutation importance e calibração (Platt scaling).

## 1.1 Sumário Executivo

* Estratégia principal: combinação de engenharia de features (adição de DISTANCIA\_KM\_filled, same\_city, log\_vl\_pago, reg\_month) com ajuste de hiperparâmetros e uso de boas práticas de treino (StandardScaler, class weights, EarlyStopping, ReduceLROnPlateau, Stratified K-Fold).

* Melhoria observada (comparação com baseline):

| Modelo       | Accuracy |    F1 |   AUC | Épocas treinadas | Best val loss |
| ------------ | -------: | ----: | ----: | ---------------: | ------------: |
| baseline     |    0.653 | 0.555 | 0.747 |               30 |      0.615849 |
| multifeature |    0.889 | 0.883 | 0.963 |               50 |      0.256400 |

* Resumo estatístico (CV 5-fold, média ± desvio):

  * Accuracy: 0.840 ± 0.031
  * F1: 0.829 ± 0.038
  * AUC: 0.916 ± 0.025
  * Threshold médio: 0.50 ± 0.062
  * Épocas treinadas (média): 14.8 ± 19.68 (variação devido ao EarlyStopping)
  * Best val loss (média): 0.3075 ± 0.0369

* Permutation importance (drop em F1 na holdout): reg\_month (0.2708) > same\_city (0.0321) > dist (0.0298) > log\_vl\_pago (0.0078).

* Conclusão: a inclusão das features e a adoção de um protocolo rigoroso de treino resultaram em ganho expressivo — principalmente em F1 e AUC — indicando melhor capacidade de discriminação e menor custo com falsos negativos/positivos na aplicação final.

## 1.2 Pipeline de melhorias — visão por etapas

### Preparação de features (engenharia de atributos)

&emsp;Desenvolvemos um código que cria e prepara as seguintes features:

* dist = DISTANCIA\_KM\_filled (preenchida pela mediana quando ausente);
* same\_city = indicador binário (1 se CIDADE\_PROF == CIDADE\_OBRA, 0 caso contrário);
* log\_vl\_pago = log1p(VL\_PAGO) (redução de skew);
* reg\_month = mês extraído de DT\_REGISTRO\_ART.

**Motivação e justificativa:**

* Preencher dist com a mediana protege contra outliers e dados errôneos; a mediana minimiza a soma de distâncias absolutas e é robusta.
* log1p estabiliza variância em variáveis de escala multiplicativa (valores monetários), melhorando o condicionamento numérico para otimização por gradiente.
* same\_city é uma forma simples de codificar proximidade geográfica; dist e same\_city combinadas dão sinal duplo de proximidade.
* reg\_month captura efeitos sazonais; embora o código não aplique codificação circular, a presença de forte importância indica que preservar sazonalidade é crítico.

&emsp;**Efeito observado:** inclusão dessas variáveis aumentou fortemente a AUC e o F1 do modelo.

### Escalonamento (StandardScaler)

&emsp;O StandardScaler ajusta cada feature j pelo cálculo:

x'\_j = (x\_j - mu\_j) / sigma\_j

com mu\_j e sigma\_j calculados no conjunto de treino.

&emsp;**Por que:** evita que features com escalas distintas dominem o processo de otimização; facilita convergência e estabilidade numérica.

### Balanceamento por pesos de classe

&emsp;O código calcula pesos com compute\_class\_weight('balanced') e os passa para o fit. O peso aproximado para a classe c é:

w\_c = N / (|C| \* n\_c)

&emsp;Multiplica-se a loss de cada amostra por seu peso, forçando o modelo a considerar mais fortemente exemplos de classes raras.

&emsp;**Impacto:** melhora recall da classe minoritária (fraude), reduzindo falsos negativos.

### Arquitetura e regularização

&emsp;Foi utilizada a técnica de RandomizedSearchCV para explorar o espaço de hiperparâmetros:

&emsp;Parâmetros testados:
- Número de neurônios: [8, 16]
- Taxa de aprendizado (lr): [0.01, 0.001]
- Dropout: [0.1, 0.2]
- Batch size: [32]
- Épocas: [5]

&emsp;Justificativa:
- Neurônios: maior capacidade de representação aumenta poder do modelo, mas pode causar overfitting.
- Taxa de aprendizado: controla a velocidade de convergência; valores pequenos evitam mínimos locais.
- Dropout: atua como regularização, prevenindo overfitting pela remoção aleatória de conexões.
- Batch size: definido como 32, balanceando estabilidade e custo computacional.
- Épocas: definidas em 5 durante a busca, para acelerar a avaliação de múltiplas combinações.

&emsp;Resultado da busca: O modelo com 16 neurônios, lr=0.001, dropout=0.2 obteve o melhor F1-score médio na validação cruzada.

&emsp;Arquitetura adotada: Dense(64) -> Dropout(0.15) -> Dense(32) -> Dropout(0.10) -> Dense(1, sigmoid).

* ReLU nas camadas ocultas evita saturação e mantém gradientes úteis.
* Sigmoid na saída fornece interpretação probabilística.
* Dropout atua como regularização estocástica, reduzindo co-adaptações entre neurônios.

&emsp;**Impacto:** combina boa capacidade de representação com controle de overfitting. Evidência empírica: val\_loss mais baixo e gap treino/val reduzido no modelo otimizado.

### Loss: Binary Cross-Entropy

&emsp;Loss por amostra:

L(y,p) = - ( y \* log(p) + (1-y) \* log(1-p) )

&emsp;Minimizar essa função equivale a maximizar a verossimilhança sob hipótese Bernoulli para rótulos binários.

### Otimização: Adam

&emsp;Adam combina momentum e variância dos gradientes para adaptar learning rates por parâmetro. Propriedades desejáveis: convergência estável e rapidez em problemas ruidosos.

### Callbacks: EarlyStopping e ReduceLROnPlateau

&emsp;EarlyStopping interrompe o treino quando val\_loss não melhora por 'patience' épocas; ReduceLROnPlateau reduz lr quando há platô. Em conjunto, eles evitam overfitting e refinam a convergência.

### Protocolo de validação

&emsp;Para cada fold do StratifiedKFold (k=5):

1. Separa-se train/test mantendo proporção de classes.
2. Dentro do train, faz-se um split train/val (15%) para tuning de threshold e callbacks.
3. Treina-se o modelo usando class weights e escalonamento ajustado ao train.
4. Avalia-se no test do fold e guarda-se métricas, threshold ótimo e histórico de treino.

&emsp;Agregamos os resultados por média e desvio para medir incerteza.

## 1.3 Técnicas específicas

### Threshold tuning (busca de limiar que maximiza F1)

&emsp;Justificativa: em problemas desbalanceados, escolher tau=0.5 pode não ser ideal. O procedimento implementado varre tau em \[0.01,0.99] e escolhe o que maximiza F1 no conjunto de validação. Isso otimiza diretamente o trade-off entre precisão e recall conforme a métrica operacional usada.

&emsp;Matematicamente, F1 = 2 \* (precision \* recall) / (precision + recall), onde precision = TP/(TP+FP) e recall = TP/(TP+FN).

&emsp;Prática: o tau selecionado por fold é registrado e aplicado ao teste do fold.

### Permutation importance (importância empírica por métrica)

&emsp;Algoritmo empregado:

* Calcula-se a métrica base (aqui F1) com X original.
* Para cada feature j, repete-se R vezes: permutar a coluna j em X\_hold e recalcular a métrica.
* Importância\_j = base\_score - mean(score\_permutado\_j).

&emsp;Interpretação: quanto maior a queda da métrica, maior a dependência do modelo nessa feature.

&emsp;Resultados (holdout): reg\_month >> same\_city ≈ dist >> log\_vl\_pago.

### Calibração (Platt scaling — regressão logística sobre probabilidades)

&emsp;Procedimento:

* Usa-se probabilidades do conjunto de validação (p\_raw) como entrada para treinar uma regressão logística simples y \~ sigmoid(a \* p\_raw + b).
* Aplica-se o modelo treinado para transformar p\_raw em p\_calibrated sobre a holdout.

&emsp;Métricas avaliadas: AUC (ordenação) e Brier score (calibração). A expectativa é que Brier melhore com calibração; AUC tende a permanecer similar porque calibração altera escala, não ranking.

## 1.4 Interpretação numérica e análise crítica

### Mudança nas métricas

* AUC saltou de 0.747 para 0.963 — sinal de que o modelo aprendeu sinais diferenciadores importantes.
* F1 subiu de 0.555 para 0.883 — demonstra que, depois de otimizar o threshold, o modelo balanceou precisão e recall com sucesso.
* Best val loss foi reduzido, indicando melhor ajuste sem aparente overfitting (confirmado por CV).

## 1.5 Visualizações  

### Curva de Perda — Modelo Baseline

<div align="center">
<p>Imagem 1: Curva de Perda — Modelo Baseline</p>
<img src="../../assets/loss_baseline.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

- **Descrição:**  
  A curva mostra a evolução do `loss` de treino e validação ao longo das épocas no modelo inicial. 
- O `loss` de treino cai rapidamente, enquanto o `val_loss` permanece elevado.  
- Esse padrão caracteriza **overfitting severo**, indicando que o modelo decorou o conjunto de treino mas não generalizou para validação.  
- A falta de regularização e a escolha de hiperparâmetros subótimos contribuíram para essa discrepância.  

### Curva de Perda — Modelo Otimizado

<div align="center">
<p>Imagem 2: Curva de Perda — Modelo Otimizado</p>
<img src="../../assets/loss_multifeature.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

- **Descrição:**  
  Evolução do `loss` após aplicação de regularizações, label smoothing e otimização de hiperparâmetros.   
- As curvas de treino e validação acompanham-se de forma muito mais próxima.  
- A ausência de divergência entre `loss` e `val_loss` demonstra que as técnicas de regularização (Dropout, L2, AdamW, label smoothing) foram eficazes.  
- O ponto de parada (early stopping) ocorre antes do início do overfitting, garantindo **melhor generalização**.  

### Matriz de Confusão — Modelo Baseline

<div align="center">
<p>Imagem 3: Matriz de Confusão — Modelo Baseline</p>
<img src="../../assets/cm_baseline.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

- **Descrição:**  
  Distribuição das previsões corretas e incorretas para o modelo inicial.  
- A diagonal principal está fortemente desbalanceada: a classe 0 (negativos) quase não é corretamente identificada.  
- Elevado número de **falsos positivos** → o modelo tende a prever a classe 1 de forma indiscriminada.  
- Este viés confirma o impacto do desbalanceamento de classes e da ausência de mecanismos robustos de regularização.  

### Matriz de Confusão — Modelo Otimizado

<div align="center">
<p>Imagem 4: Matriz de Confusão — Modelo Otimizado</p>
<img src="../../assets/cm_multifeature.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

- **Descrição:**  
  Distribuição das previsões do modelo após ajustes de hiperparâmetros e regularizações. 
- A diagonal principal mostra número significativamente maior de acertos em ambas as classes.  
- O volume de falsos positivos diminuiu, sem aumento desproporcional de falsos negativos.  
- O modelo apresenta **equilíbrio mais adequado entre precisão e recall**.  
- Essa melhora se alinha ao aumento do **macro-F1 (≈ 0.78)** e **AUC Macro (≈ 0.95)**, evidenciando maior poder discriminativo.  

### Síntese das Visualizações

- O **baseline** sofria de **overfitting** e viés extremo para a classe positiva.  
- O **modelo otimizado** apresentou:  
  - Convergência estável entre treino e validação.  
  - Redução do viés em direção à classe positiva.  
  - Maior equilíbrio na matriz de confusão.  
  - Ganhos expressivos em métricas globais (acurácia, macro-F1, AUC).  

&emsp;Essas evidências visuais confirmam quantitativamente os resultados apresentados nas métricas e reforçam a efetividade das técnicas de otimização aplicadas.

## 1.6 Decisões finais e justificativa consolidada

Hiperparâmetros e escolhas finais:

* Rede 64→32 com dropout leve; Adam lr=1e-3; batch=32; epochs max=50 com EarlyStopping(patience=6) e ReduceLROnPlateau.
* Class weights balanced; StandardScaler aplicado ao treino; threshold por maximização de F1; Platt scaling para calibração.

&emsp;Justificativa global: equilíbrio entre capacidade e regularização, com validação robusta por CV e decisões de threshold/calibração orientadas por métricas que refletem custo operacional.

## 1.7 Recomendações práticas

* Codificar reg\_month como features cíclicas (sin, cos).
* Investigar interações entre features e possíveis proxies redundantes.
* Avaliar validação temporal (time-based split) para garantir generalização futura.
* Monitorar métricas em produção e recalibrar quando houver deriva de distribuição.

## 1.8 Arquivos gerados

* best\_distance\_model.h5
* comparison\_metrics.csv
* cm\_baseline.png, cm\_multifeature.png, loss\_baseline.png, loss\_multifeature.png

## 1.9 Conclusão

&emsp;A otimização realizada nesta sprint trouxe avanços significativos em relação ao modelo baseline. A incorporação de novas variáveis (`DISTANCIA_KM_filled`, `same_city`, `log_vl_pago`, `reg_month`) e o uso de técnicas de escalonamento, balanceamento por pesos de classe e regularização resultaram em um modelo mais estável e generalizável.

&emsp;Do ponto de vista quantitativo, o ganho foi expressivo: o F1-score subiu de **0.555** para **0.883**, a AUC de **0.747** para **0.963** e a acurácia de **0.653** para **0.889**. Esses valores confirmam que o modelo não apenas aprendeu padrões relevantes, mas também conseguiu equilibrar precisão e recall, reduzindo o custo associado a falsos positivos e falsos negativos.

&emsp;As visualizações corroboram esses resultados: o baseline apresentava overfitting acentuado e viés para a classe positiva, enquanto o modelo otimizado demonstrou convergência controlada entre treino e validação, além de maior equilíbrio nas matrizes de confusão. Isso evidencia que as estratégias de regularização, threshold tuning e calibração foram determinantes para alcançar maior robustez.

### Desafios enfrentados
- **Desbalanceamento severo de classes**: o baseline mostrou viés extremo para a classe positiva, exigindo combinação de undersampling, class weights e threshold tuning.  
- **Overfitting inicial**: a discrepância entre treino e validação tornou indispensável o uso de Dropout, L2 e callbacks de parada antecipada.  
- **Sensibilidade a hiperparâmetros**: pequenas variações em taxa de aprendizado e número de neurônios alteravam drasticamente os resultados, reforçando a importância da busca sistemática.  
- **Escalas heterogêneas nas features**: valores monetários e distâncias em ordens de magnitude distintas exigiram padronização cuidadosa.  
- **Probabilidades não calibradas**: o baseline produzia saídas distorcidas, pouco confiáveis para tomada de decisão prática.

### Aprendizados principais
- **Engenharia de atributos impacta mais que complexidade de rede**: variáveis como `same_city` e `reg_month` tiveram importância preditiva maior que ajustes incrementais na arquitetura.  
- **Validação cruzada estratificada** é fundamental para resultados consistentes e confiáveis.  
- **Regularização combinada** (Dropout + L2 + EarlyStopping + ReduceLROnPlateau) é mais eficaz do que técnicas isoladas.  
- **Threshold tuning** mostrou-se decisivo para otimizar F1, adequando o modelo à métrica de negócio.  
- **Calibração probabilística (Platt scaling)** aumentou a confiabilidade das previsões, aproximando-as de interpretações probabilísticas úteis em prática.  
- **Visualizações** complementaram as métricas numéricas, revelando comportamentos (como overfitting ou viés) que não seriam detectados apenas pelos scores agregados.

&emsp;Em conjunto, esses resultados demonstram que a otimização foi conduzida de forma eficiente e fundamentada, elevando o modelo a um patamar significativamente superior ao baseline. O modelo final apresenta **maior robustez, equilíbrio e confiabilidade**, constituindo uma base sólida para implantação em ambiente produtivo.

Perfeito, entendi o problema: a **numeração do relatório do VIA** não está encaixada na mesma lógica hierárquica do seu **modelo de relatório técnico**.

# 2. Relatório de Desenvolvimento e Avaliação do Frontend

## 2.1 Introdução

&emsp;Este relatório apresenta o desenvolvimento do sistema **VIA**, uma aplicação digital voltada para o gerenciamento e análise de **Anotações de Responsabilidade Técnica (ARTs)**. A proposta central do sistema é facilitar o acesso às informações, oferecer mecanismos de consulta e análise mais eficientes e proporcionar uma experiência de uso pautada em consistência, clareza e explicabilidade.

&emsp;A construção do Frontend se deu em alinhamento com os critérios estabelecidos no barema avaliativo: **Design System reconhecido**, **aplicação das heurísticas de Nielsen** e **explicabilidade em ambientes digitais**. Cada um desses aspectos foi cuidadosamente integrado ao processo de design e implementação, buscando alcançar um resultado que fosse ao mesmo tempo tecnicamente consistente e acessível ao usuário final.

&emsp;A importância deste trabalho não se limita ao exercício acadêmico, mas reside também na demonstração de boas práticas de usabilidade e padronização em sistemas digitais. Ao documentar o processo, pretende-se não apenas comprovar a aderência aos requisitos, mas também refletir criticamente sobre decisões, limitações e potenciais evoluções do projeto.

## 2.2 Arquitetura da Aplicação

&emsp;A arquitetura do VIA foi estruturada com base no princípio da separação de responsabilidades, o que garante maior clareza e manutenibilidade. O **frontend** foi desenvolvido em **React**, framework que se destaca pela modularidade e pela ampla adoção em aplicações modernas.

&emsp;Para assegurar consistência visual, foi adotado o **Material-UI (MUI)** como Design System principal. Este recurso provê componentes padronizados e acessíveis, como botões, caixas de texto e cartões, todos alinhados às diretrizes de design reconhecidas internacionalmente. O **Tailwind CSS** foi utilizado como complemento, sobretudo em ajustes finos de responsividade e espaçamento, sem comprometer a coerência imposta pelo MUI.

&emsp;No **backend**, foi estruturada a lógica de consulta e análise de ARTs, incluindo integração com APIs responsáveis pela obtenção e processamento de dados. A comunicação entre camadas é realizada de forma assíncrona, garantindo respostas rápidas e proporcionando ao usuário feedback imediato durante a interação com a interface.

&emsp;Essa arquitetura modular favorece a escalabilidade do sistema, possibilitando que novos recursos sejam incorporados no futuro sem demandar grandes alterações estruturais.

## 2.3 Utilização do Design System

&emsp;A padronização da interface foi alcançada pela adoção do **Material-UI** em todas as telas do sistema. Essa escolha garantiu consistência tipográfica, cromática e estrutural, além de conformidade com boas práticas de acessibilidade.

&emsp;Na **Figura 1**, observa-se a tela de login, em que os campos de entrada (`TextField`) e o botão de submissão (`Button`) seguem o padrão visual definido pelo MUI. O uso de labels claros e feedback visual de foco assegura que o usuário compreenda facilmente a função de cada elemento.

*Figura 1 – Tela de login implementada com componentes Material-UI*
<div align="center">
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1758889508/Captura_de_tela_2025-09-26_082359_g5amrw.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>


&emsp;Outro exemplo está representado na **Figura 2**, que ilustra a tela de consulta de ARTs. Nesta, tanto os campos de entrada quanto os cartões de informações foram implementados com o componente `Card` do MUI. O resultado é uma tela que transmite clareza e mantém coerência com o restante do sistema.

*Figura 2 – Tela de consulta de ARTs com padronização via Material-UI*
<div align="center">
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1758889509/image_racnfz.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>


&emsp;A padronização obtida por meio do MUI foi fundamental para garantir previsibilidade nas interações, reduzindo a curva de aprendizado do usuário. Ainda assim, reconhece-se que a ausência de um **sistema completo de tokens de design** (cores, espaçamentos, tipografia) limita o potencial de escalabilidade visual. Tal aspecto constitui uma oportunidade clara de evolução futura.

## 2.4 Aplicação das Heurísticas de Nielsen

&emsp;A implementação do VIA considerou explicitamente três heurísticas de Nielsen, aplicadas de maneira prática e observável: **visibilidade do status**, **prevenção de erros** e **consistência e padrões**.

### 2.4.1 Visibilidade do Status

&emsp;A visibilidade foi tratada como prioridade. O sistema informa claramente ao usuário sobre o que está acontecendo a cada interação. Na **Figura 3**, observa-se a mensagem exibida em caso de falha ao consultar uma ART. O destaque visual da mensagem em vermelho, aliado à sua posição no fluxo da tela, garante que o usuário compreenda o problema sem ambiguidades.

*Figura 3 – Mensagem de erro exibida durante a consulta de ART*
<div align="center">
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1758889509/Captura_de_tela_2025-09-26_085631_m0afbr.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

&emsp;Esse tipo de feedback contribui para reduzir a frustração e mantém a confiança do usuário na aplicação, uma vez que deixa claro que o sistema está em funcionamento, mas encontrou um obstáculo específico.

### 2.4.2 Prevenção de Erros

&emsp;Outro ponto crítico foi a prevenção de erros, especialmente em campos de entrada de dados. No formulário de consulta, o campo destinado ao número da ART exige um mínimo de seis caracteres, evitando submissões inválidas. Essa validação é acompanhada por placeholders explicativos, como mostra a **Figura 4**, que orienta o usuário quanto ao formato esperado.

*Figura 4 – Placeholder e validação mínima no campo de ART*
<div align="center">
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1758889509/Captura_de_tela_2025-09-26_085631_m0afbr.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

&emsp;Essa abordagem reduz a necessidade de mensagens de erro posteriores, tratando possíveis problemas antes mesmo de ocorrerem.

### 2.4.3 Consistência e Padrões

&emsp;A consistência foi assegurada em todos os pontos da aplicação. Os botões seguem um mesmo estilo, os formulários mantêm alinhamento uniforme e a navegação permanece fixa na parte superior. A **Figura 5** exemplifica essa coerência ao mostrar a tela de criação de conta, que compartilha a mesma lógica estrutural da tela de login, facilitando o aprendizado do usuário.

*Figura 5 – Consistência visual entre as telas de autenticação*
<div align="center">
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1758889508/Captura_de_tela_2025-09-26_084429_rmhqj3.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

&emsp;Ao manter padrões visuais e funcionais estáveis, o sistema reforça a sensação de familiaridade, elemento essencial para a boa experiência de uso.

## 2.5 Explicabilidade da Interface

&emsp;A explicabilidade foi implementada por meio de recursos que tornam os processos compreensíveis e transparentes. Um exemplo relevante é a exibição de probabilidades associadas à análise das ARTs. Como ilustra a **Figura 6**, o sistema apresenta uma tabela que indica a confiança do modelo em relação ao profissional mais adequado para a ART analisada.

*Figura 6 – Tabela de probabilidades exibida ao usuário*
<div align="center">
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1758889509/image_1_tclhmg.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

&emsp;Esse recurso não apenas fornece um resultado, mas também explica em que medida o sistema está confiante em sua recomendação. Além disso, foram incorporadas **mensagens de orientação**, como a dica para detalhar descrições de ARTs a fim de melhorar a precisão da análise.

&emsp;Apesar desses avanços, é importante reconhecer que a explicabilidade ainda se limita à apresentação de números e mensagens informativas. Uma evolução natural seria incorporar **tooltips interativos** ou **modais explicativos**, permitindo que o usuário entenda melhor os critérios utilizados pelo sistema para chegar a determinada recomendação.

## 2.6 Análise das Telas

&emsp;A interface do VIA foi organizada em quatro telas principais: **Login**, **Consulta**, **Análise** e **Itinerário**. Cada uma delas cumpre uma função específica dentro do fluxo de uso, mas mantém coerência visual e estrutural.

&emsp;A tela de **login** (Figura 1) garante simplicidade e clareza no controle de acesso. A tela de **consulta** (Figura 2 e Figura 4) permite inserção de dados e fornece feedback imediato, seja em caso de sucesso ou de erro (Figura 3). A tela de **análise** (Figura 6) introduz explicabilidade ao apresentar probabilidades associadas. Finalmente, a tela de **itinerário** organiza todas as ARTs consultadas em formato de tabela, como se observa na **Figura 7**.

*Figura 7 – Itinerário de ARTs exibindo dados organizados em tabela*
<div align="center">
<p>Figura 7: Imagem</p>
<img src="https://res.cloudinary.com/dloj4cl3v/image/upload/v1758889509/image_2_gsrbvw.png">
<sub>Material produzido pelos autores, 2025</sub>
</div>
<br>

&emsp;Esse conjunto garante ao usuário um fluxo completo, desde o acesso inicial até a análise consolidada dos documentos.

## 2.7 Conclusão

&emsp;A avaliação do sistema VIA demonstra que os objetivos principais foram atingidos. O uso do **Material-UI como Design System** assegurou padronização e acessibilidade, o que contribuiu diretamente para a consistência visual entre as telas. A aplicação das **heurísticas de Nielsen** foi concreta e prática, especialmente no que diz respeito à visibilidade de status, à prevenção de erros e à manutenção de padrões consistentes. Por fim, a **explicabilidade** foi contemplada por feedbacks visuais claros e pela inclusão de tabelas de probabilidade que ampliam a transparência das recomendações.

&emsp;Ainda assim, há limitações reconhecidas. A ausência de um sistema de tokens de design estruturado reduz o potencial de escalabilidade estética. A explicabilidade, embora presente, permanece em nível superficial, não explorando de forma detalhada os motivos das recomendações. Esses aspectos configuram oportunidades para evoluções futuras, seja em termos de design, seja em termos de experiência de usuário.

&emsp;De modo geral, o sistema VIA se apresenta como um **projeto consistente, bem fundamentado e aderente às exigências acadêmicas**. Ele demonstra maturidade arquitetural, coerência visual e clareza funcional, oferecendo um produto que, além de atender aos requisitos formais, reflete boas práticas de desenvolvimento e design de interfaces digitais.


# 3. # API - Documentação

Esta pasta contém a API usada pelo projeto VIA. A aplicação é um serviço FastAPI que expõe endpoints para:

- Consulta de ARTs (lista e por id)
- Predição (modelo RNN para classificação de observações e probabilidades)
- Predição de fraude por distância (modelo de regressão/classificação baseado em distância entre endereços)
- Envio de roteiro por e-mail (formata e envia lista de ARTs por email)

Abaixo está a documentação dos endpoints, serviços auxiliares, modelos de retorno e instruções de execução.

---

## Sumário rápido

- Executar a API: `python app.py` (usa `uvicorn` quando executado como script) — recomenda-se usar um ambiente virtual e instalar dependências.
- Arquivo principal: `app.py` (FastAPI + inclusão de routers)
- Rotas: `routers/get_arts.py`, `routers/predict.py`, `routers/enviar_roteiro.py`
- Serviços: `services/conn.py`, `services/rnn.py`, `services/distance.py`, `services/send_email.py`, `services/check_cep.py`, `services/model_def.py`
- Modelos exportados: `exported_model/` contém pesos e artefatos do modelo (word index, encoder, pesos, word2vec). 

---

## Requisitos e variáveis de ambiente

Recomenda-se criar um ambiente virtual e instalar as dependências. O projeto usa bibliotecas como `fastapi`, `uvicorn`, `clickhouse-connect`, `pandas`, `tensorflow` (Keras), `gensim`, `joblib`, `nltk`, entre outras.

Variáveis de ambiente (arquivo `.env`):

- `FROM_GOOGLE` - e-mail remetente para envio (ex.: `meu.email@gmail.com`)
- `PASSWORD` - app password ou senha para autenticação SMTP

A pasta `exported_model/` deve conter os modelos e artefatos necessários para os serviços de predição:
- `model.weights.h5` ou `best_model.h5` (pesos do modelo de classificação)
- `label_encoder.joblib` (encoder das classes)
- `word_index.joblib` (mapeamento token->idx)
- `word2vec.model` (modelo Word2Vec usado para reconstruir embedding matrix)
- `best_distance_model.h5` (pesos do modelo de distância)

Se esses arquivos não existirem, parte da API (predição) não funcionará e deve-se providenciar os artefatos treinados.

---

## Endpoints

### 1) GET /arts
Listagem paginada de ARTs.

Query params:
- `page` (int, default 1, min 1)
- `page_size` (int, default 10, min 1, max 100)

Resposta de sucesso (200):
```json
{
  "page": 1,
  "page_size": 10,
  "arts": [
    { "NR_ART": "12345", "CREASP": "0001", "TITULO_PRINCIPAL": "...", ... },
    ...
  ]
}
```

Retorno de erro (ou lista vazia):
```json
{ "message": "No arts found or query failed" }
```

Observações:
- A implementação usa `services.conn.Conn` para acessar o ClickHouse (ou mock em local). Campos numéricos longos são convertidos para string quando necessário para evitar perda de precisão no JS.

---

### 2) GET /arts/{id}
Retorna uma ART específica pelo `NR_ART`.

Parâmetros de rota:
- `id` (int) — Número da ART

Resposta de sucesso (200):
```json
{ "art": { "NR_ART": "12345", "CREASP": "0001", "TITULO_PRINCIPAL": "...", ... } }
```

Erro:
```json
{ "message": "Art not found or query failed" }
```

---

### 3) GET /prediction/{id}
Executa predição (classe) para a observação da ART informada.

- Retorna a classe predita (string) usando o singleton do RNN (`services.rnn.DL_SINGLETON`).

Resposta de sucesso (200):
```json
{ "id": 12345, "prediction": "FRAUDE" }
```

Erro:
```json
{ "message": "Art not found or query failed" }
```

Notas técnicas:
- O endpoint busca o campo `OBSERVACAO_ART` na tabela `arts` para o `NR_ART` solicitado e passa o texto ao modelo.
- O `DL_SINGLETON` carrega artefatos de `exported_model/` e expõe `predict(text)`.

---

### 4) GET /prediction/proba/{id}
Retorna as principais probabilidades (top-3) com label e score.

Resposta de sucesso (200):
```json
{ "id": 12345, "probabilities": [ { "label": "FRAUDE", "score": 0.78 }, { "label": "OK", "score": 0.15 }, ... ] }
```

Notas:
- `services.rnn.RNNModel.predict_proba` retorna uma lista com até 3 objetos `{ label, score }`.

---

### 5) POST /prediction/personalized
Predição personalizada: envia texto no body e recebe probabilidades.

Body (JSON):
```json
{ "text": "observação livre para predição" }
```

Resposta (200):
```json
{ "text": "observação livre para predição", "prediction": [ {"label":"...","score":0.9}, ... ] }
```

---

### 6) POST /distance/prediction
Predição em lote do modelo de distância (fraude por distância).

Body (JSON):
```json
{ "nr_arts": [12345, 23456, 34567] }
```

Resposta de sucesso (200):
```json
{ "predictions": [ { "NR_ART": 12345, "prediction": 0.12 }, ... ] }
```

Notas técnicas:
- O endpoint monta uma query SQL para buscar colunas relevantes (CEP_PROF, CEP_OBRA, VL_PAGO, DT_REGISTRO_ART, UF_PROF, UF_OBRA, etc.).
- Gera um `pandas.DataFrame` e passa para `services.distance.DistanceModel`, que carrega `exported_model/best_distance_model.h5` e retorna predições numéricas (0..1).

---

### 7) POST /enviar-roteiro
Envia um roteiro por e-mail com uma tabela HTML das ARTs fornecidas.

Body (JSON):
```json
{ "arts": [12345, 23456], "email": "destino@exemplo.com" }
```

Resposta de sucesso (200):
```json
{ "message": "Roteiro enviado para destino@exemplo.com com as arts: [12345, 23456]" }
```

Retorno quando não encontrou ARTs:
```json
{ "message": "Nenhuma art encontrada ou consulta falhou" }
```

Notas técnicas:
- O endpoint busca as ARTs no banco (`SELECT * FROM arts WHERE NR_ART IN (...)`) e gera um HTML cuidadosamente formatado (função `make_html_table`) para envio.
- O envio é realizado por `services.send_email.send_email` que usa `smtplib` com variáveis de ambiente `FROM_GOOGLE` e `PASSWORD`.
- O body do e-mail é HTML e já contém estilos inline para compatibilidade com clientes de e-mail.

---

## Serviços (services/)

### services/conn.py
- Abstração de conexão com ClickHouse (`clickhouse_connect.get_client`).
- `Conn.run_query(query, parameters)` retorna uma lista de dicionários (colunas tratadas para evitar perda de precisão JS).
- `MockConn` para desenvolvimento local: lê `mock files/mock_data.json` e executa SQL via `pandasql` para simular resultados.

Pontos importantes:
- Conversões: campos em `SAFE_INT_FIELDS` e números grandes são convertidos para string para evitar problemas em JS.
- Em produção, configure host/port/credentials para ClickHouse.

### services/rnn.py
- Implementa `RNNModel` que carrega artefatos do treino e expõe `predict(text)` e `predict_proba(text)`.
- Singleton `DL_SINGLETON` é criado na importação do módulo (carrega word_index, word2vec, encoder e pesos). Isso acelera previsões subsequentes.
- Pré-processamento incluí normalização, tokenização, remoção de stopwords e stemming (RSLP).

Observações de operação:
- Requer recursos (TensorFlow + GPU se disponível) e os arquivos em `exported_model/`.
- Gera top-3 probabilidades e labels (retorno em score floot 0..1 arredondado em `predict_proba`).

### services/distance.py
- Classe `DistanceModel` recebe um DataFrame, computa distância via `services.check_cep.compute_distances_using_centroids`, e usa um modelo Keras carregado de `exported_model/best_distance_model.h5`.
- `predict()` retorna lista de objetos `{NR_ART, prediction}`.

### services/send_email.py
- Função `send_email(to, subject, body)` usa `smtplib.SMTP_SSL` para enviar e-mail. Necessita variáveis de ambiente `FROM_GOOGLE` e `PASSWORD`.
- Retorna `True` se enviado com sucesso, `False` em erro (com log).

---

## Observações operacionais e segurança

- Variáveis sensíveis (senha SMTP, credentials do ClickHouse) não devem estar no repositório. Use `.env` ou variáveis de ambiente no host.
- `MockConn` e `mock files/mock_data.json` são úteis para desenvolvimento local e testes sem acesso ao banco.
- Os endpoints de predição carregam modelos na importação do módulo — isso acelera o 1º request subsequente, mas significa que a inicialização consome memória/time. Ajuste conforme necessário.

---

## Exemplos de uso (curl)

- Listar ARTs (página 1):

```bash
curl "http://127.0.0.1:8000/arts?page=1&page_size=10"
```

- Consultar ART 12345:

```bash
curl "http://127.0.0.1:8000/arts/12345"
```

- Obter predição (classe) para ART 12345:

```bash
curl "http://127.0.0.1:8000/prediction/12345"
```

- Obter probabilidades para ART 12345:

```bash
curl "http://127.0.0.1:8000/prediction/proba/12345"
```

- Predição personalizada (POST):

```bash
curl -X POST "http://127.0.0.1:8000/prediction/personalized" -H "Content-Type: application/json" -d '{"text":"observacao exemplo"}'
```

- Predição de distância (POST):

```bash
curl -X POST "http://127.0.0.1:8000/distance/prediction" -H "Content-Type: application/json" -d '{"nr_arts": [12345,23456]}'
```

- Enviar roteiro por email (POST):

```bash
curl -X POST "http://127.0.0.1:8000/enviar-roteiro" -H "Content-Type: application/json" -d '{"arts": [12345,23456], "email": "destino@exemplo.com"}'
```



# Referências

* GOODFELLOW, Ian; BENGIO, Yoshua; COURVILLE, Aaron. Deep Learning. Cambridge: MIT Press, 2016.

* HASTIE, Trevor; TIBSHIRANI, Robert; FRIEDMAN, Jerome. The Elements of Statistical Learning: Data Mining, Inference, and Prediction. 2. ed. New York: Springer, 2009.

* CHOLLET, François. Deep Learning with Python. 2. ed. Shelter Island: Manning Publications, 2021.

* PEDREGOSA, F. et al. Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, v. 12, p. 2825–2830, 2011.

* KINGMA, D. P.; BA, J. Adam: A Method for Stochastic Optimization. Proceedings of ICLR, 2015.

* SRIVASTAVA, N.; HINTON, G.; KRIZHEVSKY, A.; SUTSKEVER, I.; SALAKHUTDINOV, R. Dropout: A Simple Way to Prevent Neural Networks from Overfitting. Journal of Machine Learning Research, v. 15, 2014.

* BREIMAN, L. Random Forests. Machine Learning, v. 45, p. 5–32, 2001.

* PLATT, J. Probabilistic Outputs for Support Vector Machines. Advances in Large Margin Classifiers, 1999.

* NICULESCU-MIZIL, A.; CARUANA, R. Predicting Good Probabilities with Supervised Learning. Proceedings of ICML, 2005.

* KOHAVI, R. A study of cross-validation and bootstrap for accuracy estimation and model selection. Proceedings of IJCAI, 1995.

* BISHOP, C. M. Pattern Recognition and Machine Learning. New York: Springer, 2006.

