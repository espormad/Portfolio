import { useState } from 'react';
import { MdAdd, MdRemove } from 'react-icons/md';

function SelectQuantity(){
  // Create state variable, set initial quantity to 0.
  const [quantity, setQuantity] = useState(0);

  const increment = () => {
    // Maximum quantity 10
    if (quantity < 10) {
      setQuantity(prev => prev + 1);
    }
  };

  const decrement = () => {
    // Minimum quantity 0
    if (quantity > 0) {
      setQuantity(prev => prev - 1);
    }
  };

  return (
    // Provide control via 2 icons to decrement and increment the quantity of the item in the row.
    <>
      {/* Minus button before quantity*/}
      <MdRemove
        onClick={decrement} 
      />

      {/* Quantity of item */}
      <span style={{ fontSize: '1.1em', fontWeight: 'bold', minWidth: '18px' }}>{quantity}</span>

      {/* Plus button after quantity*/}
      <MdAdd
        onClick={increment} 
      />
    </>
  );
}

export default SelectQuantity;
