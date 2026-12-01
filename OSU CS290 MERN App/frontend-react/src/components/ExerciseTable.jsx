import ExerciseRow from './ExerciseRow';
import '../App.css'

function ExerciseTable({items, onEdit, onDelete}) {
  return (
    <table>
      <caption>Exercise Log:</caption>
      <thead>
        <tr>
          <th>Name</th>
          <th>Reps</th>
          <th>Weight</th>
          <th>Unit</th>
          <th>Date</th>
          <th>Edit</th>
          <th>Delete</th>
        </tr>
      </thead>
      <tbody>
        {/* Create row components using map function */}
        {items.map(item =>
          <ExerciseRow
            item={item}
            key={item._id}
            onEdit={onEdit}
            onDelete={onDelete}
        />)}
      </tbody>
    </table>
  );
}

export default ExerciseTable;
