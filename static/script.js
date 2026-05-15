new Chart(document.getElementById("salesChart"), {
    type: "bar",
    data: {
        labels: festivals,
        datasets: [{
            label: "Sales ₹",
            data: sales
        }]
    }
});

new Chart(document.getElementById("trafficChart"), {
    type: "line",
    data: {
        labels: festivals,
        datasets: [{
            label: "Traffic",
            data: traffic,
            tension: 0.4
        }]
    }
});

new Chart(document.getElementById("ordersChart"), {
    type: "line",
    data: {
        labels: festivals,
        datasets: [{
            label: "Orders",
            data: orders,
            tension: 0.4
        }]
    }
});

new Chart(document.getElementById("discountChart"), {
    type: "doughnut",
    data: {
        labels: festivals,
        datasets: [{
            label: "Discount %",
            data: discounts
        }]
    }
});

new Chart(document.getElementById("conversionChart"), {
    type: "bar",
    data: {
        labels: festivals,
        datasets: [{
            label: "Conversion Rate %",
            data: conversions
        }]
    }
});

new Chart(document.getElementById("categoryChart"), {
    type: "pie",
    data: {
        labels: categories,
        datasets: [{
            label: "Category Sales ₹",
            data: categorySales
        }]
    }
});