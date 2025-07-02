import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";

export default function CreateTask() {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [dueDate, setDueDate] = useState(""); // nom corrigé
  const [priorityList, setPriorityList] = useState([]); // tableau vide
  const [statusList, setStatusList] = useState([]);
  const [priority, setPriority] = useState("");
  const [status, setStatus] = useState("");
  const [error, setError] = useState("");

  const navigate = useNavigate();
useEffect(() => {
  const fetchMeta = async () => {
    const token = localStorage.getItem("token");
    
    try {
      const [prioritiesRes, statusesRes] = await Promise.all([
        axios.get("http://localhost:8000/priorities/", {
          headers: { Authorization: `Bearer ${token}` },
        }),
        axios.get("http://localhost:8000/status/", {
          headers: { Authorization: `Bearer ${token}` },
        }),
      ]);
      
      setPriorityList(prioritiesRes.data);
      setStatusList(statusesRes.data);
      console.log("Données chargées avec succès !");
      
    } catch (err) {
      console.error("Erreur:", err);
      setError("Impossible de charger les priorités ou statuts.");
    }
  };
  fetchMeta();
}, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    const token = localStorage.getItem("token");
    try {
      await axios.post(
        "http://localhost:8000/tasks/",
        {
          title,
          description,
          due_date: dueDate || null,
          priority_id: priority || null,
          status_id: status || null,
        },
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );
      navigate("/tasks");
    } catch (err) {
      console.error(err);
      setError("Erreur lors de la création de la tâche.");
    }
  };

  return (
    <div style={{ padding: "20px", maxWidth: "500px", margin: "auto" }}>
      <h2>Créer une nouvelle tâche</h2>
      <form onSubmit={handleSubmit}>
        <label>Titre</label>
        <input
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
        />

        <label>Description :</label>
        <textarea
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        ></textarea>

        <label>Date d'échéance :</label>
        <input
          type="date"
          value={dueDate}
          onChange={(e) => setDueDate(e.target.value)}
        />

        <label>Priorité :</label>
        <select
          value={priority}
          onChange={(e) => setPriority(e.target.value)}
        >
          <option value="">--Choisir--</option>
          {priorityList.map((p) => (
            <option key={p.id} value={p.id}>
              {p.name}
            </option>
          ))}
        </select>

        <label>Statut :</label>
        <select value={status} onChange={(e) => setStatus(e.target.value)}>
          <option value="">--Choisir--</option>
          {statusList.map((s) => (
            <option key={s.id} value={s.id}>
              {s.name}
            </option>
          ))}
        </select>

        {error && <p style={{ color: "red" }}>{error}</p>}

        <button type="submit" style={{ marginTop: "20px" }}>
          Enregistrer
        </button>
      </form>
    </div>
  );
}
