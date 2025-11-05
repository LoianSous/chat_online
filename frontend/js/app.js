/* Serve para capturar os eventos da interface como o clique, formularios, etc.
 E a conexão websocket para enviar dados, conectar e desconectar usuarios do servidor. */

import { enviarMensagem, conectarWS, desconectarWS } from './ws.js';
import { mostrarMensagemNaTela, mostrarStatusNaTela } from './ui.js';

//  primeira coisa que vamos fazer, acessar os elementos que desejamos tratar.

// Elementos

const inputnome = document.getElementById("inputnome");
const inputsala = document.getElementById("inputsala");
const conectarbtn = document.getElementById("conectarbtn");
const desconectarbtn = document.getElementById("desconectarbtn");
const formulario = document.getElementById("formulariomensagem");
const inputmensagem = document.getElementById("inputmensagem");

// Segunda coisa que vamos fazer, adicionar os eventos aos elementos capturados.

// Eventos

conectarbtn.addEventListener('click', () => {
  const nome = inputnome.value.trim() || 'Anonimo';
  const sala = inputsala.value.trim() || 'Geral';
  console.log("Clicou em conectar", nome, sala);
  conectarWS(nome, sala,() => mostrarStatusNaTela(true), mostrarMensagemNaTela);
});

desconectarbtn.addEventListener('click', () => {
  desconectarWS(() => mostrarStatusNaTela(false));
  console.log("Clicou em desconectar");
});

// aqui estamos adicionando um evento de submit ao formulário para
// interceptar o envio do formulário e executar uma ação personalizada.

formulario.addEventListener('submit', (e) => {
  // isso previne o comportamento padrão do formulário, que é recarregar a página.
  e.preventDefault();
  const mensagem = inputmensagem.value.trim();
  //   Se a mensagem não estiver vazia, envia a mensagem via websocket.
  if (mensagem) enviarMensagem(mensagem);
  console.log("Enviou a mensagem:", mensagem);
  inputmensagem.value = '';
});