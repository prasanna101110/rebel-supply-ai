let priceChart, discountChart, locationChart;

async function predict() {
    const product = document.getElementById("product").value;
    const location = document.getElementById("location").value;
    const price = parseFloat(document.getElementById("price").value);
    const discount = parseFloat(document.getElementById("discount").value);

    const result = document.getElementById("result");

    if (!price || !discount) {
        result.innerText = "⚠️ Fill all fields";
        return;
    }

    result.innerText = "⏳ Predicting...";

    const response = await fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ product, location, price, discount })
    });

    const data = await response.json();

    const sales = data.prediction;

    result.innerHTML = `
        <div style="font-size: 22px; color: #00ffcc; font-weight: bold;">
            📈 ${sales} units
        </div>
    `;

    if (discount > 20) {
        result.innerHTML += "<p style='color:lightgreen;'>🔥 High discount increases sales</p>";
    } else {
        result.innerHTML += "<p style='color:orange;'>⚠️ Consider increasing discount</p>";
    }

    drawPriceChart(price, sales);
    drawDiscountChart(discount, sales);
    drawLocationChart(location, sales);
}

// 📈 Sales vs Price
function drawPriceChart(price, sales) {
    const ctx = document.getElementById("priceChart").getContext("2d");

    if (priceChart) priceChart.destroy();

    priceChart = new Chart(ctx, {
        type: "line",
        data: {
            labels: [price - 20, price, price + 20],
            datasets: [{
                label: "Sales",
                data: [sales - 10, sales, sales + 10],
                tension: 0.4,
                backgroundColor: "rgba(0, 173, 181, 0.5)",
                borderColor: "#00adb5",
                borderWidth: 2            
            }]
        },
        options: {
            animation: {
                duration: 1200,
                easing: 'easeInOutQuart'
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: "Price"
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: "Sales"
                    }
                }
            }
        }
    });
}

// 📉 Sales vs Discount
function drawDiscountChart(discount, sales) {
    const ctx = document.getElementById("discountChart").getContext("2d");

    if (discountChart) discountChart.destroy();

    discountChart = new Chart(ctx, {
        type: "line",
        data: {
            labels: [discount - 5, discount, discount + 5],
            datasets: [{
                label: "Sales",
                data: [sales - 8, sales, sales + 12],
                tension: 0.4,
                backgroundColor: "rgba(255, 99, 132, 0.5)",
                borderColor: "#ff6384",
                borderWidth: 2
            }]
        },
        options: {

            animation: {
            duration: 1200,
            easing: 'easeInOutQuart'
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: "Discount (%)"
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: "Sales"
                    }
                }
            }
        }
    });
}

// 📊 Location vs Sales
function drawLocationChart(location, sales) {
    const ctx = document.getElementById("locationChart").getContext("2d");

    if (locationChart) locationChart.destroy();

    const locations = ["Mumbai", "Pune"];
    const values = locations.map(loc => loc === location ? sales : sales - 15);

    locationChart = new Chart(ctx, {
        type: "bar",
        data: {
            labels: locations,
            datasets: [{
                label: "Sales",
                data: values,
                backgroundColor: ["#00adb5", "#ff6384"],
                borderWidth: 2
            }]
        },
        options: {

            animation: {
            duration: 1200,
            easing: 'easeInOutQuart'
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: "Location"
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: "Sales"
                    }
                }
            }
        }
    });
}