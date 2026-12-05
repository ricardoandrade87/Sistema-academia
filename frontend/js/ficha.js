
const API_URL = "http://127.0.0.1:5000/api";

const listaDados = document.getElementById("lista_dados");
const listaVazia = document.getElementById("lista_vazia");
const contadorAlunos = document.getElementById("contador_alunos");
const campoBusca = document.getElementById("campo_busca");

let alunos = [];
let fichas = [];

// Busca os alunos e as fichas no backend
async function carregarDados() {
    try {
        const [respostaAlunos, respostaFichas] = await Promise.all([
            fetch(`${API_URL}/alunos`),
            fetch(`${API_URL}/fichas`)
        ]);

        if (!respostaAlunos.ok || !respostaFichas.ok) {
            throw new Error("Não foi possível carregar os dados.");
        }

        alunos = await respostaAlunos.json();
        fichas = await respostaFichas.json();

        renderizarAlunos(alunos);

    } catch (erro) {
        console.error("Erro ao carregar alunos e fichas:", erro);

        listaDados.innerHTML = "";
        listaVazia.style.display = "flex";
        listaVazia.querySelector("h2").textContent = "Erro ao carregar dados";
        listaVazia.querySelector("p").textContent =
            "Verifique se o servidor está funcionando e tente novamente.";
        contadorAlunos.textContent = "Indisponível";
    }
}

// Conta quantas fichas cada aluno possui
function contarFichas(alunoId) {
    return fichas.filter(ficha => ficha.aluno_id === alunoId).length;
}

// Monta a listagem de alunos
function renderizarAlunos(lista) {
    listaDados.innerHTML = "";
    contadorAlunos.textContent =
        `${lista.length} ${lista.length === 1 ? "aluno" : "alunos"}`;

    if (lista.length === 0) {
        listaVazia.style.display = "flex";

        const titulo = listaVazia.querySelector("h2");
        const descricao = listaVazia.querySelector("p");

        if (alunos.length === 0) {
            titulo.textContent = "Nenhum aluno cadastrado";
            descricao.textContent =
                "Cadastre um aluno para começar a criar fichas de treino.";
        } else {
            titulo.textContent = "Nenhum aluno encontrado";
            descricao.textContent =
                "Tente pesquisar usando outro nome.";
        }

        return;
    }

    listaVazia.style.display = "none";

    lista.forEach(aluno => {
        const quantidade = contarFichas(aluno.id);

        const linha = document.createElement("div");
        linha.classList.add("linha_ficha");

        const nome = document.createElement("span");
        nome.textContent = aluno.nome;

        const total = document.createElement("span");
        total.textContent =
            `${quantidade} ${quantidade === 1 ? "ficha" : "fichas"}`;

        const botao = document.createElement("button");
        botao.classList.add("acao_ficha");

        const icone = document.createElement("i");
        icone.setAttribute(
            "data-lucide",
            quantidade > 0 ? "pencil" : "plus"
        );

        const texto = document.createElement("span");
        texto.textContent =
            quantidade > 0 ? "Gerenciar fichas" : "Criar ficha";

        botao.append(icone, texto);

        botao.addEventListener("click", () => {
            abrirFichasDoAluno(aluno.id);
        });

        linha.append(nome, total, botao);
        listaDados.appendChild(linha);
    });

    if (window.lucide) {
        window.lucide.createIcons();
    }
}

// Abre a tela individual do aluno
function abrirFichasDoAluno(alunoId) {
    window.location.href =
        `fichas_aluno.html?aluno_id=${encodeURIComponent(alunoId)}`;
}

// Busca somente pelo nome do aluno
campoBusca.addEventListener("input", () => {
    const termo = campoBusca.value.trim().toLowerCase();

    const alunosFiltrados = alunos.filter(aluno =>
        aluno.nome.toLowerCase().includes(termo)
    );

    renderizarAlunos(alunosFiltrados);
});

// Inicializa a página
carregarDados();
