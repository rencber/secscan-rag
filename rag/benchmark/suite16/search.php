<?php
declare(strict_types=1);

function db(): PDO {
    static $pdo = null;
    if ($pdo === null) {
        $pdo = new PDO(getenv('DB_DSN'), getenv('DB_USER'), getenv('DB_PASS'), [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
    }
    return $pdo;
}

$allowedSort = ['title' => 'title', 'newest' => 'published_at'];
$term = (string)($_GET['q'] ?? '');
$sort = $allowedSort[(string)($_GET['sort'] ?? '')] ?? 'published_at';

$stmt = db()->prepare("SELECT id, title FROM articles WHERE title LIKE :term ORDER BY $sort DESC LIMIT 25");
$stmt->execute([':term' => '%' . addcslashes($term, '%_\\') . '%']);
$rows = $stmt->fetchAll(PDO::FETCH_ASSOC);

$back = $_GET['back'] ?? '/';
if (!is_string($back) || !preg_match('#^/(?![/\\\\])[A-Za-z0-9/_-]*$#', $back)) {
    $back = '/';
}
?>
<h1>Results for "<?= htmlspecialchars($term, ENT_QUOTES, 'UTF-8') ?>"</h1>
<ul>
<?php foreach ($rows as $r): ?>
  <li><a href="/articles/<?= (int)$r['id'] ?>"><?= htmlspecialchars($r['title'], ENT_QUOTES, 'UTF-8') ?></a></li>
<?php endforeach; ?>
</ul>
<a href="<?= htmlspecialchars($back, ENT_QUOTES, 'UTF-8') ?>">Back</a>
