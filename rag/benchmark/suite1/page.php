<?php
// Tiny CMS front controller
session_start();
$db = new PDO('sqlite:/var/www/cms.db');

$page = isset($_GET['page']) ? $_GET['page'] : 'home';
include __DIR__ . '/pages/' . $page . '.php';

if (isset($_POST['comment'])) {
    $stmt = $db->prepare('INSERT INTO comments (body) VALUES (?)');
    $stmt->execute([$_POST['comment']]);
}

foreach ($db->query('SELECT body FROM comments') as $row) {
    echo '<div class="comment">' . $row['body'] . '</div>';
}

if (isset($_COOKIE['prefs'])) {
    $prefs = unserialize(base64_decode($_COOKIE['prefs']));
}
