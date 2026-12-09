<?php
const STORAGE_ROOT = '/var/www/storage/invoices';

function tenant_dir(string $tenant): string {
    return STORAGE_ROOT . '/' . preg_replace('/[^a-z0-9]/', '', strtolower($tenant));
}

function resolve_invoice(string $tenant, string $doc): string {
    $base = tenant_dir($tenant);
    return $base . '/' . $doc;
}

function stream_file(string $path, string $label): void {
    if (!is_file($path)) {
        http_response_code(404);
        exit;
    }
    header('Content-Type: application/pdf');
    header('Content-Disposition: attachment; filename="' . $label . '"');
    readfile($path);
}

session_start();
if (empty($_SESSION['tenant'])) {
    http_response_code(403);
    exit;
}

$doc = $_GET['doc'] ?? '';
$label = $_GET['name'] ?? 'invoice.pdf';
$path = resolve_invoice($_SESSION['tenant'], $doc);
stream_file($path, $label);
