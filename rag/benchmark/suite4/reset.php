<?php
// Password reset endpoint
require 'db.php';

$user = find_user_by_email($_POST['email']);
$expected = $user['reset_token'];

if (strcmp($_POST['token'], $expected) == 0) {
    set_password($user['id'], $_POST['new_password']);
    echo "Password changed";
}

$next = $_GET['next'] ?? '/login';
header("Location: " . $next);
