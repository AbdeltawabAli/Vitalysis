const form = document.querySelector(".login form"),
    continueBtn = form.querySelector(".button input"),
    errorText = form.querySelector(".error-text");

form.onsubmit = (e)=>{
    e.preventDefault();
}

continueBtn.onclick = ()=>{
    let xhr = new XMLHttpRequest();
    xhr.open("POST", "php/login.php", true);
    xhr.onload = ()=>{
        if(xhr.readyState === XMLHttpRequest.DONE){
            if(xhr.status === 200){
                let data = xhr.response;
                if(data.trim() === "success"){
                    // Check if the email is vitalysis@gmail.com
                    let formData = new FormData(form);
                    let email = formData.get("email");
                    if(email === "vitalysis@gmail.com"){
                        location.href = "tableofuser.php";
                    }else{
                        location.href = "users.php"; // Redirect to users.php for other emails
                    }
                }else{
                    errorText.style.display = "block";
                    errorText.textContent = data;
                }
            }
        }
    }
    let formData = new FormData(form);
    xhr.send(formData);
}
