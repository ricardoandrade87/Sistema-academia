import { auth } from "../firebase/firebase.js";
import {
    GoogleAuthProvider, //define o google como provedor de login
    signInWithPopup, //abre a janela de autenticação
    signInWithEmailAndPassword //permite o login com email e senha
} from "https://www.gstatic.com/firebasejs/13.4.0/firebase-auth.js";

const google = document.getElementById("google");

const provider = new GoogleAuthProvider();

google.addEventListener("click", async () =>{
    try{
        const result = await signInWithPopup(auth, provider);
        const user = result.user;
        console.log("Usuário detectado: ", user);
        window.location.href = "./home.html";
    } catch (error) {
        console.error(error.code, error.message);
        alert("Erro ao realizar o login: " + error.code);
    }
});

const confirm = document.getElementById("confirm");

confirm.addEventListener("click", async () => {
    const email = document.getElementById("email").value.trim();
    const senha = document.getElementById("senha").value;
    if(!email || !senha){
        alert("Preencha todos os campos.");
        return;
    }
    try{
        const result = await signInWithEmailAndPassword( //procura email e senha já registrados
            auth, email, senha
        );
        console.log("Usuário detectado: ", result.user);
        window.Location.href = "./home.html";
    } catch (error){
        console.error(error.code);

        alert("não foi possível entrar, verifique seu email e senha.")
    }
});