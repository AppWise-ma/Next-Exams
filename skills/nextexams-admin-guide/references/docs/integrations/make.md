# Make

Next Exams can start a scenario in Make (formerly Integromat) whenever an attempt is graded, a certificate is issued or an access pass changes. The scenario then sends the result on to other apps: Google Sheets, a CRM, a mailing list, a team chat.

> **What you need**
>
> - The **Webhooks** app switched on in **App Manager** (it is on by default).
> - A Next Exams role that may **manage** webhooks.
> - A Make account.

Next Exams sends each event as a signed JSON message (a webhook) to an address. Make receives it with its **Webhooks** app and the **Custom webhook** trigger. The general set-up is in [Setting up webhooks](../webhooks/setup.md).

## How it works

1. Something happens in Next Exams, for example an attempt is graded.
2. Next Exams sends the event to Make at once, as an HTTP `POST` with a JSON body.
3. Make accepts it and runs the scenario.

A delivery that is not answered with a 2xx within 8 seconds is tried again after 10, 20, 30 and 40 minutes, five tries in all.

## Step 1: the webhook in Make

1. In Make, create a scenario.
2. Add the **Webhooks** app with the trigger **Custom webhook**.
3. Click **Add** to make a new webhook, and give it a name such as `Next Exams`.
4. Copy the address Make shows. It looks like `https://hook.eu1.make.com/…`.
5. Leave the module open: Make waits for the first request to learn the data structure.

## Step 2: the webhook in Next Exams

1. Open **Next Exams → Configuration → Webhooks**.
2. On the **Webhooks** tab, click **New webhook**.
3. **Address**: paste the Make address.
4. **Name**: for example `Make: graded attempts`.
5. **Events to send**: tick what the scenario needs. **Attempt graded** is ticked for you. For every final result, tick **Attempt submitted** as well (see Step 4).
6. Click **Add webhook**.
7. Copy the **Signing secret** if you will check signatures, then click **I have copied it**.

## Step 3: teach Make the data structure

Make learns the fields from the first request. **Send test** in Next Exams sends a `ping` event with no exam data, so send a real event instead:

1. While Make waits (or after **Redetermine data structure**), open the **Deliveries** tab in Next Exams.
2. Find a delivered or failed delivery of the event the scenario uses and click **Send again**. If there is none yet, let a test learner finish an exam.
3. Make shows **Successfully determined**. The fields are now available as `event`, `timestamp`, `site` and `data` with `exam_title`, `examinee_name`, `percent`, `passed` and the others.

What each field means: [Payload data](../webhooks/payload.md).

## Step 4: the modules

Add the modules that do the work, then switch the scenario on. Some useful scenarios for exams:

| Scenario | Event in Next Exams | Modules in Make |
|---|---|---|
| Keep a results sheet | **Attempt submitted** and **Attempt graded** | A filter: `data.is_graded` equal to `true`, then **Google Sheets: Add a Row** with exam, learner, percent, passed and date |
| Tag learners who pass | **Attempt submitted** and **Attempt graded** | A filter on the link: `data.is_graded` and `data.passed` equal to `true`, then your CRM or mailing list module adds a tag |
| Announce new certificates | **Certificate issued** | **Slack** or **Microsoft Teams**: post the certificate number, the recipient and the exam |
| Follow access passes | **Access pass granted or extended**, **revoked**, **expired** | A **Router** on `data.status`, then update the customer in your CRM |

Things to know:

- **Results come in two events.** An exam that grades itself sends only **Attempt submitted**, already with `is_graded` true. **Attempt graded** is sent when a person finishes grading an attempt with hand-marked answers, and when an attempt is re-graded. Tick both, and continue only when `data.is_graded` is true. Before that, `passed` means nothing yet.
- A registered learner's e-mail is not in an attempt event: `data.user_id` is their Joomla user id. Look the e-mail up in your own app, or use a guest's `data.guest_email`.
- The values are sent whatever the exam's result-release setting says. If the scenario tells the learner their score, follow your release policy in the scenario too.
- When one webhook sends several events, put a filter or a **Router** on the `event` field.

## Check the signature

The Make address is not a secret. The `X-NextExams-Signature` header proves that a request came from your site. It is `sha256=` followed by the HMAC-SHA256 of the raw body, made with the webhook's signing secret.

To check it in Make, the scenario needs the request headers and the body as it arrived:

1. In the webhook's advanced settings, switch on the options that keep the **request headers** and pass the JSON through **unparsed** (JSON pass-through). Option names can differ between Make versions.
2. Add a filter after the trigger that compares the header `x-nextexams-signature` with `sha256=` followed by Make's `sha256` function over the raw body, with the signing secret as its key.
3. Parse the body with **JSON: Parse JSON** after the filter.

If your plan or version does not allow this, keep the Make address private and use the scenario only for things a forged request could not misuse, such as a results sheet. More about signatures: [Verifying signatures](../webhooks/signatures.md).

## Send data to Next Exams from Make

A scenario can also call the [REST API](../rest-api/getting-started.md), for example to give a buyer an [access pass](../features/access-passes.md) when your shop takes an order:

1. In Next Exams, open **Configuration → REST API** and make a key with only **Give, extend and revoke passes** (`passes:write`). It starts with `nxk_`.
2. In Make, add the **HTTP** app with **Make a request**.
3. **URL**: `https://www.example.com/api/index.php/v1/nextexams/passes/grants`. **Method**: `POST`.
4. **Headers**: `Authorization` = `Bearer nxk_your_key`. If your host removes that header, use `X-NextExams-Token` = `nxk_your_key`.
5. **Body type**: `Raw`, **Content type**: `JSON (application/json)`, **Request content**: `{"email": "…", "plan_id": 3, "source_ref": "order-1042"}`.

The learner must already have a Joomla account with that e-mail. Sending the same `source_ref` again returns the same pass, so a scenario that runs twice does not give two passes.

## Troubleshooting

| Symptom | Cause and cure |
|---|---|
| Make receives nothing | The event is not ticked on the webhook, the webhook is switched off, or the **Webhooks** app is off. Check the **Deliveries** tab |
| The delivery stays **Waiting** or ends **Failed** | Make did not answer with a 2xx, for example because the scenario is off and its queue is full. Open the delivery to read the answer, fix it, then click **Send again** |
| Make knows only `message` and `webhook_id` | It learned the structure from the `ping` of **Send test**. Click **Redetermine data structure** and send a real delivery again |
| The scenario runs twice for one attempt | A delivery was retried, or the attempt was graded again. Skip a repeated `X-NextExams-Delivery` header or `data.attempt_id` |
| The HTTP module answers 401 `MISSING_TOKEN` | The host removed the `Authorization` header. Use `X-NextExams-Token` |

## Related pages

- [n8n](n8n.md) and [Zapier](zapier.md): the same with other automation tools
- [Setting up webhooks](../webhooks/setup.md), [Payload data](../webhooks/payload.md) and [Verifying signatures](../webhooks/signatures.md)
- [REST API](../rest-api/getting-started.md)
