# 🏗️ Projeto CREA-SP – Modelo Preditivo de Fiscalização de ARTs  

## Grupo VIA - Verificação Inteligente de ARTs

&emsp;Este repositório contém a documentação, análises e entregas do projeto realizado em parceria com o **CREA-SP** (Conselho Regional de Engenharia e Agronomia de São Paulo). O objetivo central é desenvolver uma solução baseada em inteligência artificial capaz de identificar inconformidades e possíveis fraudes na emissão de **Anotações de Responsabilidade Técnica (ARTs)**, apoiando o processo de fiscalização e tornando-o mais eficiente e proativo.  

## 👥 integrantes

| Nome                         | LinkedIn                                                                                                                   |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Kaylane Vasconcelos          | [https://www.linkedin.com/in/kaylanevasconcelos](https://www.linkedin.com/in/kaylanevasconcelos)  |
| Lucas Galvão                 | [https://www.linkedin.com/in/lucas-galv%C3%A3o](https://www.linkedin.com/in/lucas-galv%C3%A3o)                             |
| Pedro Henrique Oliveira Lima | [https://www.linkedin.com/in/pedrohenrique-oliveira-lima](https://www.linkedin.com/in/pedrohenrique-oliveira-lima)         |
| Daniel A. Mendez             | [https://www.linkedin.com/in/daniel-a-mendez-571217251](https://www.linkedin.com/in/daniel-a-mendez-571217251)             |
| Erik Batista da Silva        | [https://www.linkedin.com/in/erik-batista-da-silva-455612215](https://www.linkedin.com/in/erik-batista-da-silva-455612215) |
| Stefano Parente              | [https://www.linkedin.com/in/stefano-parente](https://www.linkedin.com/in/stefano-parente)                                 |


## 📁 Estrutura do Repositório

```bash
├── assets/ # Imagens e gráficos utilizados nas documentações
│
├── document/
│   ├── apresentacao/ # Slides e materiais visuais de todas as sprints
│   │
│   ├── outros/ # Documentação por Sprint do projeto
│   │    ├── sprint 1/
│   │    ├── sprint 2/
│   │    ├── sprint 3/
│   │    ├── sprint 4/
│   │    └── sprint 5/
│   │
│   └── docs_final.md # Documentação Geral do Projeto
│
├── src/ # Código do Projeto
│   ├── API/
│   ├── Extracao/
│   ├── frontend/
│   ├── Hiperparametros/
│   ├── Notebooks/
│   ├── Sprint 4/
│   ├── Teste/
│   └── Tratamento/
│
└── README.md
```

Com modelo disponível em src/API/exported_model

## 🧠 Sobre o Projeto  

&emsp;O projeto busca estruturar e processar os dados históricos do CREA-SP, incluindo bases tabulares de ARTs emitidas e documentos administrativos de investigações passadas, para treinar um modelo preditivo com técnicas de **deep learning** e **NLP**.  

&emsp;A entrega final contempla não apenas o modelo, mas também uma **interface funcional** onde auditores poderão carregar ou preencher informações de uma ART e receber uma análise de probabilidade de irregularidade. Além disso, a solução prevê explicabilidade mínima dos resultados, permitindo identificar fatores que influenciaram a decisão do modelo.  

## 🚀 Objetivos  

- Organizar e estruturar os dados históricos e documentais do CREA-SP;  
- Construir um modelo preditivo capaz de identificar fraudes e inconformidades em ARTs;  
- Apoiar a tomada de decisão de fiscais e auditores por meio de análises baseadas em dados;  
- Desenvolver uma interface funcional para simulação e apoio à triagem de casos suspeitos;  
- Garantir interpretabilidade mínima do modelo, oferecendo transparência na análise.  

## 🗃 Histórico de lançamentos
* 0.5.0 - 09/10/2025
    * Quinta entrega:
      - Disponibilização do Modelo
      - Front-end (versão final)
      - Documentação Final
      - Apresentação Final
* 0.4.0 - 26/09/2025
    * Quarta entrega:
      - Otimização de Modelo
      - Front-end Funcional
      - Análise Financeira do Projeto
* 0.3.0 - 12/09/2025
    * Terceira entrega:
      - Avaliação das Métricas
      - Protótipo de Alta Fidelidade
      - Análise PESTEL e Business Model Canvas
* 0.2.0 - 29/08/2025
    * Segunda entrega:
      - Modelo de Rede Neural
      - User Stories (Privacy by Design)
* 0.1.0 - 15/08/2025
    * Primeira entrega:
       - Canvas Proposta de Valor e Matriz de Risco
       - Análise e Preparação de Dados
       - Personas e Antipersonas


## 🛠️ Tecnologias Utilizadas  

- Python (Pandas, NumPy, Scikit-Learn, TensorFlow/PyTorch)  
- Técnicas de NLP e OCR para extração de dados não estruturados  
- SHAP/LIME para interpretabilidade de modelos  
- Streamlit (ou similar) para desenvolvimento da interface  
- Ferramentas de versionamento e documentação de código  

## 📈 Resultados Esperados  

- Detecção automatizada de fraudes e inconformidades em ARTs;  
- Redução da dependência de denúncias externas e processos manuais;  
- Maior eficiência e assertividade na priorização de casos para fiscalização;  
- Disponibilização de uma interface prática para auditores e fiscais;  
- Criação de uma base de dados estruturada para futuras evoluções do sistema.
- 
---

## 🚀 Como Executar o Sistema VIA

### 📋 Pré-requisitos

Antes de executar o sistema, certifique-se de ter instalado:

- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **Node.js 18+** - [Download Node.js](https://nodejs.org/)
- **Git** - [Download Git](https://git-scm.com/)
- **PostgreSQL** (opcional, para banco de dados) - [Download PostgreSQL](https://www.postgresql.org/)

### 📂 1. Clonando o Repositório

```bash
git clone https://github.com/Inteli-College/2025-2A-T10-SI11-G02.git
cd 2025-2A-T10-SI11-G02
```

### 🔧 2. Configurando o Backend (API)

#### 2.1 Navegue para a pasta da API
```bash
cd src/API
```

#### 2.2 Crie um ambiente virtual Python
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### 2.3 Instale as dependências
```bash
pip install -r requirements.txt
```

#### 2.4 Configure as variáveis de ambiente
Crie um arquivo `.env` na pasta `src/API` com as seguintes configurações:

```env
# Configurações do Banco de Dados
DATABASE_URL=postgresql://usuario:senha@localhost:5432/via_db

# Configurações da API
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True

# Configurações de Timeout
KEEP_ALIVE_TIMEOUT=300
GRACEFUL_TIMEOUT=30
BATCH_PROCESSING_TIMEOUT=1800

# Configurações de Limites
MAX_REQUESTS=1000
MAX_CONCURRENCY=100
MAX_FILE_SIZE=104857600  # 100MB
```

#### 2.5 Execute a API
```bash
python app.py
```

A API estará disponível em: `http://localhost:8000`

**Endpoints principais:**
- `GET /health` - Verificação de saúde da API
- `POST /prediction/personalized` - Predição personalizada
- `POST /distance/prediction` - Predição por distância
- `GET /arts` - Consulta de ARTs
- `POST /batch/upload` - Upload em lote

### 🎨 3. Configurando o Frontend

#### 3.1 Navegue para a pasta do frontend
```bash
cd ../frontend
```

#### 3.2 Instale as dependências
```bash
# Usando npm
npm install

# Ou usando bun (mais rápido)
bun install
```

#### 3.3 Configure as variáveis de ambiente
Crie um arquivo `.env.local` na pasta `src/frontend` com:

```env
VITE_API_BASE_URL=http://localhost:8000
VITE_APP_TITLE=VIA - Sistema de Análise de ARTs
VITE_BATCH_TIMEOUT=1800000  # 30 minutos em ms
```

#### 3.4 Execute o frontend
```bash
# Usando npm
npm run dev

# Ou usando bun
bun dev
```

O frontend estará disponível em: `http://localhost:5173`

### 🔄 4. Executando o Sistema Completo

Para executar ambos os serviços simultaneamente, você pode usar dois terminais:

**Terminal 1 - Backend:**
```bash
cd src/API
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd src/frontend
npm run dev
```

### 📊 5. Funcionalidades Disponíveis

#### 🔍 **Análise Individual**
- Acesse `http://localhost:5173/consulta-art`
- Insira o número da ART ou preencha os dados manualmente
- Visualize a análise de risco de fraude

#### 📁 **Análise em Lote**
- Acesse `http://localhost:5173/analise-lote`
- Faça upload de um arquivo CSV com ARTs
- Acompanhe o progresso da análise
- Baixe os resultados

#### 🗺️ **Criação de Itinerário**
- Acesse `http://localhost:5173/itinerario`
- Pesquise e selecione ARTs para fiscalização
- Visualize métricas de risco integradas
- Gere roteiros de fiscalização

### 🐛 6. Resolução de Problemas

#### **Problema: Erro de conexão com banco de dados**
```bash
# Verifique se o PostgreSQL está rodando
pg_ctl status

# Verifique as credenciais no arquivo .env
cat src/API/.env
```

#### **Problema: Porta em uso**
```bash
# Para API (porta 8000)
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Para Frontend (porta 5173)
netstat -ano | findstr :5173
taskkill /PID <PID> /F
```

#### **Problema: Dependências não instaladas**
```bash
# Backend
cd src/API
pip install --upgrade pip
pip install -r requirements.txt

# Frontend
cd src/frontend
rm -rf node_modules package-lock.json
npm install
```

#### **Problema: Timeout em uploads grandes**
- Arquivos > 1000 linhas são processados de forma assíncrona
- Aguarde na página de resultados ou consulte o endpoint `/batch/status/{job_id}`
- Verifique os logs da API para monitoramento

### 📝 7. Logs e Monitoramento

#### **Logs da API**
```bash
# Visualizar logs em tempo real
tail -f src/API/logs/api.log
```

#### **Logs do Frontend**
- Abra o console do navegador (F12)
- Verifique a aba Console para erros JavaScript
- Monitore a aba Network para requisições HTTP

## 📋 Licença/License

<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.com/Inteli-College">Modelo Preditivo de Fiscalização de ARTs</a> by <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://github.com/InteliProjects">Inteli</a>, <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://github.com/Inteli-College/2025-2A-T10-SI11-G02">VIA</a>: - <a href="https://www.linkedin.com/in/kaylanevasconcelos/">Kaylane Vasconcelos</a>, <a href="https://www.linkedin.com/in/lucas-galvão/">Lucas Galvão</a>, <a href="https://www.linkedin.com/in/pedrohenrique-oliveira-lima/">Pedro Henrique Oliveira Lima</a>, <a href="https://www.linkedin.com/in/daniel-a-mendez-571217251/">Daniel A. Mendez</a>, <a href="https://www.linkedin.com/in/erik-batista-da-silva-455612215/">Erik Batista da Silva</a> e <a href="https://www.linkedin.com/in/stefano-parente/">Stefano Parente</a>
is licensed under <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International <img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"></a></p>

## 🎓 Referências

- Disponível em: [docs_final.md](document\docs_final.md)
