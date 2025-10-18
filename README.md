# 🛡️ Sistema Anti-Fraude - Detecção de Cartões

Um sistema inteligente para análise e validação de cartões de crédito usando Azure AI Document Intelligence e Streamlit.

## 🚀 Funcionalidades

- ✅ **Upload de imagens** de cartões de crédito
- 🔍 **Análise automática** usando Azure Document Intelligence
- 📊 **Extração de dados** completos do cartão:
  - Nome do portador
  - Número do cartão
  - Data de validade
  - CVV
  - Banco emissor
  - Rede de pagamento (Visa, Mastercard, etc.)
- 📈 **Pontuações de confiança** para cada campo extraído
- 💾 **Armazenamento seguro** no Azure Blob Storage
- 🎨 **Interface amigável** com Streamlit

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+**
- **Streamlit** - Interface web
- **Azure AI Document Intelligence** - Análise de documentos
- **Azure Blob Storage** - Armazenamento de arquivos
- **python-dotenv** - Gerenciamento de variáveis de ambiente

## 📋 Pré-requisitos

Antes de começar, você vai precisar ter:

1. **Python 3.8+** instalado
2. **Conta Azure** com os seguintes serviços:
   - Azure AI Document Intelligence
   - Azure Storage Account (Blob Storage)
3. **Git** (opcional)

## ⚙️ Configuração

### 1. Clone o repositório (ou baixe o código)

```bash
git clone seu-repositorio
cd anti-fraude
```

### 2. Crie um ambiente virtual

```cmd
# No Windows (CMD)
python -m venv venv-fraude
venv-fraude\Scripts\activate

# No Git Bash
python -m venv venv-fraude
source venv-fraude/Scripts/activate
```

### 3. Instale as dependências

```cmd
pip install -r requirements.txt
```

Se não tiver o `requirements.txt`, instale manualmente:

```cmd
pip install streamlit
pip install azure-ai-documentintelligence
pip install azure-storage-blob
pip install python-dotenv
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com suas credenciais do Azure:

```env
# Azure Blob Storage
CONTAINER_NAME=cartoes
STORAGE_CONECTION_STRING=DefaultEndpointsProtocol=https;AccountName=sua_conta;AccountKey=sua_chave;EndpointSuffix=core.windows.net
ACCOUNT_NAME=sua_conta_storage

# Azure Document Intelligence
DOC_KEY=sua_chave_document_intelligence
DOC_ENDPOINT=https://seu-endpoint.cognitiveservices.azure.com/
```

> ⚠️ **Importante**: Substitua `sua_conta`, `sua_chave`, etc. pelas suas credenciais reais do Azure.

### 5. Como obter as credenciais do Azure

#### Azure Storage Account:

1. Acesse o [Portal Azure](https://portal.azure.com)
2. Crie/acesse sua Storage Account
3. Vá em **Access Keys** → copie a **Connection String**
4. Crie um container chamado `cartoes` (ou outro nome de sua escolha)

#### Azure Document Intelligence:

1. No Portal Azure, crie um recurso **Document Intelligence**
2. Vá em **Keys and Endpoint**
3. Copie a **Key** e o **Endpoint**

## 🚀 Como Executar

### 1. Ative o ambiente virtual

```cmd
# Windows CMD
venv-fraude\Scripts\activate

# Git Bash
source venv-fraude/Scripts/activate
```

### 2. Execute a aplicação

```cmd
streamlit run app.py
```

### 3. Acesse no navegador

A aplicação abrirá automaticamente em: **http://localhost:8501**

## 📱 Como Usar

1. **Acesse a aplicação** no navegador
2. **Faça upload** de uma imagem de cartão de crédito (JPG, JPEG, PNG)
3. **Aguarde** o processamento automático
4. **Visualize os resultados**:
   - ✅ Cartão válido com dados extraídos
   - ❌ Cartão inválido ou não detectado
   - 📊 Pontuações de confiança para cada campo

## 📁 Estrutura do Projeto

```
anti-fraude/
├── app.py                  # Aplicação principal Streamlit
├── .env                    # Variáveis de ambiente (não commitar!)
├── requirements.txt        # Dependências Python
├── README.md              # Este arquivo
├── services/
│   ├── blob_services.py   # Serviços Azure Blob Storage
│   └── card_service.py    # Serviços Document Intelligence
├── utils/
│   └── Config.py          # Configurações
└── venv-fraude/           # Ambiente virtual
```

## 🔧 Solução de Problemas

### Erro: "Module not found"

```cmd
# Certifique-se que o ambiente virtual está ativo
venv-fraude\Scripts\activate
pip install -r requirements.txt
```

### Erro: "Invalid connection string"

- Verifique se as credenciais no `.env` estão corretas
- Remova aspas desnecessárias das variáveis de ambiente

### Erro: "Container not found"

- Certifique-se que o container existe no Azure Storage
- Verifique o nome do container no `.env`

### App não abre no navegador

```cmd
# Execute manualmente com a porta específica
streamlit run app.py --server.port 8501
```

## 🤝 Contribuindo

1. Fork o projeto
2. Crie sua feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

---

## 🎯 Próximas Funcionalidades

- [ ] Suporte a múltiplos cartões por imagem
- [ ] Histórico de análises
- [ ] API REST
- [ ] Dashboard de estatísticas
- [ ] Exportação de relatórios

---

**Feito com ❤️ e Python** 🐍
