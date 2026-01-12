import { useState } from "react";
import { useNavigate } from "react-router-dom";
import "../App.css";

function Login(){
    const[login,setLogin]=useState({
        username:'',
        password:'',
    });
    const navigate=useNavigate()

    const handleChange=(e)=>{
        const{name,value}=e.target;
        setLogin({...login,[name]:value})
    }
    const handleSubmit=e=>{
        e.preventDefault();
        if(login.username ==="ajay"&& login.password ==="manu"){
            navigate('/home')
        }
        else{
            alert("Invalid username and password")
        }
    }
    return(
        <div className="login-container ">
            <form className="login-form container mt-5 col-md-4" onSubmit={handleSubmit}>
                <h3 className="text-center mb-3">Login</h3>
                <label>Username :</label>
                <input 
                   type="text" 
                   name="username"
                   value={login.username}
                   onChange={handleChange}
                  
                
                
                />
     
                <label>Password :</label>
                <input 
                  type="password"
                  name="password"
                  value={login.password}
                  onChange={handleChange}
                />  

                <button className="btn btn-primary w-100">Login</button>
            </form>
        </div>
    )

}
export default Login;