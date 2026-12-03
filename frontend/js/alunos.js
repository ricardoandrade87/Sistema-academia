
const API_URL = "http://127.0.0.1:5000/api/alunos";

document.addEventListener("DOMContentLoaded", () => {

    // ==========================================
    // ELEMENTOS DO HTML
    // ==========================================

    const listaAlunos = document.getElementById("lista_alunos");
    const contadorAlunos = document.getElementById("contador_alunos");
    const listaVazia = document.getElementById("lista_vazia");
    const campoBusca = document.getElementById("buscar_aluno");

    // Modal de cadastro
    const tela = document.getElementById("tela");
    const fechar = document.getElementById("fechar");
    const btnCadastrar = document.getElementById("confirm");

    // Campos do cadastro
    const campoNome = document.getElementById("nome");
    const campoNascimento = document.getElementById("nasc");
    const campoAltura = document.getElementById("alt");
    const campoPeso = document.getElementById("peso");

    // Botões que abrem o cadastro
    const botoesCadastro = document.querySelectorAll(".cadastro");

    let alunos = [];


    // ==========================================
    // ABRIR E FECHAR MODAL
    // ==========================================

    function abrirCadastro() {
        tela.classList.add("ativo");
    }

    function fecharCadastro() {
        tela.classList.remove("ativo");
    }

    botoesCadastro.forEach(botao => {
        botao.addEventListener("click", abrirCadastro);
    });

    fechar.addEventListener("click", fecharCadastro);


    // ==========================================
    // CARREGAR ALUNOS DO BACKEND
    // ==========================================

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


    // ==========================================
    // FORMATAR DATA
    // ==========================================

    function formatarData(data) {

        if (!data) {
            return "Não informado";
        }

        const partes = data.split("-");

        if (partes.length !== 3) {
            return data;
        }

        return `${partes[2]}/${partes[1]}/${partes[0]}`;
    }


    // ==========================================
    // RENDERIZAR ALUNOS NA TELA
    // ==========================================

    function renderizarAlunos(lista) {

        // Remove somente os registros anteriores.
        // Não apaga o cabeçalho nem as colunas.
        document.querySelectorAll(".aluno_item").forEach(item => {
            item.remove();
        });

        // Atualiza o contador
        contadorAlunos.textContent =
            `${lista.length} ${lista.length === 1 ? "aluno" : "alunos"}`;

        // Controla o estado vazio
        if (lista.length === 0) {

            listaVazia.style.display = "flex";

            const titulo = listaVazia.querySelector("h2");
            const descricao = listaVazia.querySelector("p");
            const botao = document.getElementById("Cad_aluno_vazio");

            if (alunos.length === 0) {
                titulo.textContent = "Nenhum aluno cadastrado";
                descricao.textContent =
                    "Ainda não há alunos cadastrados. Cadastre um aluno para começar a gerenciar suas fichas de treino.";

                botao.style.display = "flex";

            } else {
                titulo.textContent = "Nenhum aluno encontrado";
                descricao.textContent =
                    "Não encontramos alunos com esse nome. Tente outra pesquisa.";

                botao.style.display = "none";
            }

            return;

        } else {
            listaVazia.style.display = "none";
        }

        // Cria os registros
        lista.forEach(aluno => {

            const item = document.createElement("div");
            item.classList.add("aluno_item");

            const nome = document.createElement("span");
            nome.textContent = aluno.nome;

            const objetivo = document.createElement("span");
            objetivo.textContent = "Não informado";

            const dataCadastro = document.createElement("span");
            dataCadastro.textContent = formatarData(aluno.data_cadastro);

            const acoes = document.createElement("div");
            acoes.classList.add("acoes_aluno");

            const botaoExcluir = document.createElement("button");
            botaoExcluir.type = "button";
            botaoExcluir.textContent = "Excluir";

            botaoExcluir.addEventListener("click", () => {
                excluirAluno(aluno.id);
            });

            acoes.appendChild(botaoExcluir);

            item.append(nome, objetivo, dataCadastro, acoes);

            // Insere o aluno antes do estado vazio.
            listaAlunos.insertBefore(item, listaVazia);
        });

        // Atualiza os ícones, se necessário
        if (window.lucide) {
            window.lucide.createIcons();
        }
    }


    // ==========================================
    // PESQUISAR ALUNOS
    // ==========================================

    function buscarAlunos() {

        const pesquisa = campoBusca.value.toLowerCase().trim();

        const resultado = alunos.filter(aluno =>
            aluno.nome.toLowerCase().includes(pesquisa)
        );

        renderizarAlunos(resultado);
    }

    campoBusca.addEventListener("input", buscarAlunos);


    // ==========================================
    // CADASTRAR ALUNO NO BACKEND
    // ==========================================

    async function cadastrarAluno() {

        const nome = campoNome.value.trim();
        const nascimento = campoNascimento.value;

        const altura = campoAltura.value.trim();
        const peso = campoPeso.value.trim();

        // Validação básica
        if (!nome || !nascimento) {
            alert("Preencha o nome e a data de nascimento.");
            return;
        }

        if (altura !== "" && Number(altura) <= 0) {
            alert("Informe uma altura válida.");
            return;
        }

        if (peso !== "" && Number(peso) <= 0) {
            alert("Informe um peso válido.");
            return;
        }

        // Dados enviados para o Flask
        const dadosAluno = {
            nome: nome,
            data_nascimento: nascimento,
            altura: altura === "" ? null : Number(altura),
            peso: peso === "" ? null : Number(peso)
        };

        try {

            btnCadastrar.disabled = true;

            const resposta = await fetch(API_URL, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(dadosAluno)
            });

            if (!resposta.ok) {
                const erro = await resposta.json().catch(() => ({}));

                throw new Error(
                    erro.erro || erro.mensagem || "Não foi possível cadastrar o aluno."
                );
            }

            alert("Aluno cadastrado com sucesso!");

            // Limpa os campos
            campoNome.value = "";
            campoNascimento.value = "";
            campoAltura.value = "";
            campoPeso.value = "";

            // Fecha o modal
            fecharCadastro();

            // Atualiza a lista
            await carregarAlunos();

        } catch (erro) {

            console.error("Erro ao cadastrar aluno:", erro);
            alert(erro.message);

        } finally {
            btnCadastrar.disabled = false;
        }
    }

    btnCadastrar.addEventListener("click", cadastrarAluno);


    // ==========================================
    // EXCLUIR ALUNO
    // ==========================================

    async function excluirAluno(id) {

        const confirmar = confirm(
            "Deseja realmente excluir este aluno? Essa ação também excluirá suas fichas de treino."
        );

        if (!confirmar) {
            return;
        }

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


    // ==========================================
    // INICIALIZAÇÃO
    // ==========================================

    carregarAlunos();

});
