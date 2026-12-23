<?php
// Include the database connection file
include "db_conn.php";

// Check if the user_id parameter is set in the URL
if (isset($_GET["id"])) {
    // Retrieve and sanitize the ID parameter to prevent SQL injection
    $id = mysqli_real_escape_string($conn, $_GET["id"]);

    // Construct the SQL query to delete the record
    $sql = "DELETE FROM `users` WHERE user_id = '$id'";

    // Execute the query
    $result = mysqli_query($conn, $sql);

    // Check if the deletion was successful
    if ($result) {
        // Redirect back to the main page with a success message
        header("Location: tableofuser.php?msg=Record deleted successfully");
        exit(); // Terminate the script after redirection
    } else {
        // Display an error message if the deletion failed
        echo "Failed to delete record: " . mysqli_error($conn);
    }
} else {
    // If the user_id parameter is not set, display an error message
    echo "Error: ID parameter is missing.";
}
?>
