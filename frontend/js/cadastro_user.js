import { auth } from "../firebase/firebase.js";

import {
    createUserWithEmailAndPassword, //cria um usuário a partir do email informado
    updateProfile
} from "https://www.gstatic.com/firebasejs/13.4.0/firebase-auth.js";
const confirm = document.getElementById("confirm");

confirm.addEventListener("click", async () =>{
    const nome = document.getElementById("nome").value.trim();
    const email = document.getElementById("email").value.trim();
    const senha = document.getElementById("senha").value;
    const verif_senha = document.getElementById("confirmar_senha").value;

    if(!nome || !email || !senha || !verif_senha){
        alert("Preencha todos os campos.");
        return;
    }
    if(senha !== verif_senha){
        alert("As senhas não coincidem.");
        return;
    }
    if(senha.length < 8){
        alert("A senha deve conter no mínimo 8 caracteres");
        return;
    }
    try{
        const result = await createUserWithEmailAndPassword( //cria um usuário a partir do email informado
            auth, email, senha
    );
        await updateProfile(result.user,{
            displayName: nome
        }
    );
    alert("Cadastro realizado com sucesso!");
    window.location.href = "./home.html";
    } catch (error){
    console.error(error.code, error.message);
    alert("Não foi possível realizar o cadastro.");
}
});