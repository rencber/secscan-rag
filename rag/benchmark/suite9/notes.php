<?php
require_once __DIR__ . '/bootstrap.php';

session_start();
if (empty($_SESSION['user_id'])) {
    header('Location: /login');
    exit;
}

$defaults = ['theme' => 'light', 'lang' => 'en', 'per_page' => 25];
$prefs = $defaults;
if (isset($_COOKIE['ui_prefs'])) {
    $decoded = unserialize(base64_decode($_COOKIE['ui_prefs']));
    if (is_array($decoded)) {
        $prefs = array_merge($defaults, $decoded);
    }
}
$perPage = max(1, min(100, (int)$prefs['per_page']));

$stmt = $pdo->prepare('SELECT id, title, updated_at FROM notes WHERE owner_id = ? ORDER BY updated_at DESC LIMIT ?');
$stmt->bindValue(1, (int)$_SESSION['user_id'], PDO::PARAM_INT);
$stmt->bindValue(2, $perPage, PDO::PARAM_INT);
$stmt->execute();
$notes = $stmt->fetchAll(PDO::FETCH_ASSOC);
?>
<!doctype html>
<html lang="<?= htmlspecialchars((string)$prefs['lang'], ENT_QUOTES) ?>">
<body class="theme-<?= htmlspecialchars((string)$prefs['theme'], ENT_QUOTES) ?>">
<h1>My notes</h1>
<ul>
<?php foreach ($notes as $n): ?>
  <li>
    <a href="/notes/<?= (int)$n['id'] ?>"><?= htmlspecialchars($n['title'], ENT_QUOTES) ?></a>
    <small><?= htmlspecialchars($n['updated_at'], ENT_QUOTES) ?></small>
  </li>
<?php endforeach; ?>
</ul>
</body>
</html>
