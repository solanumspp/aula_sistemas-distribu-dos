import socket
import threading
import sys

HOST = '127.0.0.1'
PORT = 5555

def receber_mensagens(cliente):
    """Thread que fica ouvindo mensagens do servidor"""
    while True:
        try:
            msg = cliente.recv(1024).decode('utf-8')
            if not msg:
                break
            print(f"\n[RECEBIDO] {msg}")
            print("> ", end="", flush=True)
        except:
            print("\n[ERRO] Conexão perdida com o servidor")
            cliente.close()
            break

# Conecta ao servidor (nó central)
try:
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect((HOST, PORT))
    print(f"[CONECTADO] Você é um nó do sistema distribuído")
    print("[COMANDOS] Digite 'sair' para desconectar")
    print("-" * 40)
except Exception as e:
    print(f"[ERRO] Não foi possível conectar ao servidor: {e}")
    sys.exit(1)

# Thread para receber mensagens
thread_receber = threading.Thread(target=receber_mensagens, args=(cliente,), daemon=True)
thread_receber.start()

# Loop principal para enviar mensagens
try:
    while True:
        mensagem = input("> ")
        if mensagem.lower() == 'sair':
            break
        if mensagem.strip():  # não enviar mensagens vazias
            cliente.send(mensagem.encode('utf-8'))
except KeyboardInterrupt:
    print("\n[DESCONECTANDO]")
finally:
    cliente.close()
    print("[FIM] Conexão encerrada")