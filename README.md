# SOS Sênior - Landing Page

Uma landing page moderna e responsiva para o negócio SOS Sênior, com formulário de contato integrado e backend Flask.

## Características

- **Design Moderno**: Interface limpa e profissional com gradientes e animações
- **Mobile-First**: Totalmente responsivo para dispositivos móveis
- **Formulário Completo**: Baseado na pesquisa do plano de negócios
- **Backend Flask**: API RESTful para processar formulários
- **Banco SQLite**: Armazenamento de dados dos formulários
- **Validação**: Campos obrigatórios e validação de email
- **WhatsApp**: Campo opcional com formatação automática

## Estrutura do Projeto

```
sos-senior-landing/
├── src/
│   ├── models/          # Modelos do banco de dados
│   │   ├── user.py      # Modelo de usuário (template)
│   │   └── contact.py   # Modelo para formulários de contato
│   ├── routes/          # Rotas da API
│   │   ├── user.py      # Rotas de usuário (template)
│   │   └── contact.py   # Rotas do formulário de contato
│   ├── static/          # Arquivos estáticos
│   │   └── index.html   # Landing page principal
│   ├── database/        # Banco de dados SQLite
│   └── main.py          # Aplicação Flask principal
├── requirements.txt     # Dependências Python
├── run_server.py        # Script para executar o servidor
└── README.md           # Este arquivo
```

## Instalação e Configuração

### 1. Pré-requisitos
- Python 3.11+
- pip

### 2. Configuração do Ambiente

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# No Windows:
venv\Scripts\activate
# No Linux/Mac:
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### 3. Executar a Aplicação

```bash
# Opção 1: Usar o script personalizado
python run_server.py

# Opção 2: Executar diretamente
python src/main.py
```

A aplicação estará disponível em: `http://localhost:5001`

## Funcionalidades

### Landing Page
- **Hero Section**: Apresentação da empresa com call-to-action
- **Serviços**: 6 categorias principais de serviços oferecidos
- **Planos**: 3 opções de planos (sem preços, conforme solicitado)
- **Formulário**: Pesquisa completa baseada no plano de negócios

### Formulário de Contato
- Campos obrigatórios: tipo de respondente, faixa etária, renda, interesse no serviço, forma de acesso preferida, email
- Campos opcionais: WhatsApp, sugestões adicionais
- Checkboxes para múltiplas dificuldades
- Validação client-side e server-side
- Formatação automática do WhatsApp

### API Endpoints

#### POST /api/contact
Submete um novo formulário de contato.

**Exemplo de payload:**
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
```

#### GET /api/contact
Lista todas as submissões (para administração).

#### GET /api/contact/stats
Estatísticas básicas das submissões.

## Banco de Dados

O banco SQLite é criado automaticamente na primeira execução. A tabela `contact_submissions` armazena:

- Dados demográficos (tipo, idade, renda)
- Dificuldades enfrentadas (JSON array)
- Interesse no serviço
- Preferências de atendimento
- Informações de contato
- Timestamp da submissão

## Personalização

### Cores e Estilo
As cores principais podem ser alteradas no CSS do `index.html`:
- Azul principal: `#3498db`
- Azul escuro: `#2c3e50`
- Laranja: `#f39c12`
- Gradientes personalizados

### Conteúdo
- Textos podem ser editados diretamente no `index.html`
- Serviços e planos podem ser modificados nas respectivas seções
- Formulário pode ser expandido adicionando campos no HTML e no modelo `contact.py`

## Deployment

### Opções de Deploy
1. **Heroku**: Adicionar `Procfile` e configurar variáveis de ambiente
2. **DigitalOcean**: Usar App Platform ou Droplet
3. **AWS**: EC2, Elastic Beanstalk ou Lambda
4. **Vercel/Netlify**: Para frontend + API serverless

### Configurações de Produção
- Alterar `SECRET_KEY` para valor seguro
- Configurar banco de dados PostgreSQL (opcional)
- Adicionar HTTPS
- Configurar domínio personalizado

## Suporte

Para dúvidas ou suporte técnico, consulte a documentação do Flask ou entre em contato com o desenvolvedor.

## Licença

Este projeto foi desenvolvido especificamente para SOS Sênior.

