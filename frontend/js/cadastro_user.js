const API_URL = "http://127.0.0.1:5000";

const confirmBtn = document.getElementById("confirm");

confirmBtn.addEventListener("click", async () => {
    const nome = document.getElementById("nome").value.trim();
    const email = document.getElementById("email").value.trim();
    const senha = document.getElementById("senha").value;
    const confirmarSenha = document.getElementById("confirmar_senha").value;

    if (!nome || !email || !senha || !confirmarSenha) {
        alert("Preencha todos os campos.");
        return;
    }

    if (senha.length < 8) {
        alert("A senha deve ter pelo menos 8 caracteres.");
        return;
    }

    if (senha !== confirmarSenha) {
        alert("As senhas não coincidem.");
        return;
    }

    confirmBtn.disabled = true;

    try {
        const response = await fetch(`${API_URL}/api/auth/register`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ email, senha }),
        });

        const data = await response.json().catch(() => ({}));

        if (!response.ok) {
            alert(data.erro || "Não foi possível realizar o cadastro.");
            return;
        }

        if (data.professor) {
            localStorage.setItem("professorLogado", JSON.stringify(data.professor));
        }

        alert(data.mensagem || "Cadastro realizado com sucesso!");
        window.location.href = "./home.html";
    } catch (error) {
        console.error("Erro ao conectar no backend:", error);
        alert("Erro ao conectar com o servidor Flask em http://127.0.0.1:5000.");
    } finally {
        confirmBtn.disabled = false;
    }
});