import socket

def iniciar_cliente(host='localhost', porta=5000):
    """
    Inicia o cliente do chatbot e conecta ao servidor
    """
    # Cria o socket do cliente
    cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Conecta ao servidor
        print(f"🔄 Conectando ao servidor em {host}:{porta}...")
        cliente_socket.connect((host, porta))
        print("✅ Conectado à Rock Store Online!")
        print("=" * 60)
        
        # Recebe mensagem de boas-vindas
        mensagem_boas_vindas = cliente_socket.recv(1024).decode('utf-8')
        print(f"\n🤖 Bot: {mensagem_boas_vindas}\n")
        print("💡 Dica: Pergunte sobre bandas, preços, frete ou pagamento!")
        print("💡 Digite 'sair' para encerrar a conversa")
        print("-" * 60)
        
        # Loop de conversação
        while True:
            # Solicita entrada do usuário
            mensagem = input("\n👤 Você: ").strip()
            
            if not mensagem:
                print("⚠️ Por favor, digite uma mensagem!")
                continue
            
            # Envia mensagem ao servidor
            cliente_socket.send(mensagem.encode('utf-8'))
            
            # Recebe resposta do servidor
            resposta = cliente_socket.recv(1024).decode('utf-8')
            print(f"🤖 Bot: {resposta}")
            
            # Verifica se é um comando de saída
            if mensagem.lower() in ['sair', 'tchau', 'até logo']:
                print("\n" + "=" * 60)
                print("👋 Encerrando conexão... Rock on! 🤘")
                break
        
    except ConnectionRefusedError:
        print("❌ Erro: Não foi possível conectar ao servidor.")
        print("   Verifique se o servidor está rodando.")
    except Exception as e:
        print(f"❌ Erro: {e}")
    finally:
        # Fecha a conexão
        cliente_socket.close()
        print("🔒 Conexão encerrada.")

if __name__ == "__main__":
    iniciar_cliente()