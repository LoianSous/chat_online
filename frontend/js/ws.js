// Parte da rede, serve para a comunicação websocket com o servidor.

// o JavaScript (no navegador) tem suporte nativo a WebSockets, sem precisar de nenhuma biblioteca externa.

// essa variavel serve para guardar a conexão websocket ativa.
let ws = null;

// const IP_SERVIDOR = '192.168.1.3'
// essa constante guarda o endereço do servidor websocket, que o cliente vai se conectar.
const WS_URL = `${location.protocol === 'https:' ? 'wss' : 'ws'}://${location.host}/ws`;

// Função para conectar ao servidor websocket.
// quando a gente abre o servidor, a gente passa o nome do usuario e a sala que ele quer entrar.
// também passamos duas funções de callback: onopen e onmessage, que serão chamadas quando a conexão abrir e quando uma mensagem for recebida.
export function conectarWS(nome, sala, onopen, onmensage) {
    // cria uma nova conexão websocket.
    ws = new WebSocket(WS_URL);

    ws.onopen = () => {
        console.log("Conectado ao servidor websocket");
        ws.send(JSON.stringify({ tipo: 'conectar', nome, sala }));
        onopen();
    }
    ws.onmessage = (evento) => {
        const dados = JSON.parse(evento.data);
        console.log("Mensagem recebida do servidor:", dados);
        onmensage(dados);
    }
}
// Agora a gente vai criar uma função para enviar a mensagem via websocket.

export function enviarMensagem(text) {
    if (ws && ws.readyState === WebSocket.OPEN) {
    ws.send(JSON.stringify({ tipo: 'mensagem', text }));
    }
}

// Aqui o frontend esta tentando se conectar ao servidor backedn socket.
// significa que o frontend tentou acessar um endpoint websocket, mas não encontrou nada lá.
// o ws.js e o app.js esta tentando se comunicar com o backend via websocket, mas se voce não implementou o backend ainda, não vai funcionar.
// porque precisa ter um backend rodando que aceite conexões websocket nesse endpoint /ws.
// Agora precisamos implementar o backend para aceitar essa conexão.

// Agora fazemos a função para desconectar do servidor websocket.

export function desconectarWS(onclose) {
    if (ws) {
        ws.close();
        ws = null;
        onclose();
    }
}