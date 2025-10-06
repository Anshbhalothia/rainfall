let chart;

let currentLocation = "Delhi"; 

function updateLocation() {
  currentLocation = document.getElementById('locationInput').value;
  
    loadData('week');
  }

function loadData(period) {
  
  fetch(`/rainfall/${period}?location=${encodeURIComponent(currentLocation)}`)
    .then(response => response.json())
    .then(Data => {
      const labels = Array.from(
        { length: Data.length },
        (_, index) => `Day ${index + 1}`
      );

      if (chart) {
        chart.destroy();
      }
      chart = new Chart(document.getElementById('rainChart'), {
        type: 'line',

        data: {
          labels: labels,
          datasets: [
            {
              label: `Rainfall (${period})`,
              data: Data,
              borderColor: 'rgba(54, 162, 235, 1)',
              backgroundColor: 'rgba(54, 162, 235, 0.2)',
              fill: true,
              tension: 0.3
            }
          ]
        },
        options: {
          responsive: true,
          plugins: {
            legend: { position: 'top' }
          },
          scales: {
            y: {
              beginAtZero: true,
              title: {
                display: true, 
                text: 'Rainfall (mm)' 
              }
            },
            x: {
              title: {
                display: true, 
                text: 'Days' 
              }
            }
          }
        }
      });
    })
    .catch(error => {
      console.error("Error fetching rainfall data:", error);
    });
}

loadData('week');

