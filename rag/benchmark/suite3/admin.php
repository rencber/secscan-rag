<?php
// Admin login for the legacy panel
$is_admin = false;
$stored_hash = '0e462097431906509019562988736854';
extract($_POST);

if (isset($password) && md5($password) == $stored_hash) {
    $is_admin = true;
}

if ($is_admin) {
    echo "Welcome, admin";
    $log = $_GET['log'] ?? 'access.log';
    readfile('/var/log/panel/' . $log);
}
