// Get the mongoose object
import mongoose from 'mongoose';
import 'dotenv/config';

const EXERCISE_CLASS = 'Exercise';

let connection = undefined;
let Exercise = undefined;

/**
 * This function connects to the MongoDB server and creates a model class for the Exercise schema.
 */
async function connect(){
    try{
        await mongoose.connect(process.env.MONGODB_CONNECT_STRING);
        connection = mongoose.connection;
        console.log("Successfully connected to MongoDB using Mongoose!");
        Exercise = createModel();
    } catch(err){
        console.log(err);
        throw Error(`Could not connect to MongoDB ${err.message}`)
    }
}

/**
 * Define a schema for the Exercise object, compile a model, and return the model.
 * @returns A model object for the exerciseSchema
 */
function createModel() {
// Define the schema
    const exerciseSchema = new mongoose.Schema({
        name: {type: String, required: true},
        reps: {type: Number, required: true},
        weight: {type: Number, required: true},
        unit: {type: String, required: true},
        date: {type: Date, default: Date.now, required: true}
    },

    // Name collection
    {collection: 'exercises'});

    // Compile the model class from the schema
    return mongoose.model(EXERCISE_CLASS, exerciseSchema);
}

/**
 * Creates a new Exercise document in the database.
 */
async function createExercise(name, reps, weight, unit, date) {
    const exercise = new Exercise({name: name, reps: reps, weight: weight, unit: unit, date: date});
    return await exercise.save();
}

/**
 * Retrieves multiple exercises by the filter query (name, reps, weight, unit, date, _id).
 */
const findExercises = async (filter) => {
    const query = Exercise.find(filter);
    return query.exec();
}

/**
 * Retrieves a single Exercise by its _id value.
 */
const findExerciseById = async (_id) => {
    const query = Exercise.findById(_id);
    return query.exec();
}

/**
 * Updates properties of an existing Exercise document specified by ID.
 * Replaces document entirely instead of partial update.
 */
async function replaceExercise(_id, name, reps, weight, unit, date) {
    const result = await Exercise.replaceOne({_id: _id}, {name, reps, weight, unit, date});
    return result.modifiedCount;
}

/**
 * Deletes a single Exercise document by _id.
 */
async function deleteExerciseById(_id) {
    const result = await Exercise.deleteOne({_id: _id});
    return result.deletedCount;
}

// Export the connection and business logic functions
export {
    connect,
    createExercise,
    findExercises,
    findExerciseById,
    deleteExerciseById,
    replaceExercise
};
