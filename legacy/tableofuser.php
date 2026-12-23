<?php
include "db_conn.php";

// Handle search form submission
if(isset($_POST['search'])) {
    $searchTerm = $_POST['searchTerm'];

    // Search for records based on first name or last name
    $sql = "SELECT * FROM `users` WHERE `fname` LIKE '%$searchTerm%' OR `lname` LIKE '%$searchTerm%'";
    $result = mysqli_query($conn, $sql);
} else {
    // If search form is not submitted, fetch all records
    $sql = "SELECT * FROM `users`";
    $result = mysqli_query($conn, $sql);
}
?>

<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="stylesheet" href="../css/tablestyle.css">

  <!-- Bootstrap -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/css/bootstrap.min.css" rel="stylesheet"
    integrity="sha384-rbsA2VBKQhggwzxH7pPCaAqO46MgnOM80zW1RWuH61DGLwZJEdK2Kadq2F9CUG65" crossorigin="anonymous">

  <!-- Font Awesome -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css"
    integrity="sha512-iecdLmaskl7CVkqkXNQ/ZH/XLlvWZOJyj7Yy7tcenmpD1ypASozpmT/E0iPtmFIB46ZmdtAc9eNBvH0H/ZpiBw=="
    crossorigin="anonymous" referrerpolicy="no-referrer" />

  <title>PHP CRUD Application</title>
</head>

<body>
  <div class="body">
  <div class="header">
    <div class="logo"><a style="text-decoration: none; color: #e95057;" href="../index.html">vitalysis</a></div>
    <input type="checkbox" id="nav_check" hidden>
    <nav>
      <ul>
        <li>
          <a href="../index.html">Home</a>
        </li>
        <li>
          <a href="../php/views/login.php"> DR Chat</a>
        </li>
        <li>
          <a href="http://127.0.0.1:552/medical_chat">Chat Bot</a>
        </li>
        <li>
        <a href="../about-us.html">About</a>
        </li>
        <li>
          <a href="../php/views/login.php" class="login active">LOGIN</a>
        </li>
      </ul>
    </nav>
    <label for="nav_check" class="hamburger">
      <div></div>
      <div></div>
    </label>
  </div>

  <div class="container">
    <?php
        if (isset($_GET["msg"])) {
            $msg = $_GET["msg"];
            echo '<div class="alert alert-warning alert-dismissible fade show" role="alert">
            ' . $msg . '
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        </div>';
        }
        ?>
    <div class="row mb-3">
      <div class="col">
        <form action="" method="POST">
          <div class="input-group">
            <input type="text" class="form-control" placeholder="Search by First Name or Last Name" aria-label="Search"
              aria-describedby="button-addon2" name="searchTerm">
            <button class="btn btn-outline-secondary" type="submit" name="search" id="button-addon2">Search</button>
          </div>
        </form>
      </div>
    </div>

    <a href="../php/views/dr-signup.php" class="btn btn-dark mb-3">Add New</a>


    <table class="table  text-center">
      <thead class="table-dark">
        <tr>
          <th scope="col">ID</th>
          <th scope="col">img</th>
          <th scope="col">First Name</th>
          <th scope="col">Last Name</th>
          <th scope="col">email</th>
          <th scope="col">Type</th>
          <th scope="col">Action</th>
        </tr>
      </thead>
      <tbody>
        <?php
                while ($row = mysqli_fetch_assoc($result)) {
                ?>
        <tr>
          <td><?php echo $row["user_id"] ?></td>
          <td> <img src="../php/images/<?php echo $row['img']; ?>" alt="">

          </td>
          <td><?php echo $row["fname"] ?></td>
          <td><?php echo $row["lname"] ?></td>
          <td><?php echo $row["email"] ?></td>
          <td><?php echo $row["dr"] ?></td>
          <td>
            <a href="edit.php?id=<?php echo $row["user_id"] ?>" class="link-dark"><i
                class="fa-solid fa-pen-to-square fs-5 me-3"></i></a>
            <a href="delete.php?id=<?php echo $row["user_id"] ?>" class="link-dark"><i
                class="fa-solid fa-trash fs-5"></i></a>
          </td>
        </tr>
        <?php
                }
                ?>
      </tbody>
    </table>
  </div>

  <!-- Bootstrap -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"
    integrity="sha384-kenU1KFdBIe4zVF0s0G1M5b4hcpxyD9F7jL+jjXkk+Q2h455rYXK/7HAuoJl+0I4" crossorigin="anonymous">
  </script>

</div>
</body>

</html>
