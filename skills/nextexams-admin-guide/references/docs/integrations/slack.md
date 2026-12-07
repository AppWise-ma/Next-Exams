# Slack

Next Exams can bring exam events into a Slack channel, such as "Dana passed the Safety induction (90%)" or "Certificate 2026/0042 issued", through a relay such as n8n, Zapier or Make.

> **In short**
>
> - Next Exams has no Slack app of its own. Its webhooks send events in their own JSON format, not as Slack messages.
> - A relay (n8n, Zapier, Make or a small script) receives the event, writes the message and posts it to Slack.

## Why the Slack address alone does not work

A Slack **Incoming Webhook** expects a message, for example `{"text": "Hello"}`. A Next Exams webhook sends an event: `event`, `timestamp`, `site` and `data`. Pasted straight into Next Exams as the address of a webhook, Slack refuses the event, and the delivery ends **Failed** after five tries.

So the Slack address goes into the relay, not into Next Exams.

## How it works

1. A learner finishes an exam in Next Exams.
2. Next Exams sends the event to the relay, signed: `attempt.submitted` (already graded when the exam grades itself), then `attempt.graded` once a person has marked any essays.
3. The relay checks the signature, turns the event into a sentence and posts it to Slack.

## Step 1: the Slack Incoming Webhook

1. Sign in to Slack and open `api.slack.com/apps`.
2. Choose **Create New App**, then **From scratch**. Give the app a name and pick the workspace.
3. Open **Incoming Webhooks** and switch it on.
4. Click **Add New Webhook to Workspace**, choose the channel and click **Allow**.
5. Copy the address. It starts with `https://hooks.slack.com/services/`.

With n8n, Zapier or Make you can also use their own Slack module and sign in to Slack there, instead of an Incoming Webhook.

## Step 2: the relay

### With n8n, Zapier or Make

Receive the event as described in [n8n](n8n.md), [Zapier](zapier.md) or [Make](make.md), then add a step that posts to Slack: the service's Slack module, or an HTTP request to the Incoming Webhook with a JSON body such as:

```json
{
  "text": "Dana Kovacs passed Safety induction with 90%"
}
```

### With a small PHP script

The script stands on a server that Next Exams can reach. Keep the secret out of the web root, or read it from the environment.

```php
<?php
// relay.php: posts Next Exams events to a Slack Incoming Webhook.
const NEXTEXAMS_SECRET = 'the signing secret of the webhook';
const SLACK_WEBHOOK    = 'https://hooks.slack.com/services/…';

// 1. Check the signature over the body as it arrived.
$body     = file_get_contents('php://input');
$given    = $_SERVER['HTTP_X_NEXTEXAMS_SIGNATURE'] ?? '';
$expected = 'sha256=' . hash_hmac('sha256', $body, NEXTEXAMS_SECRET);

if (!hash_equals($expected, $given)) {
    http_response_code(401);
    exit;
}

$event = json_decode($body, true);
$data  = $event['data'] ?? [];

// 2. Turn the event into a sentence.
switch ($event['event'] ?? '') {
    case 'attempt.submitted':
    case 'attempt.graded':
        if (empty($data['is_graded'])) {
            // Still waits for hand marking: attempt.graded follows later.
            http_response_code(204);
            exit;
        }
        $text = sprintf(
            '%s %s %s (%s%%)',
            $data['examinee_name'],
            $data['passed'] ? 'passed' : 'did not pass',
            $data['exam_title'],
            $data['percent']
        );
        break;
    case 'certificate.issued':
        $text = sprintf('Certificate %s issued to %s for %s', $data['number'], $data['recipient_name'], $data['exam_title']);
        break;
    default:
        // ping and the events this channel does not need.
        http_response_code(204);
        exit;
}

// 3. Post it to Slack.
$ch = curl_init(SLACK_WEBHOOK);
curl_setopt_array($ch, [
    CURLOPT_POST           => true,
    CURLOPT_POSTFIELDS     => json_encode(['text' => $text]),
    CURLOPT_HTTPHEADER     => ['Content-Type: application/json'],
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT        => 5,
]);
curl_exec($ch);
curl_close($ch);

http_response_code(204);
```

## Step 3: the webhook in Next Exams

1. Open **Next Exams → Configuration → Webhooks** and click **New webhook**.
2. **Address**: the address of the relay (the n8n, Zapier or Make address, or your script).
3. **Name**: for example `Slack: results`.
4. **Events to send**: tick what the channel should see, for example **Attempt submitted**, **Attempt graded** and **Certificate issued**. An exam that grades itself sends only **Attempt submitted**, already graded.
5. Click **Add webhook**. Copy the **Signing secret** into the relay, then click **I have copied it**.
6. Click **Send test** on the webhook's card. The relay should answer 2xx to the `ping`.

## Think about who reads the channel

An attempt event holds the learner's name, the exam and the score. Post results only in a channel whose members may see them. Next Exams sends the values whatever the exam's result-release setting says, so a channel can learn a score before the learner does. Let the relay post only what the channel needs.

## Troubleshooting

| Symptom | Cause and cure |
|---|---|
| The delivery fails with HTTP 400 and the Slack address | The Slack address was put into Next Exams. Put the relay's address there instead |
| Nothing reaches the relay | Click **Send test** on the webhook and read the answer; check the **Deliveries** tab |
| The relay answers 401 | The signature does not match: an old secret, or the relay hashed parsed JSON instead of the raw body |
| Slack answers 404 or 410 | The Incoming Webhook was removed, or its channel deleted. Make a new one |
| A message repeats | Next Exams retried a delivery the relay answered too slowly. Answer within 8 seconds, and skip a repeated `X-NextExams-Delivery` id |

## Related pages

- [Microsoft Teams](microsoft-teams.md): the same for Teams
- [n8n](n8n.md), [Zapier](zapier.md) and [Make](make.md): relays
- [Payload data](../webhooks/payload.md) and [Verifying signatures](../webhooks/signatures.md)
