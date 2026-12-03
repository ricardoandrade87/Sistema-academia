
document.addEventListener("DOMContentLoaded", () => {

    // Navegação da barra lateral
    const paginas = {
        home: "home.html",
        alunos_btn: "alunos.html",
        Fichas: "ficha_semanal.html"
    };

    Object.entries(paginas).forEach(([id, destino]) => {
        const botao = document.getElementById(id);

        if (botao) {
            botao.addEventListener("click", () => {
                window.location.href = destino;
            });
        }
    });

    // Botão Sair
    const btnSair = document.getElementById("sair");

    if (btnSair) {
        btnSair.addEventListener("click", () => {
            if (!window.confirm("Deseja realmente sair?")) {
                return;
            }

            localStorage.removeItem("professorLogado");
            window.location.href = "login.html";
        });
    }

});
