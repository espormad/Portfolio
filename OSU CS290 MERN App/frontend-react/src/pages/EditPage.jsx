import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

export const EditPage = ({ exerciseToEdit }) => {
  // Initialize the values of the state variables using the properties of exerciseToEdit
  const [name, setName] = useState(exerciseToEdit.name);
  const [reps, setReps] = useState(exerciseToEdit.reps);
  const [weight, setWeight] = useState(exerciseToEdit.weight);
  const [unit, setUnit] = useState(exerciseToEdit.unit);
  const [date, setDate] = useState(exerciseToEdit.date?.split('T')[0]);

  const navigate = useNavigate();

  const editExercise = async (e) => {
    e.preventDefault();
    const updatedExercise = { name, reps, weight, unit, date };

    // Update exercise in tracker
    const response = await fetch('/exercises/' + exerciseToEdit._id, {
      method: 'PUT',
      body: JSON.stringify(updatedExercise),
      headers: { 'Content-Type': 'application/json'},
    });

    // Return status
    if (response.status === 200) {
      alert("Successfully updated the exercise tracker!");
    } else {
      alert(`Failed to update the exercise tracker, status code = ${response.status}`);
    }

    // Return to RetrievePage
    navigate("/");
  };

  return (
    <div>
      <h2>Edit Exercise</h2>
      <p>Update the parameters of your workout record below.</p>

      <form onSubmit={editExercise}>
        <fieldset>
          <legend>Workout Details:</legend>

          <p>
            <label htmlFor="name">Exercise Name: </label>
            <input
              id="name"
              type="text"
              value={name}
              onChange={e => setName(e.target.value)}
              required
            />
          </p>

          <p>
            <label htmlFor="reps">Reps: </label>
            <input
              id="reps"
              type="number"
              min="1"
              value={reps}
              onChange={e => setReps(e.target.valueAsNumber)}
              required
            />
          </p>

          <p>
            <label htmlFor="weight">Weight: </label>
            <input
              id="weight"
              type="number"
              min="0"
              value={weight}
              onChange={e => setWeight(e.target.valueAsNumber)}
              required
            />
          </p>

          <p>
            <label htmlFor="unit">Unit: </label>
            <select
              id="unit"
              value={unit}
              onChange={e => setUnit(e.target.value)}
              required
            >
              <option value="kgs">kgs</option>
              <option value="lbs">lbs</option>
              <option value="miles">miles</option>
            </select>
          </p>

          <p>
            <label htmlFor="date">Date: </label>
            <input
              id="date"
              type="date"
              value={date}
              onChange={e => setDate(e.target.value)}
              required
            />
          </p>

          <p>
            <button
            id="submit"
            type="submit"
            >Save</button>
          </p>
        </fieldset>
      </form>
    </div>
  );
};
