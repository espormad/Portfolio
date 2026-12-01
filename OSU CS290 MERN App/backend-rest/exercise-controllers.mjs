import 'dotenv/config';
import express from 'express';
import asyncHandler from 'express-async-handler';
import * as exercises from './exercise-models.mjs';

const app = express();
app.use(express.json());

// Validate the body of the request
const validateBody = (body) => {
    const name = body.name;
    const reps = body.reps;
    const weight = body.weight;
    const unit = body.unit;
    const date = body.date;

    if (name === undefined || typeof name !== 'string' || name === "") {
        return false
    };
    if (reps === undefined || !Number.isInteger(reps) || reps <= 0) {
        return false
    };
    if (weight === undefined || !Number.isInteger(weight) || weight < 0) {
        return false
    };
    if (unit === undefined || !["kg", "kgs", "lb", "lbs", "miles"].includes(unit)) {
        return false
    };
    // date is Date.now by default
    if (date !== undefined && isNaN(Date.parse(date))) {
        return false
    };

    return true;
};

// Create exercise
app.post('/exercises', asyncHandler(async (req, res) => {
    if (!validateBody(req.body)) {
        return res.status(400).json({ "Error": "Invalid request" });
    }
    try {
        const name = req.body.name;
        const reps = req.body.reps;
        const weight = req.body.weight;
        const unit = req.body.unit;
        const date = req.body.date;

        const exercise = await exercises.createExercise(name, reps, weight, unit, date);
        res.status(201).json(exercise);
    } catch (err) {
        res.status(400).json({ "Error": "Invalid request" });
    }
}));

// Retrieve all exercises
app.get('/exercises', asyncHandler(async (req, res) => {
    try {
        const result = await exercises.findExercises();
        res.status(200).json(result);
    } catch (err) {
        res.status(400).json({ "Error": "Retrieval failed" });
    }
}));

// Retrieve one exercise by _id
app.get('/exercises/:_id', asyncHandler(async (req, res) => {
    try {
        const exercise = await exercises.findExerciseById(req.params._id);

        if (exercise) {
            res.status(200).json(exercise);
        }

        else {
            res.status(404).json({ "Error": "Not found" });
        }
    } catch (err) {
        res.status(404).json({ "Error": "Not found" });
    }
}));

// Update one exercise by _id
app.put('/exercises/:_id', asyncHandler(async (req, res) => {
    // Only look for the existence of the document if the request body is valid.
    if (validateBody(req.body) !== true) {
        return res.status(400).json({ "Error": "Invalid request" });
    }
    try {
        const name = req.body.name;
        const reps = req.body.reps;
        const weight = req.body.weight;
        const unit = req.body.unit;
        const date = req.body.date;

        const updatedCount = await exercises.replaceExercise(
            req.params._id,
            req.body.name,
            req.body.reps,
            req.body.weight,
            req.body.unit,
            req.body.date
        )

        if (updatedCount === 1) {
            const updatedDoc = await exercises.findExerciseById(req.params._id);
            res.status(200).json(updatedDoc);
        }

        else {
            res.status(404).json({ "Error": "Not found" });
        }
    } catch (err) {
        res.status(404).json({ "Error": "Not found" });
    }
}));

// Delete one exercise by _id
app.delete('/exercises/:_id', asyncHandler(async (req, res) => {
    try {
        const deletedCount = await exercises.deleteExerciseById(req.params._id);
        if (deletedCount === 1) {
            res.status(204).send();
        } else {
            res.status(404).json({ "Error": "Not found" });
        }
    } catch (err) {
        res.status(404).json({ "Error": "Not found" });
    }
}));

const PORT = process.env.PORT || 3000;

await exercises.connect();

app.listen(PORT, () => {
    console.log(`Server listening on port ${PORT}...`);
});
