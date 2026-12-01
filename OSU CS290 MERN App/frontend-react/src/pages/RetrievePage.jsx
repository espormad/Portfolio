import React, { useState, useEffect } from 'react';
import {useNavigate} from 'react-router-dom';
import ExerciseTable from "../components/ExerciseTable";

function RetrievePage({ setExerciseToEdit }) {
  const navigate = useNavigate();

  // Call GET /exercises to display exercises on the home page
  const [exercises, setExercises] = useState([]);

  const loadExercises = async () => {
    const response = await fetch('/exercises');
    const exercises = await response.json();
    setExercises(exercises);
  };

  useEffect(() => {
    loadExercises();
  }, []);

  // Delete exercise just deleted from the array variable exercises
  const onDelete = async _id => {
    const response = await fetch(`/exercises/${_id}`, { method: 'DELETE' });
    if (response.status === 204) {
      setExercises(exercises.filter(exercise => exercise._id !== _id));
    } else {
      console.error(`Failed to delete exercise with id = ${_id}, status code = ${response.status}`);
    }
  };

  // Navigate to EditPage when user clicks on Edit icon
  const onEdit = async exerciseToEdit => {
    setExerciseToEdit(exerciseToEdit);
    navigate("/edit-exercise");
  };

  return (
    <>
      <h2>Welcome to the exercise tracker!</h2>
      <p>Create, edit, and view your exercises.</p>
      <ExerciseTable items={exercises} onEdit={onEdit} onDelete={onDelete} />
    </>
  );
}

export default RetrievePage;
