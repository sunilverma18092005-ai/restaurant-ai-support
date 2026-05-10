// Dashboard charts are demo analytics built with Chart.js.
document.addEventListener("DOMContentLoaded", () => {
  const revenue = document.querySelector("#revenueChart");
  const guests = document.querySelector("#guestChart");
  if (revenue) {
    new Chart(revenue, {
      type: "line",
      data: {
        labels: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        datasets: [{ label: "Revenue", data: [880, 1240, 1190, 1480, 2200, 2600, 2380], borderColor: "#F5B642", backgroundColor: "rgba(245,182,66,.16)", fill: true, tension: .42 }],
      },
      options: chartOptions(),
    });
  }
  if (guests) {
    new Chart(guests, {
      type: "doughnut",
      data: {
        labels: ["Reservations", "Walk-ins", "Delivery"],
        datasets: [{ data: [48, 28, 24], backgroundColor: ["#F97316", "#F5B642", "#22C55E"], borderWidth: 0 }],
      },
      options: chartOptions(),
    });
  }
});

function chartOptions() {
  return {
    responsive: true,
    plugins: { legend: { labels: { color: "#FFF8ED" } } },
    scales: {
      x: { ticks: { color: "#D8B98D" }, grid: { color: "rgba(255,220,168,.08)" } },
      y: { ticks: { color: "#D8B98D" }, grid: { color: "rgba(255,220,168,.08)" } },
    },
  };
}
