async function startQuantization() {

    const filename = document.getElementById("filename").value

    const response = await fetch(
        `http://localhost:8000/quantize/start?filename=${filename}`,
        {
            method: "POST"
        }
    )

    const data = await response.json()

    alert(data.message)
}