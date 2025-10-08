function onClickedEstimateYeild() {
    const nitrogen = parseFloat(document.getElementById("uiN").value);
    const phosphorus = parseFloat(document.getElementById("uiP").value);
    const potassium = parseFloat(document.getElementById("uiK").value);
    const temp = parseFloat(document.getElementById("uiTemp").value);
    const humidity = parseFloat(document.getElementById("uiH").value);
    const ph = parseFloat(document.getElementById("uiPh").value);
    const rainfall = parseFloat(document.getElementById("uiR").value);

    const requestData = {nitrogen, phosphorus, potassium, temp, humidity, ph, rainfall};

    fetch("http://127.0.0.1:8000/api/v1.0/crop_recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(requestData)
    })
    .then(response => { 
        if (!response.ok) throw new Error(response.statusText);
        return response.json();
    })
    .then(data => {
        document.getElementById("uiCropReccommend").innerHTML =
            `<h2>🌱 Recommended Crop: <b>${data.crop_recommendation}</b></h2>`;
    })
    .catch(error => {
        console.error("Error:", error);
        document.getElementById("uiCropReccommend").innerHTML =
            `<h2 style="color:red;">Error fetching recommendation</h2>`;
    });
}
