import SelectQuantity from './SelectQuantity';
import '../App.css'
import { MdEdit, MdDeleteForever } from 'react-icons/md';

function ExerciseRow({item, onEdit, onDelete}) {
  return (
    <tr>
      <td>{item.name}</td>
      <td>{item.reps}</td>
      <td>{item.weight}</td>
      <td>{item.unit}</td>
      <td>{item.date?.split('T')[0]}</td>

      <td>
        <MdEdit
          onClick={() => onEdit(item)}
          />
      </td>

      <td>
        <MdDeleteForever
          onClick={() => onDelete(item._id)}
          />
      </td>
    </tr>
  );
}

export default ExerciseRow;
