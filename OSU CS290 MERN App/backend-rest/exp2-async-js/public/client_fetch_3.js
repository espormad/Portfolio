'use strict'

const URL = '/longOp';

function addData(data) {
    const p = document.createElement('p');
    p.textContent = data;
    p.style.backgroundColor = 'aqua';
    const xhrdata = document.getElementById('responseData');
    xhrdata.appendChild(p);
}

async function getData() {
    try {
        const response = await fetch(URL);
        return await response.text();
    } catch (error) {
        console.error(error)
    }
}

/*
* Handler for form submission. Prevents the default action and calls getData()
*/
async function callServer(event) {
    event.preventDefault();
    const data = await getData();
    addData(data)
}

/*
* Add event listener on form submission
*/
document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('asyncRequest').addEventListener('submit', callServer);
});