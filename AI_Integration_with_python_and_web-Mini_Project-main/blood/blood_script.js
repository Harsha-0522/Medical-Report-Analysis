document.addEventListener("DOMContentLoaded", function () {
    document
      .getElementById("blood-form")
      .addEventListener("submit", function (event) {
        event.preventDefault();
  
        const formData = new FormData(event.target);
  
        const formObject = {};
        formData.forEach((value, key) => {
          formObject[key] = value;
        });
  
        fetch("http://localhost:8000/record/blood/", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(formObject),
        })
          .then((response) => response.json())
          .then((data) => {
            console.log("Success:", data);
            // alert("Data submitted successfully!");

            document.getElementById("blood-form").reset();
            window.open("blood_summary.html","_self");
          })  
          .catch((error) => {
            console.error("Error:", error);
            alert("There was an error submitting the form.");
          });
      });
  });


  function home_redirect()
{
    window.location.href = "../index.html";
}
  
function history_back() { 
  window.history.back();  
} 