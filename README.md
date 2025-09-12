# SOS Sênior - Landing Page

Uma landing page moderna e responsiva para o negócio SOS Sênior, com formulário de contato integrado e backend FastAPI.

## Características

- **Design Moderno**: Interface limpa e profissional com gradientes e animações
- **Mobile-First**: Totalmente responsivo para dispositivos móveis
- **Formulário Completo**: Baseado na pesquisa do plano de negócios com save parcial
- **Backend FastAPI**: API RESTful moderna e performática
- **Banco SQLite**: Armazenamento de dados dos formulários
- **Validação**: Campos obrigatórios e validação de email com Pydantic
- **WhatsApp**: Campo opcional com formatação automática
- **Azure Ready**: Preparado para deployment em Azure Web App
- **Containerizado**: Docker configurado para produção

## Estrutura do Projeto

```
sossenior/
├── src/
│   ├── models/          # Modelos do banco de dados (SQLAlchemy)
│   │   ├── user.py      # Modelo de usuário (template)
│   │   └── contact.py   # Modelo para formulários de contato
│   ├── routes/          # Rotas legacy (não utilizadas)
│   ├── static/          # Arquivos estáticos
│   │   └── index.html   # Landing page principal
│   ├── assets/          # Recursos da aplicação
│   │   └── icon.png     # Ícone da aplicação
│   ├── database/        # Banco de dados SQLite
│   ├── config.py        # Configurações da aplicação
│   ├── database.py      # Setup do banco de dados
│   └── main.py          # Aplicação FastAPI principal
├── requirements.txt     # Dependências Python
├── Dockerfile          # Container configuration para produção
├── startup.sh          # Script de inicialização para Azure
├── generate_keys.py    # Gerador de chaves de segurança
├── .env.example        # Template de variáveis de ambiente
├── AZURE_ENV_VARIABLES.md  # Guia de variáveis do Azure
├── DEPLOYMENT_SUMMARY.md   # Resumo do deployment
└── run_server.py       # Script para executar o servidor localmente
```

## Instalação e Configuração

### 1. Pré-requisitos
- Python 3.11+
- pip
- Docker (opcional, para containerização)

### 2. Configuração do Ambiente

```bash
# Ativar ambiente conda (recomendado)
conda activate sos

# OU criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Instalar dependências
pip install -r requirements.txt
```

### 3. Configuração de Ambiente

```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Gerar chaves de segurança
python generate_keys.py

# Editar .env com as chaves geradas
```

### 4. Executar a Aplicação

```bash
# Desenvolvimento local
python run_server.py

# OU usando uvicorn diretamente
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

A aplicação estará disponível em: `http://localhost:8000`

## Funcionalidades

### Landing Page
- **Hero Section**: Apresentação da empresa com call-to-action
- **Serviços**: 6 categorias principais de serviços oferecidos
- **Planos**: 3 opções de planos (sem preços, conforme solicitado)
- **Formulário**: Pesquisa completa baseada no plano de negócios

### Formulário de Contato
- **Save Parcial**: Formulário pode ser salvo em etapas
- **Session Tracking**: Rastreamento por session_id
- **Validação Robusta**: Pydantic para validação de dados
- **Campos Flexíveis**: Campos obrigatórios e opcionais bem definidos
- **API Moderna**: Endpoints RESTful com FastAPI

### API Endpoints

#### GET /
Página principal da aplicação.

#### GET /health
Endpoint de health check para monitoramento.

#### POST /api/contact
Submete um formulário de contato completo.

#### POST /api/contact/partial
Salva formulário parcialmente com session_id.

#### GET /api/contact/partial/{session_id}
Recupera dados parciais salvos por session_id.

#### GET /api/contact
Lista todas as submissões (para administração).

#### GET /api/contact/{submission_id}
Obtém submissão específica por ID.

#### GET /api/contact/stats
Estatísticas básicas das submissões.

**Exemplo de payload (formulário completo):**
```json
{
  "respondent_type": "familiar",
  "age_range": "30-45",
  "income_range": "6001-10000",
  "difficult_tasks": ["pagamento_contas", "gov_inss"],
  "would_use_service": "sim",
  "preferred_access": "presencial",
  "email": "exemplo@email.com",
  "whatsapp": "(11) 99999-9999",
  "additional_suggestions": "Sugestões adicionais..."
}
}
```

## Banco de Dados

O banco SQLite é criado automaticamente na primeira execução. A tabela `contact_submissions` armazena:

- **Dados demográficos**: tipo, idade, renda
- **Dificuldades enfrentadas**: JSON array de tarefas
- **Rankings de prioridades**: para diferentes categorias de serviços
- **Interesse no serviço**: sim/talvez/não
- **Preferências de atendimento**: presencial/online/indiferente
- **Informações de contato**: email, WhatsApp
- **Sistema de sessões**: para saves parciais com session_id
- **Timestamps**: created_at e updated_at automáticos

### Estrutura da Tabela
- `id`: Primary key
- `session_id`: Para tracking de sessões
- `current_step`: Etapa atual do formulário
- `is_complete`: Flag de formulário completo
- Demais campos conforme o modelo Pydantic

## Deployment

### 🚀 Azure Web App (Produção)

A aplicação está pronta para deployment no Azure Web App:

```bash
# 1. Gerar chaves de segurança
python generate_keys.py

# 2. Configurar variáveis de ambiente no Azure
# Ver: AZURE_ENV_VARIABLES.md

# 3. Deploy via Container (recomendado)
docker build -t sossenior .
az acr build --registry <your-registry> --image sossenior:latest .

# 4. OU deploy direto do código fonte
# Azure detectará automaticamente requirements.txt
```

**Variáveis essenciais para Azure:**
- `DEBUG=false`
- `SECRET_KEY=<chave-gerada>`
- `JWT_SECRET_KEY=<chave-gerada>`
- `CORS_ORIGINS=https://your-app.azurewebsites.net`
- `DATABASE_URL=sqlite:///./database/app.db`

### 🐳 Docker

```bash
# Build da imagem
docker build -t sossenior .

# Executar localmente
docker run -p 8000:8000 \
  -e DEBUG=false \
  -e SECRET_KEY=your-secret \
  sossenior
```

### 📚 Documentação de Deploy
- `AZURE_ENV_VARIABLES.md`: Guia completo de variáveis de ambiente
- `DEPLOYMENT_SUMMARY.md`: Resumo de arquivos e configurações
- `AZURE_DEPLOYMENT.md`: Instruções detalhadas de deployment

## Personalização

### Cores e Estilo
As cores principais podem ser alteradas no CSS do `index.html`:
- Azul principal: `#3498db`
- Azul escuro: `#2c3e50`
- Laranja: `#f39c12`
- Gradientes personalizados

### Configuração
- **Environment Variables**: Todas as configurações via `.env` ou Azure App Settings
- **CORS**: Configuração flexível para múltiplos domínios
- **Database**: SQLite para desenvolvimento, PostgreSQL recomendado para produção

## Tecnologias Utilizadas

- **Backend**: FastAPI 0.104.1
- **Database**: SQLAlchemy 2.0.23 + SQLite
- **Validation**: Pydantic 2.5.0
- **Server**: Uvicorn + Gunicorn (produção)
- **Container**: Docker com Python 3.11-slim
- **Deploy**: Azure Web App ready

## Suporte

Para dúvidas ou suporte técnico:
- Consulte a [documentação do FastAPI](https://fastapi.tiangolo.com/)
- Veja os arquivos de deployment na pasta raiz
- Entre em contato com o desenvolvedor

## Licença

Este projeto foi desenvolvido especificamente para SOS Sênior.

---

## 📋 Quick Start Checklist

- [ ] Ativar ambiente conda: `conda activate sos`
- [ ] Instalar dependências: `pip install -r requirements.txt`
- [ ] Gerar chaves: `python generate_keys.py`
- [ ] Configurar `.env` com as chaves geradas
- [ ] Executar localmente: `python run_server.py`
- [ ] Testar em: `http://localhost:8000`
- [ ] Para Azure: configurar variáveis em `AZURE_ENV_VARIABLES.md`

