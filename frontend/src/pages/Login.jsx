import { useState } from "react";
import { useNavigate } from "react-router-dom";
import API from "../api/api"; // Remplace axios par ton instance personnalisée

export default function Login() {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");
    const navigate = useNavigate();
    const handleLogin = async (e) => {
    e.preventDefault();
    try {
        const response = await API.post(  // ✅ Ajouter 'const response ='
            "/token",
            new URLSearchParams({
                username,
                password,
            }),
            {
                headers: {
                    "Content-Type": "application/x-www-form-urlencoded",
                },
            }
        );
        const token = response.data.access_token;
        localStorage.setItem("token", token);
        navigate("/dashboard");
    } catch (err) {
        console.error("Erreur de connexion:", err.response?.data || err.message);
        setError("Nom d'utilisateur ou mot de passe incorrect");
    }
};

    return (
        <div style={{maxWidth: "400px", margin: "0 auto", paddingTop: "50px"}}>
            <h2>Connexion</h2>
            <form onSubmit={handleLogin}>
                <div>
                    <label>Nom d'utilisateur:</label>
                    <input
                        type="text"
                        value={username}
                        onChange={(e) => setUsername(e.target.value)}
                        required
                    />
                </div>
                <div style={{marginTop: "10px"}}>
                    <label>Mot de passe : </label>
                    <input
                        type="password"
                        value={password}
                        onChange={(e) => setPassword(e.target.value)} // Corrigé
                        required
                    />
                </div>
                {error && <p style={{ color: "red"}}>{error}</p>}
                <button style={{ marginTop: "20px"}} type="submit">
                    Se connecter
                </button>
            </form>
        </div>
    );
}