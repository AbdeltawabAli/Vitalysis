<?php
include "db_conn.php";

if (isset($_GET["id"])) {
    $id = mysqli_real_escape_string($conn, $_GET["id"]);

    $sql = "SELECT * FROM `users` WHERE user_id = '$id'";
    $result = mysqli_query($conn, $sql);

    if (mysqli_num_rows($result) > 0) {
        $row = mysqli_fetch_assoc($result);

        if (isset($_POST["submit"])) {
            $first_name = mysqli_real_escape_string($conn, $_POST['fname']);
            $last_name = mysqli_real_escape_string($conn, $_POST['lname']);
            $dr = mysqli_real_escape_string($conn, $_POST['dr']);


            // Check if a new image is uploaded
            if (isset($_FILES['image']) && $_FILES['image']['error'] === UPLOAD_ERR_OK) {
                $img_name = $_FILES['image']['name'];
                $tmp_name = $_FILES['image']['tmp_name'];
                $upload_dir = __DIR__ . '/../php/images/';
                $new_img_name = uniqid() . '_' . $img_name;
                $destination = $upload_dir . $new_img_name;

                // Move uploaded image to the images directory
                if (move_uploaded_file($tmp_name, $destination)) {
                    // Delete existing image if it's not the default image
                    if ($row['img'] !== 'default.jpg') {
                        unlink($upload_dir . $row['img']);
                    }
                    // Update user information in the database with new image filename
                    $update_sql = "UPDATE `users` SET `fname`='$first_name', `lname`='$last_name', `dr`='$dr', `img`='$new_img_name' WHERE user_id = '$id'";
                    $update_result = mysqli_query($conn, $update_sql);

                    if ($update_result) {
                        header("Location: tableofuser.php?msg=Data updated successfully");
                        exit();
                    } else {
                        echo "Failed to update: " . mysqli_error($conn);
                    }
                } else {
                    echo "Failed to move uploaded file.";
                }
            } else {
                // No new image uploaded, retain the existing image
                $update_sql = "UPDATE `users` SET `fname`='$first_name', `lname`='$last_name', `dr`='$dr' WHERE user_id = '$id'";
                $update_result = mysqli_query($conn, $update_sql);

                if ($update_result) {
                    header("Location: tableofuser.php?msg=Data updated successfully");
                    exit();
                } else {
                    echo "Failed to update: " . mysqli_error($conn);
                }
            }
        }
    } else {
        echo "User not found.";
    }
} else {
    echo "User ID not provided.";
}

if (isset($_POST["submit"])) {
    // Your existing code for updating basic information

    // Check if new password is provided and matches the confirmation
    $password = mysqli_real_escape_string($conn, $_POST['password']);
    $confirm_password = mysqli_real_escape_string($conn, $_POST['confirm_password']);

   // Check if new password is provided and matches the confirmation
if (!empty($password) && $password === $confirm_password) {
    // Hash the password before storing it in the database
    $hashed_password = password_hash($password, PASSWORD_DEFAULT);

    // Update the password in the database
    $update_password_sql = "UPDATE `users` SET `password`='$hashed_password' WHERE user_id = '$id'";
    $update_password_result = mysqli_query($conn, $update_password_sql);

    if ($update_password_result) {
        echo "Password updated successfully.";
    } else {
        echo "Failed to update password: " . mysqli_error($conn);
    }
} elseif (!empty($password) && $password !== $confirm_password) {
    echo "Passwords do not match.";
} else {
    echo "No new password provided.";
}

}


?>

<!DOCTYPE html>
<html lang="en">

<head>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            text-decoration: none;
            list-style: none;
            font-family: 'Poppins', sans-serif;
        }

        .body {
            background-color:#a1a1a191;
            height: 100vh;
        }

        body {
            background-image: url(../images/blue.jpg);
            background-repeat: no-repeat;
            background-position: left;
            background-size: cover;
            color: #fff;
            min-height: 100vh;
            padding: 0 10px;
        }


        /* --------------------- */
        .wrapper {
            padding-top: 20vh;
            margin: auto;
            max-width: 450px;
            width: 100%;
            border-radius: 16px;
        }

        .hedtext {
            text-align: center;
            font-weight: bold;
            color: #045481;
        }

        .form {
            padding: 25px 30px;
        }

        .form form {
            margin: 20px 0;
        }


        .form form .field {
            display: flex;
            margin-bottom: 10px;
            flex-direction: column;
            position: relative;
        }

        .form form .field label {
            margin-bottom: 2px;
            font-weight: bold;
            color: #045481;
        }



        .form form .field label {
            margin-bottom: 2px;
        }

        .form form .input input,
        select,
        option {
            height: 40px;
            width: 100%;
            font-size: 16px;
            padding: 0 10px;
            border-radius: 30px;

            border: 1px solid #ccc;
        }

        .form form .field input {
            outline: none;
        }

        .form form .image input {
            font-size: 17px;
        }

        .form form .button input,
        .button {
            height: 45px;
            border: none;
            font-size: 17px;
            color: #fff;
            border-radius: 30px;
            cursor: pointer;
            background-image: linear-gradient(155deg, #0771ab 22%, #46e4ff 88%);
        }

        ::-webkit-file-upload-button {
            color: #fff;
            background-image: linear-gradient(155deg, #0771ab 22%, #46e4ff 88%);
            padding: 5px 20px;
            border: none;
            border-radius: 50px;
            outline: none;
        }

        .form form .button input,
        .button {
            height: 45px;
            width: 100%;
            border: none;
            font-size: 17px;
            background-image: linear-gradient(155deg, #0771ab 22%, #46e4ff 88%);
            color: #fff;
            border-radius: 30px;
            cursor: pointer;

        }
    </style>
</head>

<link rel="stylesheet" href="../css/tablestyle.css">

<body>
    <div class="body">
        <!-- Navbar and other HTML content -->
        <div class="wrapper">
            <section class="form signup">
                <h1 class="hedtext">Edit User Information</h1>
                <form method="post" enctype="multipart/form-data">
                    <div class="field input">
                        <label> First name </label>
                        <input type="text" name="fname" value="<?php echo htmlspecialchars($row['fname']); ?>">
                    </div>
                    <div class="field input">
                        <label>Last Name</label>
                        <input type="text" name="lname" value="<?php echo htmlspecialchars($row['lname']); ?>">
                    </div>
                    <div class="field input">
                        <label>password</label>
                        <input type="password" name="password" placeholder="New Password">
                    </div>
                    <div class="field input">
                        <label>confirm password</label>
                        <input type="password" name="confirm_password" placeholder="Confirm New Password">
                    </div>

                    <div class="field input">
                        <label>Type</label>
                        <select name="dr" id="">
                            <option value="admin" <?php if($row['dr'] === 'admin') echo 'selected'; ?>>admin</option>
                            <option value="Dr" <?php if($row['dr'] === 'Dr') echo 'selected'; ?>>Dr</option>
                            <option value="user" <?php if($row['dr'] === 'user') echo 'selected'; ?>>user</option>
                        </select>
                    </div>
                    <div class="field input">
                        <label>Update image</label>
                        <input style="border: none;" type="file" name="image">
                    </div>
                    <button class="button" type="submit" name="submit">Update</button>
                </form>

            </section>
        </div>
        <!-- Bootstrap script and other HTML content -->
    </div>
</body>

</html>
