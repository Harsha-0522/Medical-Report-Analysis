document.addEventListener("DOMContentLoaded", function () {
  const data_image = sessionStorage.getItem("key");
  const data = JSON.parse(data_image);
  const para = document.getElementById("paragraph");
  para.innerText = data["description"];
});
function home_redirect()
{
    window.location.href = "../index.html";
}
function history_back() { 
  window.history.back();  
} 