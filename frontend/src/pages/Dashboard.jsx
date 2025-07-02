import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";


export default function Dashboard() {
    const [tasks, setTasks] = useState([]);
    const [comments, setComments] = useState([]);
    const [error, setError] = useState("");
    const navigate = useNavigate();

    useEffect(() => {
        const fetchData = async () => {
            const token= localStorage.getItem("token");
            if (!token) {
                navigate("/");
                returnc;
            }

            try {
                const taskRes = await axios.get("http://localhost:8000/tasks/", {
                    headers: {Authorization:`Bearer ${token}`}
                });

                const commentRes = await axios.get("http://localhost:8000/taskcomments/", {
                    headers: {Authorization: `Bearer ${token}`}
                });

                setTasks(taskRes.data);
                setComments(commentRes.data);
            } catch (err) {
                setError("Erreur lors du chargement des données.");
            }
        };

        fetchData();
    },[navigate]);

    if (error) return <p style={{ color: "red"}}>{error} </p>;

    const totalTaks = tasks.length;
    const completedTasks = tasks.filter(t => t.status?.name?.toLowerCase() === "terminé").length;
    const inProgressTasks = tasks.filter(t => t.status?.name?.taLowercase() === "en cours").length;
    const today = new Date().toISOString().slice(0, 10);
    const dueToday = tasks.filter(t => t.due_date === today).length;


    return(
        <div style={{ padding: "20px"}}>
            <h2>Tableau de bord</h2>
            <div style={{ display: "flex", flexWrap: "warp", gap: "20px"}}>
                <div style={cardStyle}>Tâches totales: {totalTaks} </div>
                <div style={cardStyle} >Tâches terminées: {completedTasks} </div>
                <div style={cardStyle}>En cours : {inProgressTasks} </div>
                <div style={cardStyle}>A faire aujourd'hui: {dueToday} </div>
            </div>

            <h3 style={{marginTop: "40px"}}>Derniers commentaires</h3>
            {comments.slice(-5).reverse().map((c) => (
                <div key={c.id} style={commentStyle}>
                    <p><strong>{c.user_Prenom}</strong> : {c.content} </p>
                    <small> {new Date(c.created_at).toLocaleString()}</small>
                </div>
            ))}
        </div>
    );
}

const cardStyle = {
    bacground: "#f0f0f0",
    padding: "20px",
    borderRadius: "8px",
    minWidth: "200px",
    boxShadow:"0 2px 5px rgba(0,0,0,0.1)",
    fontWeight: "bold"
};

const commentStyle = {
    background: "#fff",
    padding: "10px",
    marginTop: "10px",
    border: "1px solid #ddd",
    borderRadius: "5px"
};