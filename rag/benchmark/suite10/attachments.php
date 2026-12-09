<?php
require __DIR__ . '/bootstrap.php';

$pdo = db();
$userId = require_login();
$base = realpath(__DIR__ . '/storage/attachments');

$id = filter_input(INPUT_GET, 'id', FILTER_VALIDATE_INT);
if ($id === false || $id === null) {
    http_response_code(400);
    exit;
}

$stmt = $pdo->prepare('SELECT name, stored_path FROM attachments WHERE id = ? AND owner_id = ?');
$stmt->execute([$id, $userId]);
$row = $stmt->fetch(PDO::FETCH_ASSOC);
if (!$row) {
    http_response_code(404);
    echo '<p>No attachment ' . htmlspecialchars((string)$id, ENT_QUOTES, 'UTF-8') . '</p>';
    exit;
}

$path = realpath($base . '/' . $row['stored_path']);
if ($path === false || strpos($path, $base . DIRECTORY_SEPARATOR) !== 0) {
    http_response_code(403);
    exit;
}

header('Content-Type: application/octet-stream');
header('Content-Disposition: attachment; filename="' . rawurlencode($row['name']) . '"');
readfile($path);
