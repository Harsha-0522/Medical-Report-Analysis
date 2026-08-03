document.addEventListener("DOMContentLoaded", function () {   
    document.getElementById("image-form").addEventListener("submit", async function (event) {
        event.preventDefault();

        const fileInput = document.getElementById("image-file");
        if (!fileInput.files.length) {
            alert("Please select an image.");
            return;
        }


        var toggle=document.getElementById("loading-screen");
        toggle.classList.add("show")
        
        
        const formData = new FormData();
        formData.append("file", fileInput.files[0]);

        try {
            const response = await fetch("http://127.0.0.1:8000/record/image/", {
                method: "POST",
                body: formData,
            });

            const result = await response.json();
            sessionStorage.setItem("key",JSON.stringify(result));
            window.open("image_summary.html","_self");
            // document.getElementById("result").innerText = result.description || "Error processing image.";
        } catch (error) {
            console.error("Error:", error);
            document.getElementById("result").innerText = "Error uploading image!!";
            document.getElementById("loading-screen").style.display = "none";
        }
    });


});

function history_back() { 
    window.history.back();  
} 

function home_redirect()
{
    window.location.href = "../index.html";
}

function loadFile(event) 
{
    var output = document.getElementById('output');
    output.src = URL.createObjectURL(event.target.files[0]);
    output.onload = function() 
    {
      URL.revokeObjectURL(output.src) 
    }
 };

