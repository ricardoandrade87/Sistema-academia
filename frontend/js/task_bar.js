document.addEventListener("DOMContentLoaded", () => {
    const btnSair = document.getElementById("sair");

    if (btnSair) {
        btnSair.addEventListener("click", () => {
            if(!window.confirm("Deseja realmente sair?")){
                return;
            }
            localStorage.removeItem("professorLogado");
            window.location.href = "login.html";
        });
    }
});