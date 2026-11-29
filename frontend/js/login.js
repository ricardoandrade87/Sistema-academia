const API_URL = "http://127.0.0.1:5000";

const confirmBtn = document.getElementById("confirm");
const googleBtn = document.getElementById("google");

confirmBtn.addEventListener("click", async () => {
    const email = document.getElementById("email").value.trim();
    const senha = document.getElementById("senha").value;

    if (!email || !senha) {
        alert("Preencha todos os campos.");
        return;
    }

    confirmBtn.disabled = true;

    try {
        const response = await fetch(`${API_URL}/api/auth/login`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ email, senha }),
        });

        const data = await response.json().catch(() => ({}));

        if (!response.ok) {
            alert(data.erro || "Não foi possível entrar, verifique seu e-mail e senha.");
            return;
        }

        if (data.professor) {
            localStorage.setItem("professorLogado", JSON.stringify(data.professor));
        }

        window.location.href = "./home.html";
    } catch (error) {
        console.error("Erro de rede ao conectar no backend:", error);
        alert("Erro ao conectar com o servidor. Verifique se o Flask está rodando em http://127.0.0.1:5000.");
    } finally {
        confirmBtn.disabled = false;
    }
});

googleBtn.addEventListener("click", () => {
    alert("Login com Google ainda não configurado no backend Flask.");
});