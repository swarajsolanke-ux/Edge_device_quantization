function downloadModel() {

    const filename = document.getElementById("modelname").value

    window.location.href =
        `http://localhost:8000/download/${filename}`
}