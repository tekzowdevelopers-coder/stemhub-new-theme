<?php
/**
 * Tekzow STEMHub — free demo class booking handler.
 * Receives the pop-up form (assets/js/main.js) and emails it to the team.
 * Replies with plain "success" or "error" (same contract as school-mail.php / student-mail.php).
 */

// ---- settings -------------------------------------------------------------
$TO        = 'joinus@tekzowstemhub.com';          // where bookings are sent (comma-separate for more)
$FROM      = 'no-reply@tekzowstemhub.com';        // must be an address on your own domain
$FROM_NAME = 'Tekzow STEMHub Website';
// ---------------------------------------------------------------------------

header('Content-Type: text/plain; charset=utf-8');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); exit('error'); }

// Spam trap: real visitors never fill the hidden "website" field.
if (!empty($_POST['website'])) { exit('success'); }

function field($key, $max = 200) {
    $v = isset($_POST[$key]) ? trim((string) $_POST[$key]) : '';
    $v = preg_replace('/[\r\n\t]+/', ' ', $v);          // no header injection / line breaks
    return mb_substr(strip_tags($v), 0, $max);
}

$data = [
    "Parent's name"  => field('parent_name'),
    'Phone'          => field('phone', 20),
    'Email'          => field('email', 120),
    "Child's name"   => field('child_name'),
    "Child's age"    => field('child_age', 20),
    'Centre'         => field('centre', 40),
    'Interested in'  => field('program', 40),
    'Preferred time' => field('preferred_time', 40),
    'Offer won'      => field('offer', 120),
    'Booked from'    => field('page', 200),
];

// Required fields
foreach (["Parent's name", 'Phone', "Child's name", "Child's age", 'Centre'] as $req) {
    if ($data[$req] === '') { exit('error'); }
}
$digits = preg_replace('/\D/', '', $data['Phone']);
if (strlen($digits) < 10 || strlen($digits) > 13) { exit('error'); }
if ($data['Email'] !== '' && !filter_var($data['Email'], FILTER_VALIDATE_EMAIL)) { $data['Email'] = ''; }

$data['Submitted'] = date('d M Y, h:i A') . ' (server time)';

// ---- build the email ----------------------------------------------------------
$subject = 'New demo booking: ' . $data["Child's name"] . ' (' . $data["Child's age"] . ') – ' . $data['Centre'];

$rows = '';
foreach ($data as $label => $value) {
    if ($value === '') continue;
    $rows .= '<tr><td style="padding:8px 14px;background:#f3f7fc;font-weight:600;color:#0c183c;white-space:nowrap">'
           . htmlspecialchars($label) . '</td><td style="padding:8px 14px;color:#2f3b5c">'
           . htmlspecialchars($value) . '</td></tr>';
}
$wa   = 'https://wa.me/' . (strlen($digits) === 10 ? '91' . $digits : $digits);
$body = '<div style="font-family:Arial,sans-serif;max-width:560px">'
      . '<h2 style="color:#0c183c;margin:0 0 6px">New free demo booking</h2>'
      . '<p style="color:#5a6684;margin:0 0 16px">Submitted from the website demo pop-up.</p>'
      . '<table cellspacing="0" style="border-collapse:collapse;width:100%;border:1px solid #d6e0ee">' . $rows . '</table>'
      . '<p style="margin:18px 0 0"><a href="tel:+' . htmlspecialchars(strlen($digits) === 10 ? '91' . $digits : $digits) . '">Call parent</a> · '
      . '<a href="' . htmlspecialchars($wa) . '">WhatsApp parent</a></p></div>';

$headers  = "MIME-Version: 1.0\r\n";
$headers .= "Content-Type: text/html; charset=UTF-8\r\n";
$headers .= 'From: ' . $FROM_NAME . ' <' . $FROM . ">\r\n";
if ($data['Email'] !== '') { $headers .= 'Reply-To: ' . $data["Parent's name"] . ' <' . $data['Email'] . ">\r\n"; }

$encodedSubject = '=?UTF-8?B?' . base64_encode($subject) . '?=';
$ok = @mail($TO, $encodedSubject, $body, $headers, '-f' . $FROM);
if (!$ok) { $ok = @mail($TO, $encodedSubject, $body, $headers); }   // some hosts reject the -f option

echo $ok ? 'success' : 'error';
