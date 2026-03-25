function Login(){

const [usuario,setUsuario] = React.useState("");
const [password,setPassword] = React.useState("");

const enviarLogin = async ()=>{

const respuesta = await fetch("/verificar_login",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
usuario:usuario,
password:password
})
});

const datos = await respuesta.json();

if(datos.estado==="ok"){
window.location.href="/funciones";
}else{
alert("Usuario o contraseña incorrectos");
}

};

return(

<div className="login-container">

<h2>Iniciar sesión</h2>

<input
type="text"
placeholder="Usuario"
onChange={(e)=>setUsuario(e.target.value)}
/>

<input
type="password"
placeholder="Contraseña"
onChange={(e)=>setPassword(e.target.value)}
/>

<button onClick={enviarLogin}>
Ingresar
</button>

</div>

);

}

ReactDOM.createRoot(document.getElementById("root")).render(<Login/>);