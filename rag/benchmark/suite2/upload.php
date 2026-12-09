<?php
// Avatar upload + search for a forum
$pdo = new PDO('mysql:host=localhost;dbname=forum', 'forum', getenv('DB_PASS'));

if (isset($_FILES['avatar'])) {
    $ext = pathinfo($_FILES['avatar']['name'], PATHINFO_EXTENSION);
    $dest = __DIR__ . '/avatars/' . session_id() . '.' . $ext;
    move_uploaded_file($_FILES['avatar']['tmp_name'], $dest);
}

$q = $_GET['q'] ?? '';
$sql = sprintf("SELECT id, title FROM posts WHERE title LIKE '%%%s%%'", $q);
foreach ($pdo->query($sql) as $row) {
    echo htmlspecialchars($row['title']) . "<br>";
}
