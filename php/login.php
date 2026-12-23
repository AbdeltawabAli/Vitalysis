<?php 
    session_start();
    include_once "config.php";

    // Function to get IP address of user
    function getUserIP() {
        $ip = $_SERVER['REMOTE_ADDR'];
        return $ip;
    }

    $email = mysqli_real_escape_string($conn, $_POST['email']);
    $password = mysqli_real_escape_string($conn, $_POST['password']);

    // Check if both email and password are provided
    if(!empty($email) && !empty($password)) {
        // Check if the user is temporarily locked out
        $ip = getUserIP();
        $attempts = $_SESSION['login_attempts'][$ip] ?? 0;
        $lockout_time = 180; // Lockout time in seconds (3 minutes)

        if ($attempts >= 23 && time() - $_SESSION['last_attempt_time'] < $lockout_time) {
            echo "You have exceeded the maximum number of login attempts. Please try again after 3 minutes.";
            exit;
        }

        // Query to check user credentials
        $sql = mysqli_query($conn, "SELECT * FROM users WHERE email = '{$email}' ");
        
        if(mysqli_num_rows($sql) > 0) {
            $row = mysqli_fetch_assoc($sql);
            $user_pass = md5($password);
            $enc_pass = $row['password']; // Assuming password column is present in both tables
            
            if($user_pass === $enc_pass) {
                $status = "Active now";
                $table_name = (isset($row['unique_id'])) ? 'users' : 'dr';
                
                // Update user status
                $sql2 = mysqli_query($conn, "UPDATE $table_name SET status = '{$status}' WHERE unique_id = {$row['unique_id']}");
                
                if($sql2) {
                    $_SESSION['unique_id'] = $row['unique_id'];
                    // Reset login attempts on successful login
                    unset($_SESSION['login_attempts'][$ip]);
                    echo "success";
                } else {
                    echo "Something went wrong. Please try again!";
                }
            } else {
                // Increment login attempts
                $_SESSION['login_attempts'][$ip] = ++$attempts;
                $_SESSION['last_attempt_time'] = time();
                echo "Email or Password is Incorrect!";
            }
        } else {
            echo "$email - This email does not exist!";
        }
    } else {
        echo "All input fields are required!";
    }
?>
