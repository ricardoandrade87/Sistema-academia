
const API_URL = "http://127.0.0.1:5000/api";

// Identifica o aluno pela URL
const parametros = new URLSearchParams(window.location.search);
const alunoId = Number(parametros.get("aluno_id"));

// Elementos da página
const nomeAluno = document.getElementById("nome_aluno");
const listaFichas = document.getElementById("lista_fichas");
const fichasVazias = document.getElementById("fichas_vazias");

const formularioFicha = document.getElementById("formulario_ficha");
const formCriarFicha = document.getElementById("form_criar_ficha");

const btnNovaFicha = document.getElementById("btn_nova_ficha");
const btnPrimeiraFicha = document.getElementById("btn_primeira_ficha");
const btnVoltar = document.getElementById("btn_voltar");
const btnCancelarFicha = document.getElementById("cancelar_ficha");

const campoNome = document.getElementById("nome_ficha");
const campoDia = document.getElementById("dia_semana");
const campoConteudo = document.getElementById("conteudo_ficha");
const campoObservacoes = document.getElementById("observacoes_ficha");

let fichas = [];
let fichaAbertaId = null;

// Exibe mensagens simples ao usuário
function mostrarMensagem(mensagem) {
    alert(mensagem);
}

// Realiza requisições e trata erros da API
async function requisicao(url, opcoes = {}) {
    const resposta = await fetch(url, opcoes);

    const dados = await resposta.json().catch(() => ({}));

    if (!resposta.ok) {
        throw new Error(
            dados.erro || dados.mensagem || "Não foi possível concluir a operação."
        );
    }

    return dados;
}

// Carrega os dados do aluno
async function carregarAluno() {
    try {
        const aluno = await requisicao(`${API_URL}/alunos/${alunoId}`);
        nomeAluno.textContent = aluno.nome;

    } catch (erro) {
        console.error("Erro ao carregar aluno:", erro);
        nomeAluno.textContent = "Aluno não encontrado";
        mostrarMensagem(erro.message);
    }
}

// Carrega as fichas do aluno
async function carregarFichas() {
    try {
        fichas = await requisicao(`${API_URL}/fichas/aluno/${alunoId}`);
        renderizarFichas();

    } catch (erro) {
        console.error("Erro ao carregar fichas:", erro);
        listaFichas.innerHTML = "";
        fichasVazias.hidden = false;

        fichasVazias.querySelector("h2").textContent =
            "Erro ao carregar fichas";

        fichasVazias.querySelector("p").textContent =
            "Verifique sua conexão com o servidor e tente novamente.";
    }
}

// Mostra ou esconde o formulário de criação
function abrirFormulario() {
    formularioFicha.hidden = false;
    campoNome.focus();
}

function fecharFormulario() {
    formularioFicha.hidden = true;
    formCriarFicha.reset();
}

// Cria uma nova ficha
async function criarFicha(evento) {
    evento.preventDefault();

    const dados = {
        aluno_id: alunoId,
        nome: campoNome.value.trim(),
        dia_semana: campoDia.value,
        conteudo: campoConteudo.value.trim(),
        observacoes: campoObservacoes.value.trim()
    };

    if (!dados.nome || !dados.dia_semana || !dados.conteudo) {
        mostrarMensagem("Preencha o nome, o dia e o conteúdo da ficha.");
        return;
    }

    try {
        await requisicao(`${API_URL}/fichas`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(dados)
        });

        mostrarMensagem("Ficha criada com sucesso!");
        fecharFormulario();
        await carregarFichas();

    } catch (erro) {
        console.error("Erro ao criar ficha:", erro);
        mostrarMensagem(erro.message);
    }
}

// Cria um elemento de texto seguro
function criarTexto(tag, classe, texto) {
    const elemento = document.createElement(tag);
    elemento.className = classe;
    elemento.textContent = texto;
    return elemento;
}


function imprimirFicha(ficha) {
    // Cria uma área exclusiva para impressão
    const documento = document.createElement("section");
    documento.id = "documento-impressao";

    // Cabeçalho
    const academia = criarTexto("h1", "", "STYLLU ACADEMIA");
    const titulo = criarTexto("h2", "", "FICHA DE TREINO");

    // Informações do aluno e da ficha
    const aluno = criarTexto("p", "", `Aluno: ${nomeAluno.textContent}`);
    const nome = criarTexto("p", "", `Ficha: ${ficha.nome}`);
    const dia = criarTexto("p", "", `Dia: ${ficha.dia_semana}`);

    // Conteúdo do treino
    const tituloConteudo = criarTexto("h3", "", "CONTEÚDO DO TREINO");
    const conteudo = criarTexto(
        "p",
        "impressao-conteudo",
        ficha.conteudo || "Nenhum conteúdo cadastrado."
    );

    documento.append(
        academia,
        titulo,
        aluno,
        nome,
        dia,
        tituloConteudo,
        conteudo
    );

    // Observações, caso existam
    if (ficha.observacoes) {
        const tituloObservacoes = criarTexto(
            "h3",
            "",
            "OBSERVAÇÕES"
        );

        const observacoes = criarTexto(
            "p",
            "impressao-observacoes",
            ficha.observacoes
        );

        documento.append(tituloObservacoes, observacoes);
    }

    // Assinatura
    const assinatura = document.createElement("div");
    assinatura.className = "impressao-assinatura";

    const linha = document.createElement("div");
    const textoAssinatura = criarTexto(
        "p",
        "",
        "Assinatura do professor"
    );

    assinatura.append(linha, textoAssinatura);
    documento.appendChild(assinatura);

    // Adiciona o documento à página
    document.body.appendChild(documento);

    // Remove a área de impressão depois que a impressão terminar
    window.addEventListener("afterprint", () => {
        documento.remove();
    }, { once: true });

    window.print();
}


// Abre ou fecha uma ficha
function alternarFicha(fichaId) {
    fichaAbertaId = fichaAbertaId === fichaId ? null : fichaId;
    renderizarFichas();
}

// Renderiza todas as fichas
function renderizarFichas() {
    listaFichas.innerHTML = "";

    if (fichas.length === 0) {
        fichasVazias.hidden = false;
        return;
    }

    fichasVazias.hidden = true;

    fichas.forEach(ficha => {
        const item = document.createElement("article");
        item.className = "ficha_item";

        const cabecalho = document.createElement("div");
        cabecalho.className = "ficha_cabecalho";

        const identificacao = document.createElement("div");
        identificacao.className = "ficha_identificacao";

        const titulo = criarTexto("h3", "", ficha.nome);
        const dia = criarTexto("span", "", ficha.dia_semana);

        identificacao.append(titulo, dia);

        const icone = document.createElement("i");
        icone.setAttribute(
            "data-lucide",
            fichaAbertaId === ficha.id ? "chevron-up" : "chevron-down"
        );

        cabecalho.append(identificacao, icone);

        cabecalho.addEventListener("click", () => {
            alternarFicha(ficha.id);
        });

        item.appendChild(cabecalho);

        if (fichaAbertaId === ficha.id) {
            const corpo = document.createElement("div");
            corpo.className = "ficha_conteudo";

            const texto = criarTexto(
                "p",
                "ficha_texto",
                ficha.conteudo || "Nenhum conteúdo cadastrado."
            );

            corpo.appendChild(texto);

            if (ficha.observacoes) {
                const observacoes = criarTexto(
                    "p",
                    "ficha_observacoes",
                    `Observações: ${ficha.observacoes}`
                );

                corpo.appendChild(observacoes);
            }

            const editor = document.createElement("textarea");
            editor.className = "ficha_editor";
            editor.value = ficha.conteudo || "";
            editor.hidden = true;

            corpo.appendChild(editor);

            const acoes = document.createElement("div");
            acoes.className = "acoes_ficha";

            const btnEditar = document.createElement("button");
            btnEditar.className = "btn_editar_ficha";
            btnEditar.textContent = "Editar";

            const btnExcluir = document.createElement("button");
            btnExcluir.className = "btn_excluir_ficha";
            btnExcluir.textContent = "Excluir ficha";

            const btnImprimir = document.createElement("button");
            btnImprimir.className = "btn_imprimir_ficha";
            btnImprimir.textContent = "Imprimir";

            btnImprimir.addEventListener("click", () => {
                imprimirFicha(ficha);
            });

            btnExcluir.addEventListener("click", () => {
                excluirFicha(ficha);
            });

            const btnSalvar = document.createElement("button");
            btnSalvar.className = "btn_salvar_ficha";
            btnSalvar.textContent = "Salvar";
            btnSalvar.hidden = true;

            const btnCancelar = document.createElement("button");
            btnCancelar.className = "btn_cancelar_edicao";
            btnCancelar.textContent = "Cancelar";
            btnCancelar.hidden = true;

            btnEditar.addEventListener("click", () => {
                texto.hidden = true;
                editor.hidden = false;

                if (ficha.observacoes) {
                    corpo.querySelector(".ficha_observacoes").hidden = true;
                }

                btnEditar.hidden = true;
                btnSalvar.hidden = false;
                btnCancelar.hidden = false;

                btnExcluir.hidden = true;

                editor.focus();
            });

            btnCancelar.addEventListener("click", () => {
                renderizarFichas();
            });

            btnSalvar.addEventListener("click", async () => {
                await salvarEdicao(ficha, editor.value);
            });

            acoes.append(btnEditar, btnSalvar, btnCancelar, btnExcluir, btnImprimir);
            corpo.appendChild(acoes);

            item.appendChild(corpo);
        }

        listaFichas.appendChild(item);
    });

    if (window.lucide) {
        window.lucide.createIcons();
    }
}

// Salva alterações no conteúdo da ficha
async function salvarEdicao(ficha, novoConteudo) {
    const conteudo = novoConteudo.trim();

    if (!conteudo) {
        mostrarMensagem("O conteúdo da ficha não pode ficar vazio.");
        return;
    }

    try {
        await requisicao(`${API_URL}/fichas/${ficha.id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                nome: ficha.nome,
                dia_semana: ficha.dia_semana,
                conteudo: conteudo,
                observacoes: ficha.observacoes || ""
            })
        });

        mostrarMensagem("Ficha atualizada com sucesso!");
        await carregarFichas();
        fichaAbertaId = ficha.id;
        renderizarFichas();

    } catch (erro) {
        console.error("Erro ao atualizar ficha:", erro);
        mostrarMensagem(erro.message);
    }
}

// Exclui uma ficha de treino
async function excluirFicha(ficha) {
    const confirmar = confirm(
        `Tem certeza que deseja excluir a ficha "${ficha.nome}"? Esta ação não poderá ser desfeita.`
    );

    if (!confirmar) {
        return;
    }

    try {
        await requisicao(`${API_URL}/fichas/${ficha.id}`, {
            method: "DELETE"
        });

        fichaAbertaId = null;

        mostrarMensagem("Ficha excluída com sucesso!");

        await carregarFichas();

    } catch (erro) {
        console.error("Erro ao excluir ficha:", erro);
        mostrarMensagem(erro.message);
    }
}

// Eventos dos botões
btnNovaFicha.addEventListener("click", abrirFormulario);
btnPrimeiraFicha.addEventListener("click", abrirFormulario);
btnCancelarFicha.addEventListener("click", fecharFormulario);

formCriarFicha.addEventListener("submit", criarFicha);

btnVoltar.addEventListener("click", () => {
    window.location.href = "ficha_semanal.html";
});

// Inicialização
async function iniciarPagina() {
    if (!Number.isInteger(alunoId) || alunoId <= 0) {
        nomeAluno.textContent = "Aluno inválido";
        mostrarMensagem("Não foi possível identificar o aluno.");
        return;
    }

    await carregarAluno();
    await carregarFichas();
}

iniciarPagina();
