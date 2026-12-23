<?php 
  session_start();
  if(isset($_SESSION['unique_id'])){
    header("location: users.php");
  }
?>

<?php include_once "header.php"; ?>

<body>
  <div class="header">
    <div class="logo"><a style="text-decoration: none; color: #e95057;" href="index.html">vitalysis</a></div>
    <input type="checkbox" id="nav_check" hidden>
    <nav>
      <ul>
        <li>
          <a href="index.html" >Home</a>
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
    <section class="form login">
      <header>LOGIN</header>
      <form action="#" method="POST" enctype="multipart/form-data" autocomplete="off">
        <div class="error-text"></div>
        <div class="field input">
          <label>Email Address</label>
          <input type="text" name="email" placeholder="Enter your email" value="vitalysis@gmail.com" required>
        </div>
        <div class="field input">
          <label>Password</label>
          <input type="password" name="password" placeholder="Enter your password" required>
          <i class="fas fa-eye"></i>
        </div>
        <div class="field button">
          <input type="submit" name="submit" value="Continue to Chat">
        </div>
      </form>
      <div class="link">Not yet signed up? <a href="index.php">Signup now</a></div>
    </section>
  </div>

  <script src="javascript/pass-show-hide.js"></script>
  <script src="javascript/login.js"></script>

</body>

</html>