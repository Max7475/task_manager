import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import axios from "axios";

export default function TasksDetails() {
    const { id } = useParams();
    const navigate = useNavigate();
    const [task, setTask] = useState(null);
    const [comments, setComments] = useState([]);
    const [newComment, setNewComment] = useState("");
    const [error, setError] = useState("");
    const [isSaving, setIsSaving] = useState(false);
    const [isLoading, setIsLoading] = useState(true);

    const token = localStorage.getItem("token");

    useEffect(() => {
        console.log("ID récupéré:", id);
        const fetchTaskAndComments = async () => {
            if (!token) {
                navigate("/");
                return;
            }

            try {
                setIsLoading(true);
                setError("");

                // Essayer de récupérer la tâche d'abord
                const taskRes = await axios.get(`http://localhost:8000/tasks/${id}`, {
                    headers: { Authorization: `Bearer ${token}` },
                });

                setTask(taskRes.data);

                // Si la tâche existe, récupérer les commentaires
                try {
                    const commentsRes = await axios.get(`http://localhost:8000/taskcomments/task/${id}`, {
                        headers: { Authorization: `Bearer ${token}` },
                    });
                    setComments(commentsRes.data);
                } catch (commentsErr) {
                    // Si les commentaires ne sont pas trouvés, ce n'est pas grave
                    console.log("Aucun commentaire trouvé pour cette tâche");
                    setComments([]);
                }

            } catch (err) {
                console.log("Erreur complète:", err.response?.data);
                console.error(err);
                
                if (err.response?.status === 404) {
                    setError(`Tâche avec l'ID ${id} non trouvée. Elle a peut-être été supprimée.`);
                } else if (err.response?.status === 403) {
                    setError("Vous n'avez pas l'autorisation d'accéder à cette tâche.");
                } else if (err.response?.status === 401) {
                    setError("Votre session a expiré. Veuillez vous reconnecter.");
                    localStorage.removeItem("token");
                    navigate("/");
                    return;
                } else {
                    setError("Erreur lors du chargement de la tâche.");
                }
            } finally {
                setIsLoading(false);
            }
        };

        // Vérifier que l'ID est valide
        if (!id || isNaN(id)) {
            setError("ID de tâche invalide");
            setIsLoading(false);
            return;
        }

        fetchTaskAndComments();
    }, [id, navigate, token]);

    const handleChange = (e) => {
        setTask({ ...task, [e.target.name]: e.target.value });
    };

    const handleUpdate = async (e) => {
        e.preventDefault();
        setIsSaving(true);

        try {
            await axios.put(
                `http://localhost:8000/tasks/${id}`,
                {
                    title: task.title,
                    description: task.description,
                    due_date: task.due_date,
                    priority_id: task.priority_id || null,
                    status_id: task.status_id || null,
                },
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                }
            );
            alert("Tâche mise à jour !");
            navigate("/tasks");
        } catch (err) {
            if (err.response?.status === 404) {
                setError("Tâche non trouvée. Elle a peut-être été supprimée.");
            } else {
                setError("Erreur lors de la mise à jour.");
            }
            console.error(err);
        } finally {
            setIsSaving(false);
        }
    };

    const handleCommentSubmit = async (e) => {
        e.preventDefault();
        if (!newComment.trim()) return;

        try {
            const response = await axios.post(
                "http://localhost:8000/taskcomments/",
                {
                    content: newComment,
                    task_id: parseInt(id),
                },
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                }
            );
            setComments([...comments, response.data]);
            setNewComment("");
        } catch (err) {
            console.error("Erreur commentaire:", err);
            alert("Erreur lors de l'envoi du commentaire");
        }
    };

    const handleBackToTasks = () => {
        navigate("/tasks");
    };

    // États de chargement et d'erreur
    if (isLoading) {
        return (
            <div style={{ padding: "20px", textAlign: "center" }}>
                <p>Chargement des données de la tâche...</p>
            </div>
        );
    }

    if (error) {
        return (
            <div style={{ padding: "20px", maxWidth: "600px", margin: "auto" }}>
                <div style={{ 
                    backgroundColor: "#fee", 
                    border: "1px solid #fcc", 
                    padding: "15px", 
                    borderRadius: "5px",
                    color: "#c00"
                }}>
                    <h3>Erreur</h3>
                    <p>{error}</p>
                    <button onClick={handleBackToTasks} style={{ marginTop: "10px" }}>
                        Retour à la liste des tâches
                    </button>
                </div>
            </div>
        );
    }

    if (!task) {
        return (
            <div style={{ padding: "20px", textAlign: "center" }}>
                <p>Aucune donnée de tâche disponible</p>
                <button onClick={handleBackToTasks}>
                    Retour à la liste des tâches
                </button>
            </div>
        );
    }

    return (
        <div style={{ padding: "20px", maxWidth: "600px", margin: "auto" }}>
            <h2>Détails de la tâche #{id}</h2>
            
            <form onSubmit={handleUpdate}>
                <div style={{ marginBottom: "15px" }}>
                    <label>Titre:</label>
                    <input 
                        type="text" 
                        name="title" 
                        value={task.title || ""} 
                        onChange={handleChange} 
                        required 
                        style={{ width: "100%", padding: "5px" }}
                    />
                </div>

                <div style={{ marginBottom: "15px" }}>
                    <label>Description:</label>
                    <textarea 
                        name="description" 
                        value={task.description || ""} 
                        onChange={handleChange}
                        style={{ width: "100%", padding: "5px", minHeight: "100px" }}
                    ></textarea>
                </div>

                <div style={{ marginBottom: "15px" }}>
                    <label>Date d'échéance:</label>
                    <input
                        type="datetime-local"
                        name="due_date"
                        value={task.due_date ? task.due_date.slice(0, 16) : ""}
                        onChange={handleChange}
                        style={{ width: "100%", padding: "5px" }}
                    />
                </div>

                <p><strong>Statut:</strong> {task.status?.name || "Non défini"}</p>
                <p><strong>Priorité:</strong> {task.priority?.name || "Non défini"}</p>

                <button 
                    type="submit" 
                    disabled={isSaving}
                    style={{ 
                        padding: "10px 20px", 
                        backgroundColor: isSaving ? "#ccc" : "#007bff",
                        color: "white",
                        border: "none",
                        borderRadius: "5px",
                        cursor: isSaving ? "not-allowed" : "pointer"
                    }}
                >
                    {isSaving ? "Sauvegarde..." : "Enregistrer les modifications"}
                </button>

                <button 
                    type="button" 
                    onClick={handleBackToTasks}
                    style={{ 
                        padding: "10px 20px", 
                        backgroundColor: "#6c757d",
                        color: "white",
                        border: "none",
                        borderRadius: "5px",
                        marginLeft: "10px",
                        cursor: "pointer"
                    }}
                >
                    Retour
                </button>
            </form>

            <hr style={{ margin: "30px 0" }} />

            <h3>Commentaires</h3>
            {comments.length === 0 ? (
                <p style={{ fontStyle: "italic", color: "#666" }}>Aucun commentaire</p>
            ) : (
                <ul style={{ listStyle: "none", padding: 0 }}>
                    {comments.map((comment) => (
                        <li key={comment.id} style={{ 
                            backgroundColor: "#f8f9fa", 
                            padding: "10px", 
                            marginBottom: "10px",
                            borderRadius: "5px",
                            border: "1px solid #dee2e6"
                        }}>
                            <p style={{ margin: "0 0 5px 0" }}>{comment.content}</p>
                            <small style={{ color: "#6c757d" }}>
                                Par {comment.user_Prenom || 'Utilisateur'}
                                {comment.created_at && ` - ${new Date(comment.created_at).toLocaleString()}`}
                            </small>
                        </li>
                    ))}
                </ul>
            )}

            <form onSubmit={handleCommentSubmit} style={{ marginTop: "20px" }}>
                <textarea
                    value={newComment}
                    onChange={(e) => setNewComment(e.target.value)}
                    placeholder="Ajouter un commentaire..."
                    required
                    rows="3"
                    style={{ 
                        width: "100%", 
                        padding: "10px",
                        border: "1px solid #ddd",
                        borderRadius: "5px",
                        resize: "vertical"
                    }}
                />
                <button 
                    type="submit"
                    style={{ 
                        padding: "8px 16px", 
                        backgroundColor: "#28a745",
                        color: "white",
                        border: "none",
                        borderRadius: "5px",
                        marginTop: "10px",
                        cursor: "pointer"
                    }}
                >
                    Envoyer
                </button>
            </form>
        </div>
    );
}