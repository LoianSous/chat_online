import asyncio, json

# inicialmente, vamos dizer que as salas (rooms) são um dicionário vazio.
# a chave do dicionário será o nome da sala, e o valor será um conjunto de websockets conectados a essa sala.
rooms = {}

# A gente precisa pensar em como vai funcionar tudo isso.
# Bom, a gente tem que no frontend, o usuario escolhe um nome e uma sala.
# Aí quando ele se conecta, a gente pega o nome e a sala, e adiciona ele na sala certa.
# Então a gente precisa de uma função para adicionar um usuario a uma sala.

async def entrar_na_sala(ws, nome, sala):
    rooms.setdefault(sala, set()).add(ws)
    dados = { "tipo": "sistema", "text": f"{nome} entrou na sala {sala}." }
    await enviar_para_sala(sala, dados)

# Agora precisamos de uma função para enviar os dados para todos os usuarios de uma sala.

async def enviar_para_sala(sala, mensagem):
    if sala not in rooms:
        return
    # convertendo a mensagem para JSON
    data = json.dumps(mensagem)
    # enviando a mensagem para todos os websockets na sala
    # o método .gather permite aguardar múltiplas corrotinas ao mesmo tempo.
    # ou seja ele vai enviar a mensagem para todos os usuarios conectados na sala.
    await asyncio.gather(*[ws.send(data) for ws in rooms[sala]], return_exceptions=True)

# ok, agora que configuramos como entrar na sala e enviar mensagens para a sala,
# vamos voltar ao handlers.py para usar essas funções quando o usuario se conectar e enviar mensagens.

# por fim, precisamos de uma função para remover o usuario da sala quando ele desconectar.
async def sair_da_sala(ws, nome, sala):
    # primeiro a gente verifica se a sala existe e se o websocket está na sala.
    if sala in rooms and ws in rooms[sala]:
        # depois a gente remove o websocket da sala.
        rooms[sala].remove(ws)
        # se a sala ficar vazia, a gente pode remover a sala do dicionário.
        if not rooms[sala]:
            # usamos pop para remover a sala do dicionário.
            # o metodo pop remove a chave e retorna o valor associado.
            rooms.pop(sala)
        dados = { "tipo": "sistema", "text": f"{nome} saiu da sala {sala}." }
        await enviar_para_sala(sala, dados)
