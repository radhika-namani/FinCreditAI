// ===============================
// FinCredit AI Prediction
// ===============================

const form = document.getElementById("predictionForm");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    // Collect form data

    const data = {

        person_age: Number(document.getElementById("person_age").value),

        person_income: Number(document.getElementById("person_income").value),

        person_home_ownership: Number(document.getElementById("person_home_ownership").value),

        person_emp_length: Number(document.getElementById("person_emp_length").value),

        loan_intent: Number(document.getElementById("loan_intent").value),

        loan_grade: Number(document.getElementById("loan_grade").value),

        loan_amnt: Number(document.getElementById("loan_amnt").value),

        loan_int_rate: Number(document.getElementById("loan_int_rate").value),

        loan_percent_income: Number(document.getElementById("loan_percent_income").value),

        cb_person_default_on_file: Number(document.getElementById("cb_person_default_on_file").value),

        cb_person_cred_hist_length: Number(document.getElementById("cb_person_cred_hist_length").value)

    };

    console.log(data);

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/predict",
            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify(data)

            }
        );

        if (!response.ok) {

            throw new Error("Prediction Failed");

        }

        const result = await response.json();

        console.log(result);

        // Store result

        localStorage.setItem(

            "prediction",

            JSON.stringify(result)

        );

        // Open Result Page
        let history = JSON.parse(localStorage.getItem("history")) || [];

history.push({

    person_age: data.person_age,

    person_income: data.person_income,

    loan_amnt: data.loan_amnt,

    risk_category: result.risk_category,

    recommendation: result.recommendation

});

localStorage.setItem(

    "history",

    JSON.stringify(history)

);

        window.location.href = "result.html";

    }

    catch (error) {

        alert("Unable to connect to FastAPI Backend.");

        console.error(error);

    }

});