# 🎸 Chatbot - Rock Store Online

Sistema de chatbot cliente-servidor desenvolvido em Python para atendimento automatizado de uma loja de discos de rock online.

## 📋 Descrição do Projeto

Este projeto implementa um chatbot simples que utiliza comunicação via sockets TCP/IP. O sistema é composto por:
- **Servidor (bot)**: Processa perguntas e retorna respostas baseadas em uma base de conhecimento pré-cadastrada
- **Cliente**: Interface de linha de comando para interação com o chatbot

## 🎯 Funcionalidades

O chatbot pode responder perguntas sobre:
- 🎵 **Bandas e álbuns**: Pink Floyd, Led Zeppelin, Queen, Nirvana, Metallica, e muito mais
- 💰 **Preços**: Vinis, CDs, box sets e edições especiais
- 📦 **Frete e entrega**: Prazos, custos e frete grátis
- 💳 **Formas de pagamento**: Cartão, PIX, boleto e parcelamento
- 🔄 **Troca e devolução**: Políticas da loja
- 🎸 **Rock nacional**: Legião Urbana, Titãs, Sepultura
- 📱 **Contato e redes sociais**: WhatsApp, Instagram, email
- 🆕 **Lançamentos e promoções**

## 🛠️ Tecnologias Utilizadas

- **Linguagem**: Python 3.x
- **Biblioteca**: socket (nativa do Python)
- **Protocolo**: TCP/IP
- **Comunicação**: Síncrona (um cliente por vez)

## 📦 Estrutura dos Arquivos

```
chatbot-rock-store/
│
├── servidor.py          # Código do servidor (bot)
├── cliente.py           # Código do cliente
└── README.md           # Este arquivo
```

## 🚀 Como Executar

### 1️⃣ Iniciar o Servidor

Abra um terminal e execute:

```bash
python servidor.py
```

Você verá a mensagem:
```
🤖 Servidor do Chatbot iniciado!
📍 Aguardando conexões em localhost:5000...
```

### 2️⃣ Iniciar o Cliente

Em outro terminal (com o servidor rodando), execute:

```bash
python cliente.py
```

### 3️⃣ Interagir com o Chatbot

Digite suas perguntas no terminal do cliente. Exemplos:

```
👤 Você: pink floyd
🤖 Bot: Temos vários álbuns do Pink Floyd! Dark Side of the Moon (R$ 89,90), 
        The Wall (R$ 95,00) e Wish You Were Here (R$ 85,00).

👤 Você: formas de pagamento
🤖 Bot: Aceitamos cartão de crédito (até 6x sem juros), PIX (5% de desconto), 
        boleto e PayPal.

👤 Você: frete
🤖 Bot: Frete grátis para compras acima de R$ 150,00! Abaixo disso, 
        o frete é calculado pelo CEP.

👤 Você: sair
🤖 Bot: Obrigado por visitar a Rock Store Online! Rock on! 🤘🎸
```

## 📝 Exemplos de Perguntas

### 🎵 Bandas e Álbuns
- "pink floyd", "led zeppelin", "queen", "the beatles"
- "nirvana", "metallica", "black sabbath", "ac/dc"
- "iron maiden", "ramones", "pearl jam"
- "legião urbana", "titãs", "sepultura" (rock nacional)

### 💰 Preços e Produtos
- "preço vinil", "preço cd", "preço box set"
- "mais barato", "mais caro"
- "catálogo", "gêneros", "tipos de disco"

### 📦 Compras e Entrega
- "frete", "entrega", "pagamento"
- "parcelamento", "desconto"
- "troca", "devolução", "defeito"

### 📱 Informações da Loja
- "site", "contato", "telefone", "email"
- "redes sociais", "instagram"
- "lançamentos", "promoção", "novidades"

### 🎸 Recomendações
- "recomendação", "clássico", "metal", "grunge"
- "usado", "novo", "estado"
- "nacional"

### 👋 Saudações e Despedidas
- "oi", "olá", "tudo bem"
- "sair", "tchau", "até logo"

## 🎸 Catálogo de Bandas

O chatbot conhece e pode informar sobre:

### Internacionais
- Pink Floyd, Led Zeppelin, Queen, The Beatles
- Rolling Stones, Nirvana, Metallica, Black Sabbath
- AC/DC, Iron Maiden, Ramones, Pearl Jam
- E muito mais!

### Nacionais
- Legião Urbana, Titãs, Engenheiros do Hawaii
- Barão Vermelho, Sepultura

## 🔍 Como Funciona

1. **Servidor**: 
   - Aguarda conexões na porta especificada
   - Recebe mensagens do cliente
   - Busca a resposta na base de conhecimento (mais de 70 perguntas/respostas)
   - Envia a resposta de volta ao cliente

2. **Cliente**:
   - Conecta-se ao servidor
   - Envia mensagens digitadas pelo usuário
   - Recebe e exibe as respostas do bot

3. **Processamento**:
   - Busca exata na base de conhecimento
   - Se não encontrar, busca por palavras-chave
   - Se ainda assim não encontrar, retorna mensagem padrão

## ⚠️ Observações Importantes

- ✅ Apenas um cliente pode ser atendido por vez (comunicação síncrona)
- ✅ Não utiliza IA ou processamento de linguagem natural
- ✅ As respostas são baseadas em correspondência exata de strings
- ✅ O servidor deve estar rodando antes de iniciar o cliente
- ✅ Use Ctrl+C para encerrar o servidor
- ✅ Mais de 70 perguntas e respostas pré-cadastradas


## 📄 Licença

Projeto desenvolvido para fins educacionais.

---

**Desenvolvido como desafio na disciplina de Fundamentos de Redes de Computadores** 🎓🎸
