<?php
include "db_conn.php";

// Handle form submission
if (isset($_POST["submit"])) {
    $first_name = $_POST['fname'];
    $last_name = $_POST['lname'];
    $email = $_POST['email'];
    $dr = $_POST['dr'];
    $password = $_POST['password']; // Plain text password

    // Encrypt the password using bcrypt
    $hashed_password = password_hash($password, PASSWORD_DEFAULT);

    // Handle image upload
    if (isset($_FILES['image']) && $_FILES['image']['error'] === UPLOAD_ERR_OK) {
        $img_name = $_FILES['image']['name'];
        $tmp_name = $_FILES['image']['tmp_name'];

        // Move uploaded image to the images directory
        $upload_dir = __DIR__ . '/../php/images/';
        $new_img_name = uniqid() . '_' . $img_name;
        $destination = $upload_dir . $new_img_name;

        if (move_uploaded_file($tmp_name, $destination)) {
            // Insert new user information into the database
            $insert_sql = "INSERT INTO `users` (`fname`, `lname`, `password`, `dr`, `img` ,'email') VALUES ('$first_name', '$last_name', '$hashed_password', '$dr', '$new_img_name','$email')";
            $insert_result = mysqli_query($conn, $insert_sql);

            if ($insert_result) {
                header("Location: tableofuser.php?msg=New user added successfully");
                exit();
            } else {
                echo "Failed to add new user: " . mysqli_error($conn);
            }
        } else {
            echo "Failed to move uploaded file.";
        }
    } else {
        echo "Error uploading file.";
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <!-- Head content -->
</head>
<body>
    <!-- Navbar and other HTML content -->
    <div class="container">
        <h2>Add New User</h2>
        <form method="post" enctype="multipart/form-data">
            <input type="text" name="fname" placeholder="First Name">
            <input type="text" name="lname" placeholder="Last Name">
            <input type="file" name="image">
            <select name="dr">
                <option value="Dr">Dr</option>
                <option value="user">User</option>
            </select>
            <input type="email" name="email" placeholder="email">
            <input type="password" name="password" placeholder="Password">
            <button type="submit" name="submit">Add User</button>
        </form>
    </div>
    <!-- Bootstrap script and other HTML content -->
</body>
</html>
