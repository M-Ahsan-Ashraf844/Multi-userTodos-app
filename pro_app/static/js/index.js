
function comp(event) {
   event.preventDefault(); 

   const clickedElement = event.target;

   clickedElement.innerHTML = "Completed";
}
