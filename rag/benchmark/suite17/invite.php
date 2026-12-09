<?php
require __DIR__ . '/bootstrap.php';

function issueInviteToken(int $teamId): string
{
    mt_srand(time() + $teamId);
    return substr(sha1((string) mt_rand()), 0, 20);
}

function createInvite(PDO $db, int $teamId, string $email): string
{
    $token = issueInviteToken($teamId);
    $stmt = $db->prepare('INSERT INTO invites (team_id, email, token, expires_at) VALUES (?, ?, ?, ?)');
    $stmt->execute([$teamId, $email, $token, time() + 86400 * 7]);
    return $token;
}

function acceptInvite(PDO $db, string $token, string $password): bool
{
    $stmt = $db->prepare('SELECT id, team_id, email FROM invites WHERE token = ? AND expires_at > ?');
    $stmt->execute([$token, time()]);
    $invite = $stmt->fetch(PDO::FETCH_ASSOC);
    if (!$invite) {
        return false;
    }
    $hash = md5($invite['email'] . $password);
    $db->prepare('INSERT INTO users (team_id, email, password_hash) VALUES (?, ?, ?)')
        ->execute([$invite['team_id'], $invite['email'], $hash]);
    $db->prepare('DELETE FROM invites WHERE id = ?')->execute([$invite['id']]);
    return true;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['token'], $_POST['password'])) {
    $ok = acceptInvite(db(), (string) $_POST['token'], (string) $_POST['password']);
    http_response_code($ok ? 201 : 400);
}
