<?php include_once "header.php"; ?>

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
                    <a  href="http://127.0.0.1:552/medical_chat">Chat Bot</a>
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

    <div style="  background: #ffffff;
    color: black;" class="wrapper">
        <section class="form signup">
            <header>SIGNUP- admin</header>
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
                <div class="">
                    <input type="checkbox" id="dr" name="dr" value="dr">
                    <label for="dr"> DOCTOR</label><br>
                </div>

                <div class="field image">
                    <label>Select Image</label>
                    <input type="file" name="image" accept="image/x-png,image/gif,image/jpeg,image/jpg" required>
                </div>
                <div class="field button">
                    <input type="submit" name="submit" value="Continue to Chat">
                </div>
            </form>
        </section>
    </div>


    <script src="javascript/pass-show-hide.js"></script>
    <script src="javascript/signup-dr.js"></script>
    
</body>

</html>