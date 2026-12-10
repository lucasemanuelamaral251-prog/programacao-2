// =============================================================
// CADASTRO DE ALUNOS DA TURMA em JavaScript
// É a mesma lógica do cadastro que você fez em Python.
//
// SUA TAREFA: completar só a função cadastrar() (PARTE 2).
// Todo o resto já está pronto e funcionando.
// =============================================================

// A turma é um ARRAY (a lista do Python) de OBJETOS (o dicionário do Python).
// Cada aluno tem: nome, idade, materia_preferida
//
//   Python:      turma = []
//   JavaScript:  let turma = [];
let turma = [];


// =============================================================
// PARTE 1: FUNÇÕES PRONTAS (use, mas não precisa alterar)
// =============================================================

// Lê o que está digitado nos campos da tela.
// Devolve um objeto com três textos: nome, idade e materia
function lerCampos() {
  return {
    nome: document.getElementById("nome").value.trim(),
    idade: document.getElementById("idade").value.trim(),
    materia: document.getElementById("materia").value.trim()
  };
}

// Preenche os campos da tela com os dados de um aluno
function preencherCampos(aluno) {
  document.getElementById("nome").value = aluno.nome;
  document.getElementById("idade").value = aluno.idade;
  document.getElementById("materia").value = aluno.materia_preferida;
}

// Apaga os campos da tela e coloca o cursor no nome
function limparCampos() {
  document.getElementById("nome").value = "";
  document.getElementById("idade").value = "";
  document.getElementById("materia").value = "";
  document.getElementById("nome").focus();
}

// Mostra uma mensagem na tela. A cor depende do começo do texto:
// "[OK] ..." fica verde, "[AVISO] ..." laranja e "[ERRO] ..." vermelho
function mostrarMensagem(texto) {
  const p = document.getElementById("mensagem");
  p.textContent = texto;
  if (texto.startsWith("[OK]")) {
    p.className = "mensagem ok";
  } else if (texto.startsWith("[AVISO]")) {
    p.className = "mensagem aviso";
  } else {
    p.className = "mensagem erro";
  }
}

// Procura um aluno pelo nome, sem diferenciar maiúsculas e minúsculas.
// Devolve o objeto do aluno ou null se não encontrar.
//   (igual à função buscar() do Python, que devolvia None)
function buscar(nome) {
  for (const aluno of turma) {
    if (aluno.nome.toLowerCase() === nome.toLowerCase()) {
      return aluno;
    }
  }
  return null;
}

// Verifica se a idade digitada tem só números (como o isdigit() do Python)
function idadeValida(idade) {
  return /^[0-9]+$/.test(idade);
}


// =============================================================
// PARTE 2: COMPLETE A FUNÇÃO cadastrar()
// =============================================================

// 1. CADASTRAR
function cadastrar() {
  const dados = lerCampos();     // dados.nome, dados.idade, dados.materia

  // As validações já estão prontas:
  if (dados.nome === "") {
    mostrarMensagem("[ERRO] Digite o nome do aluno.");
    return;
  }
  if (buscar(dados.nome) !== null) {
    mostrarMensagem("[AVISO] O aluno " + dados.nome + " já está cadastrado.");
    return;
  }
  if (!idadeValida(dados.idade)) {
    mostrarMensagem("[ERRO] A idade precisa ser um número inteiro.");
    return;
  }

  // >>> COMPLETE AQUI <<<
  //
  // PASSO A: crie um OBJETO chamado aluno com 3 chaves.
  //   Em Python era assim:
  //       registro = {
  //           "nome": nome,
  //           "idade": int(idade),
  //           "materia_preferida": materia_preferida,
  //       }
  //   Em JavaScript fica quase igual. Use:
  //       nome               recebe  dados.nome
  //       idade              recebe  Number(dados.idade)   (o int() do JS)
  //       materia_preferida  recebe  dados.materia
  //   Dica: no JavaScript escrevemos  let aluno = { chave: valor, ... };
  //
  // PASSO B: adicione o objeto no final do array turma.
  //   Em Python:      turma.append(registro)
  //   Em JavaScript:  o método se chama push
  //
  // PASSO C: as 3 linhas abaixo já estão prontas.
  //   Tire as duas barras // do começo de cada uma para elas funcionarem.
  //   E apague a linha do aviso logo abaixo.

  mostrarMensagem("[AVISO] A função cadastrar() ainda não foi feita.");   // apague esta linha
  // mostrarMensagem("[OK] O aluno " + dados.nome + " foi cadastrado.");
  // limparCampos();
  // listar();
}


// =============================================================
// PARTE 3: FUNÇÕES PRONTAS DOS OUTROS BOTÕES
// Leia e compare com o seu código em Python!
// =============================================================

// 2. CONSULTAR
function consultar() {
  const dados = lerCampos();
  if (dados.nome === "") {
    mostrarMensagem("[ERRO] Digite o nome do aluno para consultar.");
    return;
  }
  const aluno = buscar(dados.nome);
  if (aluno === null) {
    mostrarMensagem("[AVISO] O aluno " + dados.nome + " não está cadastrado.");
    return;
  }
  preencherCampos(aluno);
  mostrarMensagem("[OK] Nome: " + aluno.nome +
                  " | Idade: " + aluno.idade +
                  " | Matéria preferida: " + aluno.materia_preferida);
}

// 3. ATUALIZAR
// O nome identifica o aluno e não pode ser alterado.
function atualizar() {
  const dados = lerCampos();
  if (dados.nome === "") {
    mostrarMensagem("[ERRO] Digite o nome do aluno que será atualizado.");
    return;
  }
  const aluno = buscar(dados.nome);
  if (aluno === null) {
    mostrarMensagem("[AVISO] O aluno " + dados.nome + " não está cadastrado.");
    return;
  }
  if (dados.idade !== "" && !idadeValida(dados.idade)) {
    mostrarMensagem("[ERRO] A idade precisa ser um número inteiro.");
    return;
  }

  let alteracoes = [];          // lista com a descrição do que mudou

  if (dados.idade !== "" && Number(dados.idade) !== aluno.idade) {
    alteracoes.push("idade de " + aluno.idade + " para " + dados.idade);
    aluno.idade = Number(dados.idade);          // troca o valor da chave
  }
  if (dados.materia !== "" && dados.materia !== aluno.materia_preferida) {
    alteracoes.push("matéria de " + aluno.materia_preferida + " para " + dados.materia);
    aluno.materia_preferida = dados.materia;
  }

  if (alteracoes.length === 0) {
    mostrarMensagem("[AVISO] Nenhum dado de " + aluno.nome + " foi alterado.");
  } else {
    mostrarMensagem("[OK] " + aluno.nome + ": " + alteracoes.join(", ") + ".");
    listar();
  }
}

// 4. EXCLUIR
function excluir() {
  const dados = lerCampos();
  if (dados.nome === "") {
    mostrarMensagem("[ERRO] Digite o nome do aluno para excluir.");
    return;
  }
  const aluno = buscar(dados.nome);
  if (aluno === null) {
    mostrarMensagem("[AVISO] O aluno " + dados.nome + " não está cadastrado.");
    return;
  }
  if (!confirm("Deseja mesmo excluir o aluno " + aluno.nome + "?")) {
    mostrarMensagem("[AVISO] Exclusão cancelada.");
    return;
  }
  const posicao = turma.indexOf(aluno);   // em que posição do array ele está
  turma.splice(posicao, 1);               // remove 1 item nessa posição
  mostrarMensagem("[OK] O aluno " + aluno.nome + " foi excluído.");
  limparCampos();
  listar();
}

// 5. LISTAR
// Desenha uma linha da tabela para cada aluno do array turma
function listar() {
  const tabela = document.getElementById("tabela");
  tabela.innerHTML = "";

  for (const aluno of turma) {
    const linha = document.createElement("tr");
    linha.innerHTML =
      "<td>" + aluno.nome + "</td>" +
      "<td>" + aluno.idade + "</td>" +
      "<td>" + aluno.materia_preferida + "</td>";
    linha.onclick = function () {      // clicar na linha preenche os campos
      preencherCampos(aluno);
    };
    tabela.appendChild(linha);
  }

  if (turma.length === 0) {
    tabela.innerHTML = "<tr><td colspan='3' class='vazio'>A turma está vazia.</td></tr>";
  }
  document.getElementById("total").textContent = "Total de alunos: " + turma.length;
}


// Quando a página abre, desenha a tabela (ainda vazia)
listar();
