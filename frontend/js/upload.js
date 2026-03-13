async function uploadModel() {

    const fileInput = document.getElementById("modelFile")

    const formData = new FormData()

    formData.append("file", fileInput.files[0])

    const response = await fetch(
        "http://localhost:8000/upload/model",
        {
            method: "POST",
            body: formData
        }
    )

    const data = await response.json()

    alert(data.message)
}