# Microsoft Teams

Next Exams can bring exam events into a Microsoft Teams channel, such as "Dana passed the Safety induction (90%)" or "Certificate 2026/0042 issued", through Power Automate or a relay such as n8n, Zapier or Make.

> **In short**
>
> - Next Exams has no Teams app of its own. Its webhooks send events in their own JSON format, not as Teams messages.
> - Something between the two turns the event into a message: a Power Automate flow, or a relay.

| Way | What stands between | Good for |
|---|---|---|
| Power Automate | A flow with an HTTP trigger. Its address goes straight into Next Exams | Sites that use Microsoft 365 and do not want to run another tool |
| A relay | [n8n](n8n.md), [Zapier](zapier.md), [Make](make.md) or a small script, posting to Teams | Sites that already use one of these |

## Why a Teams webhook address alone does not work

A Teams channel webhook expects a message in Teams' own format. A Next Exams webhook sends an event: `event`, `timestamp`, `site` and `data`. Teams refuses it, and the delivery ends **Failed** after five tries. So the Teams address goes into the flow or the relay, not into Next Exams.

## Way 1: Power Automate

### Step 1: the flow

1. In Power Automate, create an **Automated cloud flow** and skip the first choice of a trigger.
2. Add the trigger **When a HTTP request is received**, method **POST**.
3. Paste this schema as the **Request Body JSON Schema**, so the flow can read the fields of an attempt event:

```json
{
  "type": "object",
  "properties": {
    "event": { "type": "string" },
    "timestamp": { "type": "string" },
    "data": {
      "type": "object",
      "properties": {
        "exam_title": { "type": "string" },
        "examinee_name": { "type": "string" },
        "percent": { "type": ["number", "null"] },
        "passed": { "type": "boolean" },
        "is_graded": { "type": "boolean" },
        "result_url": { "type": "string" }
      }
    }
  }
}
```

4. Add a **Condition**: `is_graded` is equal to `true`. This keeps out attempts that still wait for hand marking, and lets the `ping` of **Send test** end the flow quietly.
5. Under **If yes**, add **Post message in a chat or channel** (Microsoft Teams), choose the team and the channel, and write the message with the fields, for example `examinee_name` finished `exam_title` with `percent`%.
6. Save the flow. Copy the **HTTP URL** of the trigger. It is shown after the first save.

Who may call the URL depends on the trigger's settings in your Power Automate. The address carries its own key; keep it private.

### Step 2: the webhook in Next Exams

1. Open **Next Exams → Configuration → Webhooks** and click **New webhook**.
2. **Address**: the HTTP URL of the flow.
3. **Name**: for example `Teams: results`.
4. **Events to send**: **Attempt submitted** and **Attempt graded**. An exam that grades itself sends only **Attempt submitted**, already graded; **Attempt graded** comes when a person finishes marking.
5. Click **Add webhook**, then **I have copied it**.
6. Click **Send test**. The flow should answer 2xx.

Power Automate cannot easily check the `X-NextExams-Signature` header. The flow's address is its protection: do not share it.

## Way 2: a relay

1. In Teams, make a webhook for the channel. Microsoft is moving channels from the **Incoming Webhook** connector to webhooks made with the **Workflows** app; a Workflows webhook expects an Adaptive Card. Use what your Teams offers.
2. Receive the event in [n8n](n8n.md), [Zapier](zapier.md) or [Make](make.md), check the signature, and post to Teams with the service's Teams module, or with an HTTP request to the Teams address in the format it expects.
3. In Next Exams, add a webhook with the relay's address, as in [Step 2](#step-2-the-webhook-in-next-exams).

The PHP script on the [Slack](slack.md#with-a-small-php-script) page works for Teams too: only the body it posts changes.

## Think about who reads the channel

An attempt event holds the learner's name, the exam and the score. Post results only in a channel whose members may see them. Next Exams sends the values whatever the exam's result-release setting says, so a channel can learn a score before the learner does.

## Troubleshooting

| Symptom | Cause and cure |
|---|---|
| The delivery fails with HTTP 400 | A Teams webhook address was put into Next Exams. Put the flow's or the relay's address there instead |
| The flow fails on **Send test** | The flow reads `data.exam_title`, which a `ping` does not have. Add the condition on `is_graded` |
| Nothing reaches the flow | Check the **Deliveries** tab in Next Exams and the flow's run history in Power Automate |
| A message repeats | Next Exams retried a delivery answered too slowly. The flow must answer within 8 seconds |

## Related pages

- [Slack](slack.md): the same for Slack, with a relay script
- [n8n](n8n.md), [Zapier](zapier.md) and [Make](make.md): relays
- [Payload data](../webhooks/payload.md) and [Verifying signatures](../webhooks/signatures.md)
