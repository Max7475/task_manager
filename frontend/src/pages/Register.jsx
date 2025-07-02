import { useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";


export default function Register (){
    const [formData, setFormData] = useState({
        Nom: "",
        Prenom: "",
        username: "",
        email: "",
        password: "",
    });

    const [error, setError] =  useState("");
    const navigate = useNavigate();

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name] : e.target.value
        });
    };

    const handleRegister = async (e) => {
        e.preventDefault();
        try {
            await axios.post("http://localhost:8000/users/", formData);
            navigate("/");
        } catch(err){
            setError("Echec de l'enregistrement!");
            console.error(err);
        }
    };

    return(
        <div style={{maxWidth: "400px", margin:"0 auto", paddingTop:"50px"}}>
            <h2>Inscription</h2>
            <form onSubmit={handleRegister} >
                <input type="text" name="Nom" placeholder="Nom" value={formData.Nom} onChange={handleChange} required/>
                <input type="text" name="Prenom" placeholder="Prenom" value={formData.Prenom} onChange={handleChange} required/>
                <input type="text" name="username" placeholder="Nom d'utilisateur" value={formData.username} onChange={handleChange} required/>
                <input type="email" name="email" placeholder="email" value={formData.email} onChange={handleChange} required/>
                <input type="password" name="password" placeholder="Mot de passe" value={formData.password} onChange={handleChange} required/>
                {error && <p style={{color: "red"}}>{error} </p>}
                <button type="submit" style={{marginTop: "20px" }}>S'inscrire</button>
            </form>
        </div>
    );
}