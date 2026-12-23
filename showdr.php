<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css"
        integrity="sha384-xOolHFLEh07PJGoPkLv1IbcEPTNtaed2xpHsD9ESMhqIYd0nLMwNLD69Npy4HI+N" crossorigin="anonymous">
</head>

<style>
    .box1 h2 {
        float: left;
    }

    .box1 button {
        float: right;
    }
</style>

<body>
    <?php
    $hostname = "localhost";
    $username = "root";
    $password = "";
    $dbname = "chatapp";

    $conn = mysqli_connect($hostname, $username, $password, $dbname);
    if (!$conn) {
        echo "Database connection error" . mysqli_connect_error();
    }
    ?>

    <h1>dr table</h1>

    <div class="container">
        <div class="box1">
            <h2>ALL DOCTOR'S</h2>
            <button type="button" class="btn btn-primary" data-toggle="modal" data-target="#exampleModal"> ADD DOCTOR'S
            </button>
        </div>

        <table class="table table-hover table-striped">
            <thead>
                <tr>
                    <th>id</th>
                    <th>unic_id</th>
                    <th>fname</th>
                    <th>lname</th>
                    <th>password</th>
                    <th>status</th>
                    <th>update</th>
                    <th>delete</th>
                </tr>
            </thead>

            <tbody>
                <?php
                $query = "SELECT * FROM dr";
                $result = mysqli_query($conn, $query);
                if (!$result) {
                    die("Query failed" );
                } else {
                    while ($row = mysqli_fetch_assoc($result)) {
                ?>
                <tr>
                    <td><?php echo $row['dr_id']; ?></td>
                    <td><?php echo $row['dr_unique_id']; ?></td>
                    <td><?php echo $row['dr_fname']; ?></td>
                    <td><?php echo $row['dr_lname']; ?></td>
                    <td><?php echo $row['dr_password']; ?></td>
                    <td><?php echo $row['dr_status']; ?></td>
                    <td></td>
                    <td></td>
                </tr>
                <?php
                    }
                }
                ?>
            </tbody>
        </table>
      <?php
      
      if (isset($_GET['message'])){
        echo"<h6>".$_GET['massage']."</h6>";
      }
      
      ?>
      
        <form action="php/insert-dr.php" method="post">
            <div class="modal fade" id="exampleModal" tabindex="-1" aria-labelledby="exampleModalLabel"
                aria-hidden="true">
                <div class="modal-dialog">
                    <div class="modal-content">
                        <div class="modal-header">
                            <h5 class="modal-title" id="exampleModalLabel">create account</h5>
                            <button type="button" class="close" data-dismiss="modal" aria-label="Close">
                                <span aria-hidden="true">&times;</span>
                            </button>
                        </div>
                        <div class="modal-body">
                            <div class="form-group">
                                <label for="dr_fname">First Name</label>
                                <input type="text" name="dr_fname" class="form-control">
                            </div>

                            <div class="form-group">
                                <label for="dr_lname">Last Name</label>
                                <input type="text" name="dr_lname" class="form-control">
                            </div>

                            <div class="form-group">
                                <label for="dr_email">Email</label>
                                <input type="text" name="dr_email" class="form-control">
                            </div>

                            <div class="form-group">
                                <label for="dr_password">password</label>
                                <input type="text" name="dr_password" class="form-control">
                            </div>

                            <div class="form-group">
                                <label for="dr_img">Select Image</label>
                                <br>
                                <input type="file" name="dr_img" accept="image/x-png,image/gif,image/jpeg,image/jpg"
                                    >
                            </div>

                        </div>
                        <div class="modal-footer">
                            <button type="button" class="btn btn-secondary" data-dismiss="modal">Close</button>
                            <input type="submit" class="btn btn-primary" name="add-dr" value="add">
                        </div>
                    </div>
                </div>
            </div>
        </form>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/jquery@3.5.1/dist/jquery.slim.min.js"
        integrity="sha384-DfXdz2htPH0lsSSs5nCTpuj/zy4C+OGpamoFVy38MVBnE+IbbVYUew+OrCXaRkfj" crossorigin="anonymous">
    </script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.bundle.min.js"
        integrity="sha384-Fy6S3B9q64WdZWQUiU+q4/2Lc9npb8tCaSX9FK7E8HnRr0Jz8D6OP9dO5Vg3Q9ct" crossorigin="anonymous">
    </script>
</body>

</html>