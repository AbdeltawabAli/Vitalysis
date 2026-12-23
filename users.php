<?php
session_start();
include_once "config.php";
$outgoing_id = $_SESSION['unique_id'];

// Check if the 'dr' column equals 'DR' in the 'users' table
$sql_check_dr = "SELECT * FROM users WHERE unique_id = {$outgoing_id} AND dr = 'DR'";
$query_check_dr = mysqli_query($conn, $sql_check_dr);

// Assume $dr_matches contains the number of rows where 'dr' column equals 'DR'
$dr_matches = mysqli_num_rows($query_check_dr);

// Initialize SQL query
if ($dr_matches > 0) { // If 'dr' column equals 'DR'
    // $sql = "SELECT * FROM users WHERE NOT unique_id = {$outgoing_id} ORDER BY user_id DESC";
    $sql = "SELECT * FROM users WHERE NOT unique_id = {$outgoing_id} AND dr != 'DR' ORDER BY user_id DESC";

    
} else { // If 'dr' column doesn't equal 'DR'
    $sql = "SELECT * FROM users WHERE NOT unique_id = {$outgoing_id} AND dr = 'DR' ORDER BY user_id DESC";
}

// Execute SQL query
$query = mysqli_query($conn, $sql);

$output = "";
if (!$query) {
    $output .= "Error: " . mysqli_error($conn); // Handling query execution error
} elseif (mysqli_num_rows($query) == 0) {
    $output .= "No users are available to chat";
} else {
    include_once "data.php"; // Assuming this file handles the display of fetched user data
}
echo $output;
?>
