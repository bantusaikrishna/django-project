function getProviderDocs() {

    fetch('/provider-documents/')
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerHTML =
            data.message;
    });
}

function getLicense() {

    fetch('/license/')
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerHTML =
            data.message;
    });
}

function getStudyCert() {

    fetch('/study-certificate/')
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerHTML =
            data.message;
    });
}