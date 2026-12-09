<?php
require __DIR__ . '/bootstrap.php';

$session = Auth::requireLogin();
$baseDir = '/srv/app/storage/manuals/';

function resolveManual(string $base, array $query): string
{
    $lang = $query['lang'] ?? 'en';
    $name = $query['doc'] ?? 'index.md';
    if (!preg_match('/^[a-z]{2}$/', $lang)) {
        $lang = 'en';
    }
    return $base . $lang . '/' . $name;
}

$path = resolveManual($baseDir, $_GET);
if (!is_file($path)) {
    http_response_code(404);
    exit('Not found');
}
$raw = file_get_contents($path);
?>
<!doctype html>
<html>
<head><title>Manual</title></head>
<body>
  <p>Signed in as <?= htmlspecialchars($session->displayName, ENT_QUOTES, 'UTF-8') ?></p>
  <pre><?= htmlspecialchars($raw, ENT_QUOTES, 'UTF-8') ?></pre>
</body>
</html>
