#  primeira coisa, para tratar os dados dos usuarios que vem do frontend, precisamos do json.
# porque o json é o formato que o frontend vai usar para enviar os dados.

import json
from rooms import entrar_na_sala, enviar_para_sala, sair_da_sala

# depois vamos definir uma função assíncrona que vai lidar com cada conexão.
# essa função vai receber o websocket que representa a conexão com o cliente.

async def handle_connection(ws):
    nome = 'Anônimo'
    sala = "lobby"
    
    # agora vamos usar uma estrutura de código chamada try/except/finally.
    # isso serve para lidar com erros que podem acontecer durante a comunicação.
    # aqui vamos fazer um loop infinito para ficar escutando mensagens do cliente.
    # o try serve para tentar executar o código, e o except captura erros.
    try:
        # e agora como temos as configurações de salas, vamos fazer a lógica para tratar como as salas vão funcionar.
        # primeiro, a gente cria um loop infinito para ficar escutando mensagens do cliente.
        async for escutar in ws:
            try:
                dados = json.loads(escutar)
            except json.JSONDecodeError:
                continue

                # agora vamos tratar os diferentes tipos de mensagens que o cliente pode enviar.
                # por exemplo, quando o cliente envia uma mensagem de "conectar", a gente pega o nome e a sala,
                # e chama a função entrar_na_sala para adicionar o usuario na sala certa.
            if dados.get("tipo") == "conectar":
                nome = dados.get("nome", "Anônimo")
                sala = dados.get("sala", "lobby")
                await entrar_na_sala(ws, nome, sala)
            
            # agora, quando o cliente envia uma mensagem do tipo "mensagem",
            # a gente pega o texto da mensagem e envia para todos na sala usando enviar_para_sala.
            elif dados.get("tipo") == "mensagem":
                text = dados.get("text", "").strip()
                if text:
                    await enviar_para_sala(sala, {
                        "tipo": "mensagem", "nome": nome, "text": text
                    })

    # o finally serve para executar um código no final, independente se deu erro ou não.
    # por fim, no bloco finally, a gente chama a função sair_da_sala para remover o usuario da sala quando ele desconectar.
    finally:
        await sair_da_sala(ws, nome, sala)
        
# então a ideia aqui é ficar escutando mensagens do cliente, processar essas mensagens,
# e enviar respostas de volta, tudo isso de forma assíncrona para suportar múltiplos clientes.
# Agora a gente vai criar ou outro arquivo chamado rooms.py para gerenciar as salas de chat.
# Nesse arquivo, vamos definir uma estrutura para armazenar as salas e os usuários conectados.
# Porque o que a gente quer é que a handlers.py gerencie as conexões, e o rooms.py gerencie as salas.
# Ou seja, quando um usuario se conecta, a função handle_connection vai dizer como tratar essa conexão,
# mas a lógica de adicionar o usuario a uma sala, remover da sala, e enviar mensagens para a sala,
# vai ficar no rooms.py.