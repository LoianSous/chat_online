# asyncio é a biblioteca padrão do Python para programação assíncrona.
# Permite executar várias tarefas “ao mesmo tempo” sem precisar de múltiplas 
# threads ou processos, usando corrotinas (async def) e await.

import asyncio
from handlers import handle_connection

# websockets é uma biblioteca para criar servidores e clientes WebSocket em Python.
# WebSockets permitem comunicação bidirecional em tempo real entre cliente e servidor.

import websockets

async def main():
    # o primeiro argumento do websockets.serve é uma função que lida com cada conexão, que trata as conexões dos usuarios.
    # ou seja, a gente quer tratar os dados que chegam do cliente e enviar dados de volta.
    # A função handle_connection será chamada sempre que um cliente se conectar.
    async with websockets.serve(handle_connection, "0.0.0.0", 8765):
        print("Servidor WebSocket rodando em ws://localhost:8765")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())

# rodando esse servidor, ele vai ficar escutando na porta 8765 por conexões WebSocket.
# terá um servidor WebSocket ativo na porta 8765, pronto para receber mensagens do seu frontend.

#depois que a gente termina de fazer a lógica das conexões no handlers.py, e a lógica das salas no rooms.py,
# agora a gente precisa fazer como as mensagens serão adicionadas no frontend.
# então a gente cria um arquivo chamado ui.js para lidar com a interface do usuário no frontend.
# nesse arquivo, a gente vai capturar os eventos da interface, como clique em botões, envio de formulários, etc.