
document.addEventListener("DOMContentLoaded", () => {

    // ELEMENTOS DO HTML
    const lista = document.getElementById("lista_alunos");
    const total = document.getElementById("total");
    const pesquisa = document.getElementById("pesquisa");
    const painel = document.getElementById("painel-ficha");
    const novaFicha = document.getElementById("nv_ficha");

    // DADOS FICTÍCIOS
    const fichas = [
        {
            id: 1,
            nome: "Lucas Almeida",
            objetivo: "Hipertrofia",
            exercicios: [
                { nome: "Supino reto", series: 4, repeticoes: 12 },
                { nome: "Agachamento", series: 3, repeticoes: 10 }
            ]
        },
        {
            id: 2,
            nome: "Mariana Costa",
            objetivo: "Emagrecimento",
            exercicios: [
                { nome: "Leg Press", series: 3, repeticoes: 15 },
                { nome: "Remada baixa", series: 3, repeticoes: 12 }
            ]
        },
        {
            id: 3,
            nome: "Rafael Souza",
            objetivo: "Condicionamento",
            exercicios: []
        }
    ];

    let fichaSelecionada = null;

    // CRIAR ÍCONE LUCIDE
    function criarIcone(tipo) {
        const icone = document.createElement("i");
        icone.setAttribute("data-lucide", tipo);
        return icone;
    }

    function atualizarIcones() {
        if (window.lucide) {
            lucide.createIcons();
        }
    }

    // ESTADO VAZIO DO PAINEL DIREITO
    function mostrarEstadoVazio() {
        painel.innerHTML = `
            <div class="estado-vazio">

                <div class="icone-vazio">
                    <i data-lucide="file-search"></i>
                </div>

                <h2>Nenhuma ficha selecionada</h2>

                <p>
                    Selecione uma ficha na lista à esquerda
                    para visualizar seus detalhes ou crie
                    uma nova ficha de treino.
                </p>

                <button class="btn-criar-ficha" type="button">
                    <i data-lucide="plus"></i>
                    <span>Nova ficha</span>
                </button>

            </div>
        `;

        const botaoCriar = painel.querySelector(".btn-criar-ficha");

        botaoCriar.addEventListener("click", () => {
            abrirFormulario();
        });

        atualizarIcones();
    }

    // LISTA DE FICHAS
    function mostrarFichas() {
        lista.innerHTML = "";

        const filtro = pesquisa.value.trim().toLowerCase();

        const filtradas = fichas.filter(ficha =>
            ficha.nome.toLowerCase().includes(filtro)
        );

        total.textContent = `Total: ${fichas.length}`;

        if (filtradas.length === 0) {
            lista.textContent = fichas.length === 0
                ? "Nenhuma ficha cadastrada."
                : "Nenhuma ficha encontrada.";
            return;
        }

        filtradas.forEach(ficha => {

            const botao = document.createElement("button");
            botao.type = "button";
            botao.classList.add("card-ficha");

            if (fichaSelecionada === ficha.id) {
                botao.classList.add("ativo");
            }

            const info = document.createElement("div");
            info.classList.add("info-ficha");

            const nome = document.createElement("h3");
            nome.textContent = ficha.nome;

            const objetivo = document.createElement("p");
            objetivo.textContent = ficha.objetivo;

            const icone = criarIcone("chevron-right");
            icone.classList.add("icone-ficha");

            info.append(nome, objetivo);
            botao.append(info, icone);

            botao.addEventListener("click", () => {
                fichaSelecionada = ficha.id;

                mostrarFichas();
                mostrarDetalhesFicha(ficha);
            });

            lista.appendChild(botao);
        });

        atualizarIcones();
    }

    // EXIBIR DETALHES DA FICHA
    function mostrarDetalhesFicha(ficha) {
        painel.innerHTML = "";

        const container = document.createElement("div");
        container.classList.add("detalhes-ficha");

        const cabecalho = document.createElement("div");
        cabecalho.classList.add("cabecalho-ficha");

        const titulo = document.createElement("h2");
        titulo.textContent = "Ficha de Treino";

        const nome = document.createElement("h3");
        nome.textContent = ficha.nome;

        const objetivo = document.createElement("p");
        objetivo.textContent = `Objetivo: ${ficha.objetivo}`;

        cabecalho.append(titulo, nome, objetivo);

        // ÁREA DE EXERCÍCIOS
        const area = document.createElement("div");
        area.classList.add("area-exercicios");

        const subtitulo = document.createElement("h3");
        subtitulo.textContent = "Exercícios";

        const listaExercicios = document.createElement("div");
        listaExercicios.classList.add("lista-exercicios");

        if (ficha.exercicios.length === 0) {
            listaExercicios.textContent =
                "Nenhum exercício adicionado.";
        } else {
            ficha.exercicios.forEach(exercicio => {

                const item = document.createElement("div");
                item.classList.add("exercicio");

                const nomeExercicio = document.createElement("h4");
                nomeExercicio.textContent = exercicio.nome;

                const detalhes = document.createElement("p");
                detalhes.textContent =
                    `${exercicio.series} séries × ${exercicio.repeticoes} repetições`;

                item.append(nomeExercicio, detalhes);
                listaExercicios.appendChild(item);
            });
        }

        area.append(subtitulo, listaExercicios);

        // CONTAINER DOS BOTÕES
        const acoes = document.createElement("div");
        acoes.classList.add("acoes-ficha");

        // BOTÃO EDITAR
        const editar = document.createElement("button");
        editar.type = "button";
        editar.classList.add("btn-editar");

        const iconeEditar = criarIcone("pencil");

        const textoEditar = document.createElement("span");
        textoEditar.textContent = "Editar ficha";

        editar.append(iconeEditar, textoEditar);

        editar.addEventListener("click", () => {
            abrirFormulario(ficha);
        });

        // BOTÃO EXCLUIR
        const excluir = document.createElement("button");
        excluir.type = "button";
        excluir.classList.add("btn-excluir");

        const iconeExcluir = criarIcone("trash-2");

        const textoExcluir = document.createElement("span");
        textoExcluir.textContent = "Excluir ficha";

        excluir.append(iconeExcluir, textoExcluir);

        excluir.addEventListener("click", () => {

            const confirmar = window.confirm(
                `Deseja realmente excluir a ficha de ${ficha.nome}?`
            );

            if (!confirmar) return;

            const indice = fichas.findIndex(
                item => item.id === ficha.id
            );

            if (indice === -1) return;

            fichas.splice(indice, 1);

            fichaSelecionada = null;

            mostrarFichas();
            mostrarEstadoVazio();
        });

        acoes.append(editar, excluir);

        container.append(cabecalho, area, acoes);
        painel.appendChild(container);

        atualizarIcones();
    }

    // FORMULÁRIO DE CRIAÇÃO E EDIÇÃO
    function abrirFormulario(ficha = null) {
        painel.innerHTML = "";

        const criando = ficha === null;

        const form = document.createElement("form");
        form.classList.add("form-editar");

        const titulo = document.createElement("h2");
        titulo.textContent = criando
            ? "Nova Ficha"
            : `Editar ficha: ${ficha.nome}`;

        form.appendChild(titulo);

        let inputNome = null;

        // NOME DO ALUNO
        if (criando) {
            const labelNome = document.createElement("label");
            labelNome.textContent = "Nome do aluno";

            inputNome = document.createElement("input");
            inputNome.type = "text";
            inputNome.placeholder = "Nome do aluno";
            inputNome.required = true;

            form.append(labelNome, inputNome);
        }

        // OBJETIVO
        const labelObjetivo = document.createElement("label");
        labelObjetivo.textContent = "Objetivo";

        const inputObjetivo = document.createElement("input");
        inputObjetivo.type = "text";
        inputObjetivo.placeholder = "Objetivo do treino";
        inputObjetivo.value = ficha?.objetivo || "";
        inputObjetivo.required = true;

        form.append(labelObjetivo, inputObjetivo);

        // CONTAINER DOS EXERCÍCIOS
        const campos = document.createElement("div");
        campos.classList.add("campos-exercicios");

        function adicionarCampoExercicio(exercicio = {}) {

            const grupo = document.createElement("div");
            grupo.classList.add("editar-exercicio");

            const nome = document.createElement("input");
            nome.classList.add("campo-nome");
            nome.placeholder = "Nome do exercício";
            nome.value = exercicio.nome || "";
            nome.required = true;

            const series = document.createElement("input");
            series.classList.add("campo-series");
            series.type = "number";
            series.min = "1";
            series.placeholder = "Séries";
            series.value = exercicio.series ?? 3;
            series.required = true;

            const repeticoes = document.createElement("input");
            repeticoes.classList.add("campo-repeticoes");
            repeticoes.type = "number";
            repeticoes.min = "1";
            repeticoes.placeholder = "Repetições";
            repeticoes.value = exercicio.repeticoes ?? 12;
            repeticoes.required = true;

            // REMOVER EXERCÍCIO
            const remover = document.createElement("button");
            remover.type = "button";
            remover.textContent = "Remover exercício";
            remover.classList.add("btn-secundario");

            remover.addEventListener("click", () => {
                grupo.remove();
            });

            grupo.append(nome, series, repeticoes, remover);
            campos.appendChild(grupo);
        }

        // CARREGA EXERCÍCIOS EXISTENTES
        if (!criando) {
            ficha.exercicios.forEach(adicionarCampoExercicio);
        }

        // ADICIONAR EXERCÍCIO
        const adicionar = document.createElement("button");
        adicionar.type = "button";
        adicionar.textContent = "+ Adicionar exercício";
        adicionar.classList.add("btn-secundario");

        adicionar.addEventListener("click", () => {
            adicionarCampoExercicio();
        });

        // SALVAR
        const salvar = document.createElement("button");
        salvar.type = "submit";
        salvar.classList.add("btn-editar");
        salvar.textContent = criando
            ? "Criar ficha"
            : "Salvar alterações";

        // CANCELAR
        const cancelar = document.createElement("button");
        cancelar.type = "button";
        cancelar.classList.add("btn-secundario");
        cancelar.textContent = "Cancelar";

        cancelar.addEventListener("click", () => {

            if (criando) {
                const anterior = fichas.find(
                    item => item.id === fichaSelecionada
                );

                if (anterior) {
                    mostrarDetalhesFicha(anterior);
                } else {
                    mostrarEstadoVazio();
                }
            } else {
                mostrarDetalhesFicha(ficha);
            }
        });

        form.append(campos, adicionar, salvar, cancelar);

        // SALVAR DADOS
        form.addEventListener("submit", event => {
            event.preventDefault();

            const grupos = campos.querySelectorAll(
                ".editar-exercicio"
            );

            const exercicios = Array.from(grupos).map(grupo => ({
                nome: grupo.querySelector(".campo-nome").value.trim(),
                series: Number(
                    grupo.querySelector(".campo-series").value
                ),
                repeticoes: Number(
                    grupo.querySelector(".campo-repeticoes").value
                )
            }));

            if (criando) {

                const nova = {
                    id: Math.max(0, ...fichas.map(f => f.id)) + 1,
                    nome: inputNome.value.trim(),
                    objetivo: inputObjetivo.value.trim(),
                    exercicios: exercicios
                };

                fichas.push(nova);
                fichaSelecionada = nova.id;

                pesquisa.value = "";

                mostrarFichas();
                mostrarDetalhesFicha(nova);

            } else {

                ficha.objetivo = inputObjetivo.value.trim();
                ficha.exercicios = exercicios;

                mostrarFichas();
                mostrarDetalhesFicha(ficha);
            }
        });

        painel.appendChild(form);
    }

    // PESQUISA
    pesquisa.addEventListener("input", mostrarFichas);

    // BOTÃO NOVA FICHA
    novaFicha.addEventListener("click", () => {
        abrirFormulario();
    });

    // INICIALIZAÇÃO
    mostrarFichas();
    mostrarEstadoVazio();

});
