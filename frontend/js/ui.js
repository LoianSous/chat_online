// serve para a parte visual, renderizar as mensagens de texto enviadas pelo usuario,
// status visual de conexão, e manipulação de DOM.

// ok, aqui na parte de mostrar as mensagens na tela, a gente vai criar uma função para estruturar a mensagem e fazer ela
// aparecer na tela.

export function mostrarMensagemNaTela(dados) {
    // agora a gente vai acessar o elemento ul que contem as mensagens do chat.
    const mensagem_chat = document.getElementById('messages');
    // criar um novo elemento li para adicionar a mensagem.
    const li = document.createElement('li');
    if (dados.tipo === 'sistema') {
        li.textContent = 'SISTEMA: ' + dados.text;
        li.classList.add('sistema');
    } else if (dados.tipo === 'mensagem') {
        li.textContent = dados.nome + ': ' + dados.text;
    }
    mensagem_chat.appendChild(li);   
}

// pronto, aqui ja temos a função que vai mostrar a mensagem na tela.
// agora vamos fazer uma função para mostrar os status na tela.

export function mostrarStatusNaTela(estaConectado) {
    // então a gente acessa o elemento span que contem o status da conexão.
    const status_element = document.getElementById('status');
    status_element.textContent = estaConectado ? 'Conectado' : 'Desconectado';
    document.getElementById('inputmensagem').disabled = !estaConectado;
    document.getElementById('enviarbtn').disabled = !estaConectado;
    document.getElementById('conectarbtn').disabled = estaConectado;
    document.getElementById('desconectarbtn').disabled = !estaConectado;
}
// agora temos a função que vai mostrar o status na tela.
