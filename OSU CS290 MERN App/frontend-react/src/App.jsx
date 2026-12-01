import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navigation from './components/Navigation';
import RetrievePage from './pages/RetrievePage';
import CreatePage from './pages/CreatePage';
import {EditPage} from './pages/EditPage';
import './App.css';

function App() {
  const [exerciseToEdit, setExerciseToEdit] = useState([]);

  return (
    <Router>
      <header className='app-header'>
        <h1>Exercise Tracker</h1>
        <p>Navigation tabs:</p>
      </header>

      <Navigation />

      <main>
        <Routes>
          <Route path="/" element={<RetrievePage setExerciseToEdit={setExerciseToEdit} />}></Route>
          <Route path="/add-exercise" element={<CreatePage />}></Route>
          <Route path="/edit-exercise" element={<EditPage exerciseToEdit={exerciseToEdit} />}></Route>
        </Routes>
      </main>

      <footer>
        <p>&copy; 2026 Daniel Esporma</p>
      </footer>
    </Router>
  );
}

export default App;
