# n8n

Next Exams can send its exam events to n8n, so a graded attempt, a pass or a new certificate starts a workflow: add a row to a Google Sheet, tag a learner in your CRM or mailing list, post in a team chat. n8n is a workflow tool you can use in the cloud or run on your own server.

> **What you need**
>
> - The **Webhooks** app switched on in **App Manager** (it is on by default).
> - A Next Exams role that may **manage** webhooks.
> - An n8n workflow that Next Exams can reach. A self-hosted n8n on your own server or network needs one extra setting: see [n8n on your own server](#n8n-on-your-own-server).

Next Exams sends each event as a signed JSON message (a webhook) to an address. n8n receives it with its **Webhook** node. The same mechanism is described in [Setting up webhooks](../webhooks/setup.md); this page shows it for n8n.

## How it works

1. Something happens in Next Exams, for example an attempt is graded.
2. Next Exams sends the event to n8n at once, as an HTTP `POST` with a JSON body.
3. n8n answers with a status 2xx and runs the rest of the workflow.

If n8n does not answer with a 2xx within 8 seconds, Next Exams tries again later: after 10, 20, 30 and then 40 minutes, five tries in all. The retries are sent by the scheduled task **Next Exams: Flush webhooks**. See [Delivery and retries](../webhooks/setup.md#delivery-and-retries).

## Step 1: the workflow in n8n

1. In n8n, create a new workflow.
2. Add a **Webhook** node as the first node.
3. Set **HTTP Method** to **POST**.
4. Set **Respond** to answer immediately, so n8n answers Next Exams before the slower steps run.
5. Copy the **Production URL** of the node.
6. **Activate** the workflow. The production URL works only while the workflow is active.

The node also shows a **Test URL**. It works only while n8n listens for a test event, which is handy for building the workflow (see [Get real data into n8n](#get-real-data-into-n8n)).

## Step 2: the webhook in Next Exams

1. Open **Next Exams → Configuration → Webhooks**.
2. On the **Webhooks** tab, click **New webhook**.
3. **Address**: paste the production URL of n8n.
4. **Name**: for example `n8n: graded attempts`. Left empty, the name is the address's host.
5. **Events to send**: tick what the workflow needs. **Attempt graded** is ticked for you. For every final result, tick **Attempt submitted** as well (see [Use the data in the workflow](#use-the-data-in-the-workflow)). Each group (**Attempts**, **Certificates**, **Access passes**) has a box that ticks the whole group.
6. Click **Add webhook**.
7. The **Signing secret** is shown. Click **Copy** and keep it for the signature check in n8n. Then click **I have copied it**.
8. On the webhook's card, click **Send test**. Next Exams sends a `ping` event and says which HTTP status n8n answered.

*The New webhook dialog with an n8n address. Only the events you tick are sent.*

You can show the signing secret again later from the webhook's menu (**Show signing secret**). Only the webhook's owner can see it.

## Step 3: what arrives in n8n

The Webhook node puts out one item. For an **Attempt graded** event it looks like this:

```json
{
  "headers": {
    "content-type": "application/json",
    "x-nextexams-event": "attempt.graded",
    "x-nextexams-signature": "sha256=…",
    "x-nextexams-delivery": "412",
    "user-agent": "NextExams-Webhook/1.0"
  },
  "params": {},
  "query": {},
  "body": {
    "event": "attempt.graded",
    "timestamp": "2026-12-07T10:15:02+00:00",
    "site": "https://www.example.com",
    "data": {
      "attempt_id": 263,
      "exam_id": 7,
      "exam_title": "Safety induction",
      "user_id": 412,
      "guest_email": null,
      "examinee_name": "Dana Kovacs",
      "attempt_number": 1,
      "status": "graded",
      "passed": true,
      "is_graded": true,
      "score": 18,
      "max_score": 20,
      "percent": 90,
      "scaled_score": null,
      "band": null,
      "submitted": "2026-12-07 10:14:51",
      "result_url": "https://www.example.com/exams/result/263"
    }
  }
}
```

n8n shows header names in lower case. The fields of every event are listed in [Payload data](../webhooks/payload.md).

### Use the data in the workflow

| To use | Expression |
|---|---|
| The event | `{{ $json.body.event }}` |
| The exam | `{{ $json.body.data.exam_title }}` |
| The learner's name | `{{ $json.body.data.examinee_name }}` |
| The score in percent | `{{ $json.body.data.percent }}` |
| Passed or not | `{{ $json.body.data.passed }}` |
| The learner's result page | `{{ $json.body.data.result_url }}` |

- Add a **Switch** node on `{{ $json.body.event }}` when one webhook sends several events.
- **Results come in two events.** An exam that grades itself (choice questions, short answers) sends only **Attempt submitted**, already with `status` `graded` and `is_graded` `true`. **Attempt graded** is sent when a person finishes grading an attempt that had answers to mark by hand, and again when an attempt is re-graded. So for every final result, tick both events and continue only when `is_graded` is `true` (an **IF** node).
- A registered learner's e-mail is not in an attempt event: `user_id` is their Joomla user id (`guest_email` is filled only for a guest who gave one). To get the e-mail, look the user up in your own records, or call Joomla's own users endpoint (`GET /api/index.php/v1/users/{id}`, with a Joomla API token and the **Web Services - Users** plugin on).
- **Send test** sends the event `ping`, with `data` holding only a message and the webhook id. Let the workflow accept it, or end it early on `ping`.
- The values are sent whatever the exam's result-release setting says. If the workflow tells the learner their score, follow your release policy in the workflow too.

### Get real data into n8n

`ping` has no exam data, so it does not help you map fields. To build the workflow on a real event:

1. In the Webhook node, click **Listen for test event**.
2. In Next Exams, edit the webhook and paste the **Test URL** as its **Address** for a moment.
3. On the **Deliveries** tab, find a delivered or failed delivery of the event you need and click **Send again**. It goes to the webhook's current address.
4. Put the **Production URL** back in the webhook when you are done.

## Check the signature

Anybody who learns the n8n address can post to it. The `x-nextexams-signature` header proves that a request came from your site. It is `sha256=` followed by the HMAC-SHA256 of the raw body, made with the webhook's signing secret.

The signature is made over the body exactly as it was sent. n8n turns the JSON into fields before the next node runs, and turning it back into text does not give the same bytes. So the workflow needs the raw body:

1. In the Webhook node, open **Options** and switch on **Raw Body**. (Option names can differ between n8n versions.)
2. Add a **Code** node after it, with this JavaScript:

```js
const crypto = require('crypto');
const secret = 'the signing secret of the webhook';

const raw = await this.helpers.getBinaryDataBuffer(0, 'data');
const expected = 'sha256=' + crypto.createHmac('sha256', secret).update(raw).digest('hex');
const given = String($input.first().json.headers['x-nextexams-signature'] || '');

if (given.length !== expected.length
    || !crypto.timingSafeEqual(Buffer.from(given), Buffer.from(expected))) {
  throw new Error('Not from Next Exams: the signature does not match');
}

return [{ json: JSON.parse(raw.toString('utf8')) }];
```

The node returns the parsed body, so the next nodes read `{{ $json.data.exam_title }}` (no `body.` in front).

On a self-hosted n8n, the Code node may use `crypto` only when the environment variable `NODE_FUNCTION_ALLOW_BUILTIN` allows it. Keep the secret in an n8n credential or variable rather than in the code where you can.

More about signatures, with examples in PHP, Node.js and Python: [Verifying signatures](../webhooks/signatures.md).

## Example workflows

### Graded attempts to a Google Sheet

1. **Webhook** node, events **Attempt submitted** and **Attempt graded**.
2. **Code** node that checks the signature (above).
3. **IF** node: `{{ $json.data.is_graded }}` is `true`.
4. **Google Sheets** node, operation **Append row**: columns for `exam_title`, `examinee_name`, `percent`, `passed`, `submitted`.

Use `attempt_id` as a key column if you want to avoid a double row when a delivery is retried.

### Tag learners who pass in your mailing list or CRM

1. **Webhook** node, events **Attempt submitted** and **Attempt graded**.
2. **IF** node: `{{ $json.data.is_graded }}` and `{{ $json.data.passed }}` are both `true`.
3. **HTTP Request** node to Joomla's users endpoint, `GET /api/index.php/v1/users/{{ $json.data.user_id }}`, for the learner's e-mail (see the note in [Use the data in the workflow](#use-the-data-in-the-workflow)).
4. A **Mailchimp**, **HubSpot** or other node that adds a tag such as `passed-safety-induction` to that e-mail.

### Tell the team about each new certificate

1. **Webhook** node, event **Certificate issued**.
2. A **Slack** or **Microsoft Teams** node, or an **HTTP Request** node to a chat's incoming webhook, with a text such as `Certificate {{ $json.data.number }} for {{ $json.data.recipient_name }} ({{ $json.data.exam_title }})`.

See [Slack](slack.md) and [Microsoft Teams](microsoft-teams.md).

### Follow access passes in your shop or CRM

1. **Webhook** node, events **Access pass granted or extended**, **Access pass revoked** and **Access pass expired**.
2. **Switch** node on `{{ $json.data.status }}`: `active`, `revoked` or `expired`.
3. Match the pass to your order with `source_ref`, and update the customer record.

[Access passes](../features/access-passes.md) explains plans and passes.

## Read more with the REST API

A webhook says that something happened. The [REST API](../rest-api/getting-started.md) reads the full record, or makes a change, from n8n:

1. In Next Exams, open **Configuration → REST API** and make a key with only the permissions the workflow needs, for example **See attempts and results** (`attempts:read`). It starts with `nxk_`.
2. In n8n, add an **HTTP Request** node.
3. **Authentication**: **Generic Credential Type**, then **Header Auth**. **Name**: `Authorization`. **Value**: `Bearer nxk_your_key`.
4. **URL**: `https://www.example.com/api/index.php/v1/nextexams/attempts/{{ $json.data.attempt_id }}`. The answer holds the attempt with every response.

Some hosts remove the `Authorization` header before it reaches Joomla. Then use the header name `X-NextExams-Token` with the key alone as its value.

The other way round works too: a shop order in n8n can give a learner a pass with `POST /api/index.php/v1/nextexams/passes/grants` and a body such as `{"email": "learner@example.com", "plan_id": 3, "source_ref": "order-1042"}`. Sending the same `source_ref` again returns the same pass instead of a second one. The key needs **Give, extend and revoke passes** (`passes:write`).

## n8n on your own server

Next Exams refuses to send webhooks to an address on its own server or on a private network (`localhost`, `127.0.0.1`, `192.168.x.x`, `10.x.x.x` and similar). This protects your network. A self-hosted n8n at such an address shows up on the **Deliveries** tab as failed, with an error saying the address is private or reserved.

To allow it, a Super User opens **Configuration → Webhooks → Settings** and switches on **Allow addresses on this server or the local network**. Anyone who may add a webhook can then make your site call services on your internal network, so give the webhooks permission only to people you trust. If your n8n has a public `https://` address, use that instead and leave the setting off.

## Troubleshooting

| Symptom | Cause and cure |
|---|---|
| **Send test** says the test was not received | n8n is not reachable from your web server, or the address is private (see above). The message gives the reason |
| HTTP 404 from n8n | The workflow is not active, or the address is the Test URL while n8n is not listening. Activate the workflow and use the Production URL |
| The delivery stays **Waiting** | The first try failed and the retry has not run yet. Check that the scheduled task **Next Exams: Flush webhooks** runs; the **Health** tab shows it |
| The delivery is **Failed** | It failed five times. Fix the cause, then click **Send again** on the **Deliveries** tab |
| Nothing arrives at all | The event is not ticked on the webhook, the webhook is switched off, or the **Webhooks** app is off in **App Manager** |
| A delivery arrives twice | The workflow answered after more than 8 seconds and Next Exams tried again. Answer immediately in the Webhook node, and skip a repeated `x-nextexams-delivery` id |
| The signature never matches | The Code node hashed parsed JSON instead of the raw body, or the secret is old. A **New signing secret** stops the old one at once |
| `passed` is `false` for a learner who passed | The event was **Attempt submitted** on an attempt that still waits for hand marking (`is_graded` is `false`). Wait for **Attempt graded** |
| No **Attempt graded** event for an auto-graded exam | That is how it works: an attempt that grades itself sends only **Attempt submitted**, with `is_graded` `true` |

## Related pages

- [Setting up webhooks](../webhooks/setup.md), [Payload data](../webhooks/payload.md) and [Verifying signatures](../webhooks/signatures.md)
- [Zapier](zapier.md) and [Make](make.md): the same with other automation tools
- [Slack](slack.md) and [Microsoft Teams](microsoft-teams.md): exam events in a chat channel
- [REST API](../rest-api/getting-started.md)
