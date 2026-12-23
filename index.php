<?php 
  session_start();
  if(isset($_SESSION['unique_id'])){
    header("location: users.php");
  }
?>

<?php include_once "header.php"; ?>

<head>
  <script src="https://www.google.com/recaptcha/enterprise.js?render=6Le36bopAAAAAFFwd4NQfkFp4597_INd33UsoUmf"></script>
  <!-- Your code -->
</head>

<body>
  <div class="header">
    <div class="logo"><a style="text-decoration: none; color: #e95057;" href="index.html">vitalysis</a></div>
    <input type="checkbox" id="nav_check" hidden>
    <nav>
      <ul>
        <li>
          <a href="index.html">Home</a>
        </li>
        <li>
          <a href="login.php"> DR Chat</a>
        </li>
        <li>
          <a href="http://127.0.0.1:552/medical_chat">Chat Bot</a>
        </li>
        <li>
          <a href="about-us.html">About</a>
        </li>
        <li>
          <a href="login.php" class="login active">LOGIN</a>
        </li>
      </ul>
    </nav>
    <label for="nav_check" class="hamburger">
      <div></div>
      <div></div>
    </label>
  </div>
  <div class="wrapper">
    <section class="form signup">
      <header>SIGNUP</header>
      <form action="#" method="POST" enctype="multipart/form-data" autocomplete="off">
        <div class="error-text"></div>
        <div class="name-details">
          <div class="field input">
            <label>First Name</label>
            <input type="text" name="fname" placeholder="First name" required>
          </div>
          <div class="field input">
            <label>Last Name</label>
            <input type="text" name="lname" placeholder="Last name" required>
          </div>
        </div>
        <div class="field input">
          <label>Email Address</label>
          <input type="text" name="email" placeholder="Enter your email" required>
        </div>
        <div class="field input">
          <label>Password</label>
          <input type="password" name="password" placeholder="Enter new password" required>
          <i class="fas fa-eye"></i>
        </div>
        <div class="field image">
          <label>Select Image</label>
          <input type="file" name="image" accept="image/x-png,image/gif,image/jpeg,image/jpg" required>
        </div>

        <div class="field button">
          <input type="submit" name="submit" value="Continue to Chat">
        </div>
      </form>
      <div class="link">Already signed up? <a href="login.php">Login now</a></div>
    </section>
  </div>

  <script src="javascript/pass-show-hide.js"></script>
  <script src="javascript/signup.js"></script>
  <!-- Replace the variables below. -->
  <script>
    function onSubmit(token) {
      document.getElementById("demo-form").submit();
    }
  </script>
</body>

</html>