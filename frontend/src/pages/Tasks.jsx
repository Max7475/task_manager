import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";

export default function Tasks() {
    const [tasks, setTasks] = useState([]);
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(true);
    const navigate = useNavigate();

    useEffect(() => {
        const fetchTasks = async () => {
            const token = localStorage.getItem("token");

            if (!token) {
                setError("Utilisateur non connecté");
                navigate("/");
                return;
            }

            try {
                const response = await axios.get("http://localhost:8000/tasks/", {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                });

                setTasks(response.data);
                setLoading(false);
            } catch (err) {
                setError("Erreur lors de la récupération des tâches.");
                setLoading(false);
            }
        };

        fetchTasks();
    }, [navigate]);

    const handleDelete = async (id) => {
        const token = localStorage.getItem("token");
        if (!window.confirm("Confirmer la suppression de cette tâche ?")) return;

        try {
            await axios.delete(`http://localhost:8000/tasks/${id}`, {
                headers: {
                    Authorization: `Bearer ${token}`,
                },
            });
            setTasks(tasks.filter((task) => task.id !== id));
        } catch (err) {
            alert("Erreur lors de la suppression.");
        }
    };

    if (loading) return <p>Chargement...</p>;
    if (error) return <p style={{ color: "red" }}>{error}</p>;

    return (
        <div style={{ padding: "20px" }}>
            <h2>Mes tâches</h2>
            {tasks.length === 0 ? (
                <p>Aucune tâche pour le moment.</p>
            ) : (
                <ul>
                    {tasks.map((task) => (
                        <li
                            key={task.id}
                            style={{
                                marginBottom: "15px",
                                border: "1px solid #ccc",
                                padding: "10px",
                                borderRadius: "5px",
                                backgroundColor: "#f9f9f9",
                            }}
                        >
                            <strong>{task.title}</strong> <br />
                            <span>{task.description}</span> <br />
                            <span>Statut : {task.status?.name || "Non défini"}</span> <br />
                            <span>Priorité : {task.priority?.name || "Non défini"}</span> <br />
                            {task.due_date && (
                                <span>Échéance : {new Date(task.due_date).toLocaleDateString()}</span>
                            )} <br />
                            {task.updated_at && task.updated_at !== task.created_at && (
                                <span style={{ fontStyle: "italic", color: "#666" }}>
                                    Modifiée le : {new Date(task.updated_at).toLocaleString()}
                                </span>
                            )} <br />
                            <button
                                onClick={() => navigate(`/tasks/${task.id}`)}
                                style={{ marginRight: "10px" }}
                            >
                                Détails
                            </button>
                            <button
                                onClick={() => handleDelete(task.id)}
                                style={{
                                    background: "red",
                                    color: "white",
                                    border: "none",
                                    padding: "5px 10px",
                                    borderRadius: "4px",
                                }}
                            >
                                Supprimer
                            </button>
                        </li>
                    ))}
                </ul>
            )}
        </div>
    );
}
