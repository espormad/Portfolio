import { useState } from 'react';
import { useNavigate} from 'react-router-dom';

function RegistrationInfo() {
  // Create state variables, set initial values to blank.
  const [name, setName] = useState('');
  const [reps, setReps] = useState('');
  const [weight, setWeight] = useState('');
  const [unit, setUnit] = useState('kgs');
  const [date, setDate] = useState('');

  // Automatically navigate back to Retrieve page
  const navigate = useNavigate();

  const submitHandler = async (e) => {
    e.preventDefault();

    const newExercise = {
      name,
      reps: Number(reps),
      weight: Number(weight),
      unit,
      date
    };

    const response = await fetch('/exercises', {
      method: 'POST',
      body: JSON.stringify(newExercise),
      headers: { 'Content-Type': 'application/json'},
    });

    if (response.status === 201) {
        alert("Successfully added the exercise!");
    } else {
        alert(`Failed to add exercise, status code = ${response.status}`);
    }

    // Return to RetrievePage
    navigate("/");
  }

  return (
    <div>
      <form onSubmit={submitHandler}>
        <fieldset>
          <legend>Your Details:</legend>

          <p>
            <label htmlFor="name">Name: </label>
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
              value={reps}
              onChange={e => setReps(e.target.value)}
              required
            />
          </p>


          <p>
            <label htmlFor="weight">Weight: </label>
            <input
              id="weight"
              type="number"
              value={weight}
              onChange={e => setWeight(e.target.value)}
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
            />
          </p>

          <p>
            <button
              id="submit"
              type="submit"
              >Submit</button>
          </p>
        </fieldset>
      </form>
    </div>
  );
}

export default RegistrationInfo;
