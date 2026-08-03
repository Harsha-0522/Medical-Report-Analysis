fetch("http://127.0.0.1:8000/summary/blood")
  .then((response) => response.json())
  .then((report) => {
    const resultElement = document.getElementById("paragraph");
    if (report) {
      resultElement.textContent = `${report}`;
    } else {
      resultElement.textContent = "No report found.";
    }
  })
  .catch((error) => {
    console.error("Error fetching data:", error);
    document.getElementById("paragraph").textContent = "Failed to load data.";
  });


  function home_redirect()
{
    window.location.href = "../index.html";
}
function history_back() { 
  window.history.back();  
} 