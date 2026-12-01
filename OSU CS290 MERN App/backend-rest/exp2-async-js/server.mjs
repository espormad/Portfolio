const PORT = 3000;
import express from "express";

const app = express();
app.use(express.static('public'));

// Decrease the value of count to make the wait shorter, increase it to make it longer
const count = 2500;

/**
 * Do busy work so that the function takes a long time to execute.
 */
function doLongOp(index) {
    const startTime = new Date()
    for (let i = 0; i < count; i++) {
        for (let j = 0; j < count; j++) {
            for (let k = 0; k < count; k++) {
                ;
            }
        }
    }
    const processingTime = (new Date() - startTime)/1000;
    return `Request received: ${startTime.getHours()}:${startTime.getMinutes()}:${startTime.getSeconds()}.
                Processing time: ${processingTime} (sec)`
}

/**
 * Handler for GET requests for /longOp
 */
app.get('/longOp', (req, res) => {
    console.log(`Request received at ${new Date()}`)
    res.send(doLongOp());
});

app.listen(PORT, () => {
    console.log(`Server listening on port ${PORT}...`);
});