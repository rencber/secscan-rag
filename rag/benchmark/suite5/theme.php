<?php
// Theme switcher for the storefront
$allowed = ['light', 'dark', 'contrast'];

$theme = basename($_GET['theme'] ?? 'light');
if (!in_array($theme, $allowed, true)) {
    $theme = 'light';
}

include __DIR__ . '/themes/' . $_GET['theme'] . '.php';

$color = $_COOKIE['accent'] ?? '#336699';
echo '<style>:root { --accent: ' . htmlspecialchars($color) . '; }</style>';
echo "<a href='/shop?theme=" . htmlspecialchars($theme) . "'>Shop</a>";
