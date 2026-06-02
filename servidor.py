import socket
import threading

HOST = '127.0.0.1'  # localhost
PORT = 5555

clientes = []  # lista de nós conectados

def broadcast(mensagem, remetente=None):
    for cliente in clientes:
        if cliente != remetente:
            try:
                cliente.send(mensagem.encode('utf-8'))
            except:
                clientes.remove(cliente)

def tratar_cliente(conexao, endereco):
    print(f"[NÓ CONECTADO] {endereco}")
    while True:
        try:
            msg = conexao.recv(1024).decode('utf-8')
            if not msg:
                break
            broadcast(f"Cliente {endereco}: {msg}", conexao)
        except:
            break
    clientes.remove(conexao)
    conexao.close()
    
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind((HOST, PORT))
servidor.listen()

print(f"[SISTEMA DISTRIBUÍDO] Servidor em {HOST}:{PORT}")
print("Aguardando nós...")

while True:
    conexao, endereco = servidor.accept()
    clientes.append(conexao)
    thread = threading.Thread(
        target=tratar_cliente,
        args=(conexao, endereco)
    )
    thread.start()