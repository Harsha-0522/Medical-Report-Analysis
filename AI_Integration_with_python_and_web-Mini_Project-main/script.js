function txt_redirect()
{
    location.href="tests/tests.html";
}

function img_redirect()
{
    location.href="image/image.html"

}

function popup() 
{
    const button=document.getElementById("button");
    button.classList.add("hide");    
    const popup = document.getElementById("popup-container");
    popup.classList?.remove("hide");
  }


  window.addEventListener('click', function(e)
  {   
    if (document.getElementById('popup-container').contains(e.target) || document.getElementById('button').contains(e.target) )
    {
      console.log("Clicked in");
    } 
    else
    {
        console.log("Clicked out");
        const button=document.getElementById("button");
        button.classList.remove("hide");    
        const popup = document.getElementById("popup-container");
        popup.classList?.add("hide");
    }
  });