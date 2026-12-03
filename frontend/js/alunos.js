
const API_URL = "http://127.0.0.1:5000/api/alunos";

// Elementos da página
const listaAlunos = document.getElementById("lista_alunos");
const contadorAlunos = document.getElementById("contador_alunos");
const listaVazia = document.getElementById("lista_vazia");
const campoBusca = document.getElementById("buscar_aluno");

let alunos = [];

// Busca os alunos no backend
async function carregarAlunos() {
    try {
        const resposta = await fetch(API_URL);

        if (!resposta.ok) {
            throw new Error("Não foi possível carregar os alunos.");
        }

        alunos = await resposta.json();

        renderizarAlunos(alunos);

    } catch (erro) {
        console.error("Erro ao carregar alunos:", erro);
        alert("Não foi possível conectar ao servidor.");
    }
}

// Exibe os alunos na tela
function renderizarAlunos(lista) {
    // Remove os alunos exibidos anteriormente
    document.querySelectorAll(".aluno_item").forEach(item => item.remove());

    contadorAlunos.textContent =
        `${lista.length} ${lista.length === 1 ? "aluno" : "alunos"}`;

    listaVazia.style.display = lista.length === 0 ? "flex" : "none";

    lista.forEach(aluno => {
        const item = document.createElement("div");
        item.classList.add("aluno_item");

        const nome = document.createElement("span");
        nome.textContent = aluno.nome;

        const objetivo = document.createElement("span");
        objetivo.textContent = "Não informado";

        const atualizacao = document.createElement("span");
        atualizacao.textContent = aluno.data_cadastro || "Não informado";

        const acoes = document.createElement("div");

        const botaoExcluir = document.createElement("button");
        botaoExcluir.textContent = "Excluir";
        botaoExcluir.type = "button";

        botaoExcluir.addEventListener("click", () => {
            excluirAluno(aluno.id);
        });

        acoes.appendChild(botaoExcluir);

        item.append(nome, objetivo, atualizacao, acoes);

        listaAlunos.appendChild(item);
    });
}

// Pesquisa alunos pelo nome
function buscarAlunos() {
    const pesquisa = campoBusca.value.toLowerCase().trim();

    const resultado = alunos.filter(aluno =>
        aluno.nome.toLowerCase().includes(pesquisa)
    );

    renderizarAlunos(resultado);
}

// Exclui um aluno
async function excluirAluno(id) {
    const confirmar = confirm("Deseja realmente excluir este aluno?");

    if (!confirmar) return;

    try {
        const resposta = await fetch(`${API_URL}/${id}`, {
            method: "DELETE"
        });

        if (!resposta.ok) {
            throw new Error("Não foi possível excluir o aluno.");
        }

        alert("Aluno excluído com sucesso!");

        await carregarAlunos();

    } catch (erro) {
        console.error("Erro ao excluir aluno:", erro);
        alert("Erro ao excluir aluno.");
    }
}

// Abre a tela de cadastro
function abrirCadastro() {
    window.location.href = "cadastro_aluno.html";
}

// Eventos dos botões
document.getElementById("Cad_aluno")
    .addEventListener("click", abrirCadastro);

document.getElementById("Cad_aluno_vazio")
    .addEventListener("click", abrirCadastro);

campoBusca.addEventListener("input", buscarAlunos);

// Carrega os alunos ao abrir a página
carregarAlunos();
