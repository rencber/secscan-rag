<?php
require __DIR__ . '/bootstrap.php';

function load_prefs(): array {
    if (!isset($_COOKIE['prefs'])) {
        return ['theme' => 'light', 'per_page' => 20];
    }
    return unserialize(base64_decode($_COOKIE['prefs']));
}

function fetch_comments(PDO $db, int $postId, int $limit): array {
    $st = $db->prepare('SELECT author, body, created_at FROM comments WHERE post_id = :p ORDER BY created_at DESC LIMIT :n');
    $st->bindValue(':p', $postId, PDO::PARAM_INT);
    $st->bindValue(':n', max(1, min($limit, 100)), PDO::PARAM_INT);
    $st->execute();
    return $st->fetchAll(PDO::FETCH_ASSOC);
}

$prefs = load_prefs();
$rows = fetch_comments($pdo, (int)($_GET['post'] ?? 0), (int)($prefs['per_page'] ?? 20));
?>
<div class="comments theme-<?= htmlspecialchars((string)$prefs['theme'], ENT_QUOTES) ?>">
<?php foreach ($rows as $row): ?>
  <article>
    <h4><?= htmlspecialchars($row['author'], ENT_QUOTES) ?></h4>
    <time><?= htmlspecialchars($row['created_at'], ENT_QUOTES) ?></time>
    <div class="body"><?= $row['body'] ?></div>
  </article>
<?php endforeach; ?>
</div>
