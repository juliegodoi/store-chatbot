import socket
import json

# Base de conhecimento do chatbot (perguntas e respostas)
BASE_CONHECIMENTO = {
    "oi": "Olá! Bem-vindo à Rock Store Online! Como posso ajudar você hoje?",
    "olá": "Olá! Bem-vindo à Rock Store Online! Como posso ajudar você hoje?",
    "tudo bem": "Sim, tudo ótimo! Obrigado por perguntar. Pronto para falar sobre rock!",
    "como vai": "Estou muito bem, obrigado! Pronto para ajudar você a encontrar os melhores discos!",
    
    "catálogo": "Temos discos de rock clássico, hard rock, metal, punk rock, rock progressivo e indie rock. Pergunte sobre bandas específicas!",
    "o que vendem": "Vendemos vinis, CDs e edições especiais de bandas de rock nacionais e internacionais!",
    "gêneros": "Trabalhamos com: rock clássico, hard rock, heavy metal, punk rock, grunge, rock progressivo e indie rock.",
    "tipos de disco": "Vendemos vinis (LP), CDs, box sets e edições limitadas de colecionador.",
    
    # Bandas e álbuns disponíveis
    "pink floyd": "Temos vários álbuns do Pink Floyd! Dark Side of the Moon (R$ 89,90), The Wall (R$ 95,00) e Wish You Were Here (R$ 85,00).",
    "led zeppelin": "Led Zeppelin IV disponível por R$ 92,00. Temos também Physical Graffiti por R$ 110,00.",
    "queen": "Temos Queen! A Night at the Opera (R$ 88,00), News of the World (R$ 85,00) e Greatest Hits (R$ 75,00).",
    "the beatles": "The Beatles sempre! Abbey Road (R$ 95,00), Sgt. Pepper's (R$ 98,00) e White Album (R$ 105,00).",
    "rolling stones": "Rolling Stones! Sticky Fingers (R$ 90,00), Exile on Main St. (R$ 95,00) e Let It Bleed (R$ 87,00).",
    "nirvana": "Nirvana! Nevermind (R$ 78,00), In Utero (R$ 75,00) e MTV Unplugged (R$ 82,00).",
    "metallica": "Metallica! Master of Puppets (R$ 85,00), Black Album (R$ 80,00) e Ride the Lightning (R$ 83,00).",
    "black sabbath": "Black Sabbath! Paranoid (R$ 88,00), Master of Reality (R$ 85,00) e Black Sabbath (R$ 82,00).",
    "ac/dc": "AC/DC! Back in Black (R$ 79,00), Highway to Hell (R$ 76,00) e High Voltage (R$ 74,00).",
    "iron maiden": "Iron Maiden! The Number of the Beast (R$ 84,00), Powerslave (R$ 82,00) e Piece of Mind (R$ 80,00).",
    "ramones": "Ramones! Ramones (R$ 72,00), Rocket to Russia (R$ 70,00) e Road to Ruin (R$ 68,00).",
    "pearl jam": "Pearl Jam! Ten (R$ 76,00), Vs. (R$ 74,00) e Vitalogy (R$ 75,00).",
    
    # Preços gerais
    "preço vinil": "Nossos vinis variam de R$ 65,00 a R$ 150,00, dependendo da raridade e condição.",
    "preço cd": "CDs custam entre R$ 35,00 e R$ 80,00.",
    "preço box set": "Box sets especiais custam entre R$ 180,00 e R$ 350,00.",
    "mais barato": "Temos CDs a partir de R$ 35,00 e vinis a partir de R$ 65,00.",
    "mais caro": "Nossas edições de colecionador podem chegar a R$ 350,00.",
    
    # Informações sobre compra
    "frete": "Frete grátis para compras acima de R$ 150,00! Abaixo disso, o frete é calculado pelo CEP.",
    "entrega": "Prazo de entrega: 5-10 dias úteis para todo Brasil. Sedex disponível.",
    "pagamento": "Aceitamos cartão de crédito (até 6x sem juros), PIX (5% de desconto), boleto e PayPal.",
    "formas de pagamento": "Aceitamos cartão de crédito (até 6x sem juros), PIX (5% de desconto), boleto e PayPal.",
    "parcelamento": "Parcelamos em até 6x sem juros no cartão de crédito!",
    "desconto": "5% de desconto à vista no PIX! Frete grátis acima de R$ 150,00.",
    
    # Condições dos discos
    "usado": "Sim! Temos discos usados em ótimo estado a partir de R$ 40,00. Todos revisados e testados.",
    "novo": "Todos os nossos discos novos são lacrados e originais!",
    "estado": "Classificamos nossos discos como: Novo/Lacrado, Seminovo (excelente), Usado (bom estado).",
    
    # Lançamentos e promoções
    "lançamentos": "Acompanhe nosso Instagram @rockstoreonline para ver os lançamentos semanais!",
    "promoção": "Black Friday todo novembro! Fique de olho nas nossas redes sociais para promoções relâmpago.",
    "novidades": "Recebemos discos novos toda semana! Cadastre seu email para receber as novidades.",
    
    # Rock nacional
    "nacional": "Temos rock nacional! Legião Urbana, Titãs, Engenheiros do Hawaii, Barão Vermelho e muito mais!",
    "legião urbana": "Legião Urbana! Dois (R$ 68,00), Que País É Este (R$ 65,00) e As Quatro Estações (R$ 70,00).",
    "titãs": "Titãs! Cabeça Dinossauro (R$ 67,00), Õ Blésq Blom (R$ 64,00) e Jesus Não Tem Dentes (R$ 66,00).",
    "sepultura": "Sepultura! Chaos A.D. (R$ 72,00), Roots (R$ 75,00) e Arise (R$ 70,00).",
    
    # Informações da loja
    "site": "Acesse nossa loja online: www.rockstoreonline.com.br",
    "contato": "Email: contato@rockstoreonline.com.br | WhatsApp: (11) 98765-4321",
    "telefone": "WhatsApp: (11) 98765-4321 | Atendimento de seg a sex, 9h às 18h.",
    "email": "Entre em contato: contato@rockstoreonline.com.br",
    "redes sociais": "Siga-nos! Instagram: @rockstoreonline | Facebook: /rockstoreonline",
    "instagram": "Instagram: @rockstoreonline - Postamos novidades diariamente!",
    
    # Troca e devolução
    "troca": "Você tem 7 dias para trocar ou devolver produtos com defeito. Produto deve estar lacrado.",
    "devolução": "Aceitamos devolução em até 7 dias. O produto deve estar nas mesmas condições do envio.",
    "defeito": "Produto com defeito? Entre em contato em até 7 dias que realizamos a troca imediatamente!",
    
    # Busca e recomendações
    "recomendação": "Me diga seu estilo favorito e posso recomendar alguns discos incríveis!",
    "clássico": "Para rock clássico, recomendo: Pink Floyd, Led Zeppelin, The Beatles e Rolling Stones.",
    "metal": "Para metal, temos: Metallica, Iron Maiden, Black Sabbath e Sepultura!",
    "grunge": "Para grunge: Nirvana, Pearl Jam, Soundgarden e Alice in Chains!",
    
    "obrigado": "Por nada! Rock on! 🤘",
    "obrigada": "Por nada! Rock on! 🤘",
    "valeu": "Disponha! Continue rockando! 🎸",
    
    "sair": "Obrigado por visitar a Rock Store Online! Rock on! 🤘🎸",
    "tchau": "Até logo! Continue rockando! 🎸",
    "até logo": "Até mais! Volte sempre para mais rock! 🤘"
}

def processar_mensagem(mensagem):
    """
    Processa a mensagem do cliente e retorna uma resposta apropriada
    """
    mensagem_lower = mensagem.lower().strip()
    
    # Busca exata na base de conhecimento
    if mensagem_lower in BASE_CONHECIMENTO:
        return BASE_CONHECIMENTO[mensagem_lower]
    
    # Busca por palavras-chave se não houver match exato
    for pergunta, resposta in BASE_CONHECIMENTO.items():
        if pergunta in mensagem_lower:
            return resposta
    
    # Resposta padrão quando não entende
    return "Desculpe, não entendi sua pergunta. Pode reformular? Você pode perguntar sobre bandas, preços, catálogo, formas de pagamento, frete ou lançamentos!"

def iniciar_servidor(host='localhost', porta=5000):
    """
    Inicia o servidor do chatbot
    """
    # Cria o socket do servidor
    servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        # Associa o socket ao endereço e porta
        servidor_socket.bind((host, porta))
        servidor_socket.listen(1)
        
        print(f"🤖 Servidor do Chatbot iniciado!")
        print(f"📍 Aguardando conexões em {host}:{porta}...")
        print("-" * 50)
        
        while True:
            # Aceita conexão do cliente
            cliente_socket, endereco_cliente = servidor_socket.accept()
            print(f"\n✅ Cliente conectado: {endereco_cliente}")
            
            # Envia mensagem de boas-vindas
            mensagem_boas_vindas = "Bem-vindo à Rock Store Online! 🎸 Sua loja de discos de rock na internet. Como posso ajudar?"
            cliente_socket.send(mensagem_boas_vindas.encode('utf-8'))
            
            # Loop de conversação
            while True:
                try:
                    # Recebe mensagem do cliente
                    mensagem_cliente = cliente_socket.recv(1024).decode('utf-8')
                    
                    if not mensagem_cliente:
                        print(f"❌ Cliente {endereco_cliente} desconectou.")
                        break
                    
                    print(f"📩 Cliente: {mensagem_cliente}")
                    
                    # Processa a mensagem e gera resposta
                    resposta = processar_mensagem(mensagem_cliente)
                    print(f"📤 Bot: {resposta}")
                    
                    # Envia resposta ao cliente
                    cliente_socket.send(resposta.encode('utf-8'))
                    
                    # Verifica se é um comando de saída
                    if mensagem_cliente.lower().strip() in ['sair', 'tchau', 'até logo']:
                        print(f"👋 Cliente {endereco_cliente} encerrou a conversa.")
                        break
                    
                except ConnectionResetError:
                    print(f"❌ Conexão perdida com {endereco_cliente}")
                    break
                except Exception as e:
                    print(f"⚠️ Erro ao processar mensagem: {e}")
                    break
            
            # Fecha a conexão com o cliente
            cliente_socket.close()
            print(f"🔒 Conexão fechada com {endereco_cliente}")
            print("-" * 50)
    
    except KeyboardInterrupt:
        print("\n\n⏹️ Servidor encerrado pelo usuário.")
    except Exception as e:
        print(f"❌ Erro no servidor: {e}")
    finally:
        servidor_socket.close()
        print("🔒 Socket do servidor fechado.")

if __name__ == "__main__":
    iniciar_servidor()