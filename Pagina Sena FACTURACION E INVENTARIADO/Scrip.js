
const usuarioValido = "admin";
const contraseñaValida = "12345";

document.getElementById("loginForm").addEventListener("submit", function(event) {
    event.preventDefault();
    
    const usuario = document.getElementById("usuario").value;
    const password = document.getElementById("password").value;

    if (usuario === usuarioValido && password === contraseñaValida) {
      
        localStorage.setItem("usuarioActivo", usuario);
        
        window.location.href ="funciones.html";
    } else {
        alert("Usuario o contraseña incorrectos.");
    }
});