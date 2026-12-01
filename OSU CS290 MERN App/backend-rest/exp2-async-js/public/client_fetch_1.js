'use strict'

const URL = '/longOp';

function addData(data) {
    const p = document.createElement('p');
    p.textContent = data;
    p.style.backgroundColor = 'aqua';
    const xhrdata = document.getElementById('responseData');
    xhrdata.appendChild(p);
}

function getData() {
    return fetch(URL)                       
        .then(response => response.text())     
        .then(data => addData(data))           
        .catch(error => console.error(error));
}

/*
* Handler for form submission. Prevents the default action and calls getData()
*/
function callServer(event) {
    event.preventDefault();
    getData();
}

/*
* Add event listener on form submission
*/
document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('asyncRequest').addEventListener('submit', callServer);
});