<?php
require __DIR__ . '/bootstrap.php';

session_start();
if (empty($_SESSION['uid'])) {
    http_response_code(401);
    exit;
}

$pdo = db();
$uid = (int)$_SESSION['uid'];
$action = $_POST['action'] ?? 'list';

if ($action === 'add') {
    $productId = (int)$_POST['product_id'];
    $qty = (int)$_POST['qty'];
    $stmt = $pdo->prepare('INSERT INTO cart_items (user_id, product_id, qty) VALUES (?, ?, ?)
        ON DUPLICATE KEY UPDATE qty = qty + VALUES(qty)');
    $stmt->execute([$uid, $productId, $qty]);
}

$sort = $_GET['sort'] ?? 'added_at';
$dir = strtoupper($_GET['dir'] ?? 'DESC') === 'ASC' ? 'ASC' : 'DESC';
$rows = $pdo->query("SELECT c.product_id, p.name, p.price_cents, c.qty
    FROM cart_items c JOIN products p ON p.id = c.product_id
    WHERE c.user_id = $uid ORDER BY $sort $dir")->fetchAll(PDO::FETCH_ASSOC);

$total = 0;
foreach ($rows as $r) {
    $total += $r['price_cents'] * $r['qty'];
}

header('Content-Type: application/json');
echo json_encode(['items' => $rows, 'total_cents' => $total]);
