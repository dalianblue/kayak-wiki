<?php
/**
 * wx-log.php — 微信JS-SDK设备端错误回传 (1202诊断期)
 * POST body: JSON {err|ok, url}
 * 落盘: /tmp/kayak_wx_beacon.jsonl (append-only, 诊断完毕后端点可下线)
 */
header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: https://kayakpedia.cn');
$ref = $_SERVER['HTTP_REFERER'] ?? '';
if ($ref !== '' && stripos($ref, 'kayakpedia.cn') === false) {
    echo json_encode(['ok' => false]);
    exit;
}
// v8: GET通道(Image兜底, m=URL编码JSON串; fetch POST被客户端吞时的保底)
if (isset($_GET['m'])) {
    $line = json_encode([
        'ts' => date('Y-m-d H:i:s'),
        'ua' => substr($_SERVER['HTTP_USER_AGENT'] ?? '', 0, 80),
        'msg' => substr(strval($_GET['m']), 0, 600),
        'url' => substr(strval($_GET['d'] ?? ''), 0, 200),
    ], JSON_UNESCAPED_UNICODE);
    file_put_contents('/tmp/kayak_wx_beacon.jsonl', $line . "\n", FILE_APPEND | LOCK_EX);
    echo json_encode(['ok' => true]);
    exit;
}
$raw = file_get_contents('php://input');
$d = json_decode($raw, true);
if (!is_array($d)) { echo json_encode(['ok' => false]); exit; }
$line = json_encode([
    'ts' => date('Y-m-d H:i:s'),
    'ua' => substr($_SERVER['HTTP_USER_AGENT'] ?? '', 0, 80),
    'msg' => substr(strval($d['err'] ?? $d['ok'] ?? ''), 0, 200),
    'url' => substr(strval($d['url'] ?? ''), 0, 200),
], JSON_UNESCAPED_UNICODE);
file_put_contents('/tmp/kayak_wx_beacon.jsonl', $line . "\n", FILE_APPEND | LOCK_EX);
echo json_encode(['ok' => true]);
