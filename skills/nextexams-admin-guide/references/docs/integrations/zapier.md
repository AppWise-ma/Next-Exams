# Zapier

Next Exams can start a Zap in Zapier whenever an attempt is graded, a certificate is issued or an access pass changes. Zapier then passes the result on to thousands of apps: Google Sheets, a CRM, a mailing list, a team chat.

> **What you need**
>
> - The **Webhooks** app switched on in **App Manager** (it is on by default).
> - A Next Exams role that may **manage** webhooks.
> - A Zapier plan that includes **Webhooks by Zapier**.

Next Exams sends each event as a signed JSON message (a webhook) to an address. Zapier receives it with the **Webhooks by Zapier** trigger. The general set-up is in [Setting up webhooks](../webhooks/setup.md).

## How it works

1. Something happens in Next Exams, for example an attempt is graded.
2. Next Exams sends the event to Zapier at once, as an HTTP `POST` with a JSON body.
3. Zapier answers straight away and runs the Zap's actions.

A delivery that is not answered with a 2xx within 8 seconds is tried again after 10, 20, 30 and 40 minutes, five tries in all.

## Step 1: the trigger in Zapier

1. In Zapier, create a Zap.
2. For the trigger, choose **Webhooks by Zapier**.
3. As the trigger event, choose **Catch Hook**. Choose **Catch Raw Hook** instead if a later step must check the signature (see [Check the signature](#check-the-signature)).
4. Continue until Zapier shows the webhook URL. It starts with `https://hooks.zapier.com/hooks/catch/`.
5. Copy that URL.

## Step 2: the webhook in Next Exams

1. Open **Next Exams → Configuration → Webhooks**.
2. On the **Webhooks** tab, click **New webhook**.
3. **Address**: paste the Zapier URL.
4. **Name**: for example `Zapier: graded attempts`.
5. **Events to send**: tick what the Zap needs. **Attempt graded** is ticked for you. For every final result, tick **Attempt submitted** as well (see Step 4).
6. Click **Add webhook**.
7. Copy the **Signing secret** if you will check signatures, then click **I have copied it**.

## Step 3: test the trigger with real data

Zapier learns the fields from the first request it catches. The button **Send test** in Next Exams sends a `ping` event, which has no exam data. A real event is better:

1. In Zapier, click **Test trigger** so it waits for a request.
2. In Next Exams, open the **Deliveries** tab, find a delivered or failed delivery of the event the Zap uses, and click **Send again**. If there is none yet, let a test learner finish an exam.
3. In Zapier, pick the request it caught. You now see fields such as `data__exam_title`, `data__examinee_name`, `data__percent` and `data__passed`.

What each field means: [Payload data](../webhooks/payload.md).

## Step 4: the actions

Add the steps that do the work, then publish the Zap. Some useful Zaps for exams:

| Zap | Trigger event in Next Exams | Actions in Zapier |
|---|---|---|
| Keep a results sheet | **Attempt submitted** and **Attempt graded** | **Filter by Zapier**: `data__is_graded` is true, then **Google Sheets: Create Spreadsheet Row** with exam, learner, percent, passed and date |
| Tag learners who pass | **Attempt submitted** and **Attempt graded** | **Filter by Zapier**: `data__is_graded` and `data__passed` are true, then your CRM or mailing list adds a tag |
| Announce new certificates | **Certificate issued** | **Slack** or **Microsoft Teams**: post `Certificate {number} for {recipient_name}` |
| Follow access passes | **Access pass granted or extended**, **revoked**, **expired** | **Paths by Zapier** on `data__status`, then update the customer in your CRM |

Things to know:

- **Results come in two events.** An exam that grades itself sends only **Attempt submitted**, already with `is_graded` true. **Attempt graded** is sent when a person finishes grading an attempt with hand-marked answers, and when an attempt is re-graded. Tick both, and continue only when `data__is_graded` is true. Before that, `passed` means nothing yet.
- A registered learner's e-mail is not in an attempt event: `data__user_id` is their Joomla user id. Look the e-mail up in your own app, or keep a guest's `data__guest_email`.
- The values are sent whatever the exam's result-release setting says. If the Zap tells the learner their score, follow your release policy in the Zap too.
- When one webhook sends several events, put a **Filter** or **Paths** step on the `event` field.

## Check the signature

The Zapier URL is not a secret: it can leak from a log or a shared screen. The `X-NextExams-Signature` header proves that a request came from your site. It is `sha256=` followed by the HMAC-SHA256 of the raw body, made with the webhook's signing secret.

Zapier's **Catch Hook** turns the body into fields and the original text is lost, so it cannot check the signature. For a Zap that changes something important (gives access, updates a record), use **Catch Raw Hook**, which keeps the raw body and the headers. Then add a **Code by Zapier** step (**Run JavaScript**):

1. **Input Data**: `body` = the raw body, `signature` = the `X-NextExams-Signature` header (Zapier names the fields of a raw hook itself, for example `raw_body` and `headers__http_x_nextexams_signature`).
2. Code:

```js
const crypto = require('crypto');
const secret = 'the signing secret of the webhook';

const expected = 'sha256=' + crypto.createHmac('sha256', secret).update(inputData.body).digest('hex');
if (expected !== inputData.signature) {
  throw new Error('Not from Next Exams: the signature does not match');
}
return JSON.parse(inputData.body);
```

The step returns the parsed event, so later steps can use its fields. More examples: [Verifying signatures](../webhooks/signatures.md).

A Zap that only copies results into a sheet can skip the check, as the webhook screen says. Keep the Zapier URL private either way.

## Send data to Next Exams from Zapier

A Zap can also call the [REST API](../rest-api/getting-started.md). The common case is a shop: a new order gives the buyer an [access pass](../features/access-passes.md).

1. In Next Exams, open **Configuration → REST API** and make a key with only **Give, extend and revoke passes** (`passes:write`). It starts with `nxk_`.
2. In Zapier, after the shop trigger, add **Webhooks by Zapier** with the action event **POST**.
3. **URL**: `https://www.example.com/api/index.php/v1/nextexams/passes/grants`
4. **Payload Type**: `json`. **Data**: `email` = the buyer's e-mail, `plan_id` = the plan's id, `source_ref` = the order number.
5. **Headers**: `Authorization` = `Bearer nxk_your_key`. If your host removes that header, use `X-NextExams-Token` = `nxk_your_key` instead.

The learner must already have a Joomla account with that e-mail. Sending the same `source_ref` again returns the same pass, so a Zap that runs twice does not give two passes.

## Troubleshooting

| Symptom | Cause and cure |
|---|---|
| Zapier catches nothing | The event is not ticked on the webhook, the webhook is switched off, or the **Webhooks** app is off. Check the **Deliveries** tab |
| The delivery stays **Waiting** or ends **Failed** | Zapier did not answer with a 2xx. Open the delivery on the **Deliveries** tab to read the answer, fix it, then click **Send again** |
| Zapier shows only `message` and `webhook_id` | That is the `ping` from **Send test**. Send a real delivery again, as in Step 3 |
| The Zap runs twice for one attempt | A delivery was retried, or the learner's attempt was graded again. Use the **X-NextExams-Delivery** header or `data__attempt_id` to skip a repeat |
| The REST step answers 401 `MISSING_TOKEN` | The host removed the `Authorization` header. Use `X-NextExams-Token` |
| The REST step answers 404 `USER_NOT_FOUND` | No Joomla account has that e-mail. Create the account first |

## Related pages

- [n8n](n8n.md) and [Make](make.md): the same with other automation tools
- [Setting up webhooks](../webhooks/setup.md), [Payload data](../webhooks/payload.md) and [Verifying signatures](../webhooks/signatures.md)
- [REST API](../rest-api/getting-started.md)
