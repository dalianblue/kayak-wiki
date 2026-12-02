<?php
/**
 * wx-sign.php — kayakpedia.cn 微信JS-SDK签名端点 (1202)
 * 改编自FAQ /www/wwwroot/default/app/wx-sign.php (1115定案: 复用科室号, 不申请新订阅号)
 * GET /wx-sign.php?url=<当前页面URL(含query, 去#)>
 * 依赖: 科室号JS安全域名含kayakpedia.cn(施主操作) + IP白名单123.56.29.111(已在)
 * 1202加: URL白名单(只签本域, 防开放签名滥用) + Referer纵深校验
 */
$config = parse_ini_file('/www/faq_secrets/wxapp.ini');
$appId = $config['appid'];
$secret = $config['appsecret'];

header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: https://kayakpedia.cn');

function httpGet($url) {
    $ch = curl_init($url);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_TIMEOUT, 10);
    $r = curl_exec($ch);
    curl_close($ch);
    return json_decode($r, true);
}
function cached($key, $fn) {
    $f = sys_get_temp_dir() . '/wx_' . md5($key) . '.json';
    if (file_exists($f)) {
        $d = json_decode(file_get_contents($f), true);
        if ($d && time() - $d['ts'] < 7000) return $d['val'];
    }
    $val = $fn();
    if ($val) file_put_contents($f, json_encode(['ts' => time(), 'val' => $val]), LOCK_EX);
    return $val;
}

$url = $_GET['url'] ?? '';
$url = explode('#', $url)[0];
$host = parse_url($url, PHP_URL_HOST);
if (!$url || !in_array($host, ['kayakpedia.cn', 'www.kayakpedia.cn'], true)) {
    echo json_encode(['ok' => false, 'error' => 'url not allowed']);
    exit;
}
$ref = $_SERVER['HTTP_REFERER'] ?? '';
if ($ref !== '' && stripos($ref, 'kayakpedia.cn') === false) {
    echo json_encode(['ok' => false, 'error' => 'referer not allowed']);
    exit;
}

$token = cached('token', function () use ($appId, $secret) {
    $d = httpGet("https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={$appId}&secret={$secret}");
    return $d['access_token'] ?? null;
});
if (!$token) { echo json_encode(['ok' => false, 'error' => 'token failed (IP白名单?)']); exit; }

$ticket = cached('ticket', function () use ($token) {
    $d = httpGet("https://api.weixin.qq.com/cgi-bin/ticket/getticket?type=jsapi&access_token={$token}");
    return ($d['errcode'] ?? 1) === 0 ? $d['ticket'] : null;
});
if (!$ticket) { echo json_encode(['ok' => false, 'error' => 'ticket failed']); exit; }

$nonce = substr(md5(uniqid()), 8, 16);
$ts = time();
$sign = sha1("jsapi_ticket={$ticket}&noncestr={$nonce}&timestamp={$ts}&url={$url}");
echo json_encode(['ok' => true, 'appId' => $appId, 'timestamp' => $ts, 'nonceStr' => $nonce, 'signature' => $sign]);
