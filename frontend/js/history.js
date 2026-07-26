const tbody = document.getElementById("historyBody");

let history = JSON.parse(localStorage.getItem("history"));

if (!history) {

    history = [];

}

if (history.length === 0) {

    tbody.innerHTML = `
        <tr>
            <td colspan="6" style="text-align:center;">
                No Prediction History Found
            </td>
        </tr>
    `;

}

else {

    history.forEach((item, index) => {

        tbody.innerHTML += `

        <tr>

            <td>${index + 1}</td>

            <td>${item.person_age}</td>

            <td>${item.person_income}</td>

            <td>${item.loan_amnt}</td>

            <td>${item.risk_category}</td>

            <td>${item.recommendation}</td>

        </tr>

        `;

    });

}