<?php
// Use a local test database and set these environment variables before starting PHP.
$hostname = getenv('VITALYSIS_DB_HOST') ?: '127.0.0.1';
$username = getenv('VITALYSIS_DB_USER') ?: '';
$password = getenv('VITALYSIS_DB_PASSWORD') ?: '';
$dbname = getenv('VITALYSIS_DB_NAME') ?: 'chatapp';

if ($username === '') {
    http_response_code(503);
    exit('Set VITALYSIS_DB_USER to connect to your local test database.');
}

$conn = mysqli_connect($hostname, $username, $password, $dbname);
if (!$conn) {
    http_response_code(503);
    exit('Could not connect to the local test database.');
}
mysqli_set_charset($conn, 'utf8mb4');
