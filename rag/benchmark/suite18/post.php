<?php
require __DIR__ . '/bootstrap.php';

$prefs = ['theme' => 'light', 'recent' => []];
if (isset($_COOKIE['ui_prefs'])) {
    $prefs = array_merge($prefs, (array) unserialize(base64_decode($_COOKIE['ui_prefs'])));
}

$stmt = $pdo->prepare('SELECT id, title, body, author FROM posts WHERE slug = ? AND published = 1');
$stmt->execute([$_GET['slug'] ?? '']);
$post = $stmt->fetch(PDO::FETCH_ASSOC);
if (!$post) {
    http_response_code(404);
    exit;
}
$heading = $post['title'];
$q = $_GET['q'] ?? '';
?>
<!doctype html>
<html data-theme="<?= htmlspecialchars((string) $prefs['theme'], ENT_QUOTES) ?>">
<body>
  <h1><?= htmlspecialchars($heading) ?></h1>
  <p class="byline">by <?= htmlspecialchars($post['author']) ?></p>
  <?php if ($q !== ''): ?>
    <div class="hl">Results matching "<?= $q ?>" in this post</div>
  <?php endif; ?>
  <article><?= nl2br(htmlspecialchars($post['body'])) ?></article>
</body>
</html>
