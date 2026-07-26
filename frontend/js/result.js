// ===============================
// Result Page
// ===============================

const result = JSON.parse(localStorage.getItem("prediction"));

if(result){

    document.getElementById("predictionBox").innerHTML =
        result.prediction;

    document.getElementById("riskBox").innerHTML =
        result.risk_category;

    document.getElementById("recommendationBox").innerHTML =
        result.recommendation;

    if(result.risk_category === "Low Risk"){

        document.getElementById("riskBox").style.color = "green";

    }
    else{

        document.getElementById("riskBox").style.color = "red";

    }

}
else{

    document.getElementById("predictionBox").innerHTML =
        "No Prediction Found";

    document.getElementById("riskBox").innerHTML =
        "-";

    document.getElementById("recommendationBox").innerHTML =
        "Please make a prediction first.";

}