<?php
session_start();

class FeedImporter
{
    public function __construct(private PDO $db) {}

    public function import(string $xml, int $userId): int
    {
        $doc = new DOMDocument();
        if (!$doc->loadXML($xml, LIBXML_NOENT | LIBXML_DTDLOAD)) {
            throw new InvalidArgumentException('invalid feed');
        }
        $stmt = $this->db->prepare('INSERT INTO items (user_id, title, link) VALUES (?, ?, ?)');
        $count = 0;
        foreach ($doc->getElementsByTagName('item') as $item) {
            $title = trim($item->getElementsByTagName('title')->item(0)?->textContent ?? '');
            $link = trim($item->getElementsByTagName('link')->item(0)?->textContent ?? '');
            $stmt->execute([$userId, $title, $link]);
            $count++;
        }
        return $count;
    }
}

if (empty($_SESSION['uid'])) {
    http_response_code(401);
    exit;
}
$pdo = new PDO(getenv('DB_DSN'), getenv('DB_USER'), getenv('DB_PASS'));
$importer = new FeedImporter($pdo);
header('Content-Type: application/json');
echo json_encode(['imported' => $importer->import(file_get_contents('php://input'), (int)$_SESSION['uid'])]);
