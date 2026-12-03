
const API_URL = "http://127.0.0.1:5000/api/fichas";

// Botão Cadastrar aluno
document.getElementById("Cad_aluno").addEventListener("click", () => {
    window.location.href = "cadastro_aluno.html";
});

// Botão Gerenciar fichas
document.getElementById("fichas").addEventListener("click", () => {
    window.location.href = "ficha_semanal.html";
});

// Carrega todas as fichas
async function carregarFichas() {
    try {
        const resposta = await fetch(API_URL);

        if (!resposta.ok) {
            throw new Error("Não foi possível carregar as fichas.");
        }

        const fichas = await resposta.json();

        // Ordena da mais recente para a mais antiga
        fichas.sort((a, b) => b.id - a.id);

        renderizarFichas(fichas);

    } catch (erro) {
        console.error("Erro ao carregar fichas:", erro);
    }
}

// Exibe as fichas na Home
function renderizarFichas(fichas) {
    const lista = document.getElementById("lista_alunos");

    // Remove somente as linhas dinâmicas anteriores
    document.querySelectorAll(".ficha_item, .ficha_vazia")
        .forEach(item => item.remove());

    if (fichas.length === 0) {
        const mensagem = document.createElement("p");
        mensagem.classList.add("ficha_vazia");
        mensagem.textContent = "Nenhuma ficha cadastrada ainda.";

        lista.appendChild(mensagem);
        return;
    }

    fichas.forEach(ficha => {
        const item = document.createElement("div");
        item.classList.add("ficha_item");

        // Nome do aluno
        const aluno = document.createElement("h3");
        aluno.textContent = ficha.aluno_nome || "Não informado";

        // Objetivo
        const objetivo = document.createElement("h3");
        objetivo.textContent = "Não informado";

        // Data de cadastro do aluno
        const data = document.createElement("h3");
        data.textContent = ficha.data_cadastro || "Não informado";

        // Adiciona as três informações à linha
        item.append(aluno, objetivo, data);

        lista.appendChild(item);
    });
}

// Busca as fichas ao abrir a Home
carregarFichas();
