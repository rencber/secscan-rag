<?php
declare(strict_types=1);

const INVOICE_DIR = '/srv/invoices';

function db(): PDO {
    $pdo = new PDO(getenv('DB_DSN'), getenv('DB_USER'), getenv('DB_PASS'));
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
    $pdo->setAttribute(PDO::ATTR_EMULATE_PREPARES, false);
    return $pdo;
}

session_start();
$userId = $_SESSION['user_id'] ?? null;
if ($userId === null) { http_response_code(401); exit; }

$number = (string)($_GET['number'] ?? '');
$stmt = db()->prepare('SELECT file_name, title FROM invoices WHERE number = ? AND owner_id = ?');
$stmt->execute([$number, $userId]);
$row = $stmt->fetch(PDO::FETCH_ASSOC);
if (!$row) { http_response_code(404); exit; }

$base = realpath(INVOICE_DIR);
$path = realpath(INVOICE_DIR . '/' . $row['file_name']);
if ($base === false || $path === false || strpos($path, $base . DIRECTORY_SEPARATOR) !== 0) {
    http_response_code(404); exit;
}

$prefs = json_decode($_COOKIE['view_prefs'] ?? '{}', true);
if (is_array($prefs) && ($prefs['inline'] ?? false) === true) {
    header('Content-Type: application/pdf');
    header('X-Content-Type-Options: nosniff');
    readfile($path);
    exit;
}
echo '<h1>' . htmlspecialchars((string)$row['title'], ENT_QUOTES, 'UTF-8') . '</h1>';
echo '<a href="?number=' . rawurlencode($number) . '">Refresh</a>';
