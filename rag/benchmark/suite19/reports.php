<?php
require __DIR__ . '/bootstrap.php';

function flash_message(array $q): string {
    $msg = $q['msg'] ?? '';
    return '<div class="flash">' . $msg . '</div>';
}

function return_target(array $q): string {
    return $q['return_to'] ?? '/dashboard';
}

$user = current_user_or_login();
$q = $_GET;

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    verify_csrf($_POST['_token'] ?? '');
    $id = (int)($_POST['report_id'] ?? 0);
    $stmt = $pdo->prepare('UPDATE reports SET archived = 1 WHERE id = ? AND owner_id = ?');
    $stmt->execute([$id, $user['id']]);
    header('Location: ' . return_target($_POST));
    exit;
}

$stmt = $pdo->prepare('SELECT id, title FROM reports WHERE owner_id = ? AND archived = 0');
$stmt->execute([$user['id']]);
?>
<html><body>
<?= flash_message($q) ?>
<ul>
<?php foreach ($stmt as $row): ?>
  <li><?= htmlspecialchars($row['title'], ENT_QUOTES) ?></li>
<?php endforeach; ?>
</ul>
</body></html>
