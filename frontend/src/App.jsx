import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import Tasks from './pages/Tasks';
import TasksDetails from './pages/TasksDetails';
import CreateTask from './pages/CreateTask';


function App() {
  return (
    <Routes>
      <Route path="/" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route path="/dashboard" element={<Dashboard />} />
      <Route path="/tasks" element={<Tasks />} />
      <Route path="/tasks/:id" element={<TasksDetails />} />
      <Route path="/createtask" element={<CreateTask />} />
    </Routes>
  );
}

export default App;
