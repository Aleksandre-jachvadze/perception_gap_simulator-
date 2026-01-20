const ctx = document.getElementById("chart").getContext("2d");

new Chart(ctx, {
    type: "bar",
    data: {
        labels: Object.keys(data),
        datasets: [{
            label: "Perception Score",
            data: Object.values(data),
            backgroundColor: 'rgba(54, 162, 235, 0.6)',
            borderColor: 'rgba(54, 162, 235, 1)',
            borderWidth: 1
        }]
    },
    options: {
        scales: {
            y: { beginAtZero: true, max: 100 }
        },
        plugins: {
            title: {
                display: true,
                text: 'Perception Scores per Role'
            }
        }
    }
});
