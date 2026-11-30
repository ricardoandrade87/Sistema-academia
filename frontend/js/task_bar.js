document.addEventListener("DOMContentLoaded", () => {
    const btnSair = document.getElementById("sair");

    if (btnSair) {
        btnSair.addEventListener("click", () => {
            localStorage.removeItem("professorLogado");
            window.location.href = "login.html";
        });
    }
});