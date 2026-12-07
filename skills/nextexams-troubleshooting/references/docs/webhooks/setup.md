# Setting up webhooks

Webhooks push exam events out to other systems as they happen: an automation platform, a CRM, a gradebook, your own service. Next Exams sends an HTTP `POST` to each endpoint you configure, signed so the receiver can prove it came from your site.

---

## The Webhooks page

Everything about webhooks is on one page: **Next Exams → Configuration → Webhooks**. It has five tabs; **Settings** is shown to Super Users only:

| Tab | What it is for |
|---|---|
| **Webhooks** | Add, edit, test, switch on or off and delete webhooks |
| **Deliveries** | Every request sent, with what the receiver answered. Resend one, or clear the log |
| **Settings** | How long the delivery log is kept, and whether local addresses are allowed (Super Users only) |
| **Health** | Checks that events are sent and retried |
| **Usage** | What a request looks like, and how to check its signature |

---

## Setting up

1. On the **Webhooks** tab, choose **New webhook**.
2. Enter the **address** your receiver listens on, for example a Zapier "Catch Hook" address. Use HTTPS.
3. Give it a **name**, or leave it empty to use the address's host name.
4. Tick the **events** it should receive. Each group has a box that ticks the whole group.
5. Save. The **signing secret** is shown: copy it into your receiver. See [Verifying signatures](https://www.nextsoftware.dev/documentation/next-exams/webhooks/signatures).
6. Press **Send test** to check the receiver answers and your signature check works.

Webhooks need the Webhooks app to be on in the App Manager. With it off, nothing is sent.

A webhook receives the chosen events of **every exam on the site**, with the examinee's name and email. Send them only to a service you trust.

### My webhooks and everyone's

The list shows **your** webhooks. A Super User can switch to **Everyone's** to see every webhook on the site with its owner, test it, switch it off or delete it.

### The signing secret

Only the webhook's **owner** can see its secret again (**Show signing secret** in the webhook's menu) or make a new one (**New signing secret**). A Super User who is not the owner cannot read it.

A new secret signs the very next request. The old one stops at once, so give the new secret to the receiver straight away, or it will refuse the requests.

---

## Choosing events

| Event | Sent when |
|---|---|
| `attempt.submitted` | An attempt is handed in: by the examinee, by the timer, by an invigilator, or by the auto-close sweep |
| `attempt.graded` | A person finishes grading an attempt that had answers to mark by hand, or an attempt is graded again (a re-grade, or **Recalculate** of a score scale). An attempt that grades itself completely does not send it: its `attempt.submitted` already carries the final result |
| `certificate.issued` | A passing attempt earns its certificate |
| `pass.granted` | An [access pass](../features/access-passes.md) is granted — by hand, from a CSV import, through the REST API or by an extension — or extended. Not sent again for a retried grant with the same reference |
| `pass.revoked` | An access pass is revoked |
| `pass.expired` | The expiry sweep closes an access pass whose end has passed, whether or not the Access Passes app is on |
| `ping` | You press **Send test**. Never sent by a real event |

An endpoint receives only the events it subscribes to. **An endpoint with no events ticked receives nothing**, which is worth checking first when a new endpoint seems dead.

A gradebook wants the final result. Subscribe to both `attempt.submitted` and `attempt.graded`, and keep the result when `is_graded` is `true`: for an exam that grades itself that is the `attempt.submitted`, for an exam with essays the `attempt.graded`. An attempt abandoned without being handed in sends nothing.

The event pages in the **API Reference** list each event's fields with an example.

---

## Delivery and retries

1. When an event happens, a delivery is queued for every endpoint subscribed to it.
2. Next Exams sends it straight away, with an 8-second timeout.
3. **Any 2xx answer** is a success. Anything else, a timeout, or a redirect is a failure.
4. A failed delivery is retried later, waiting 10, 20, 30 and then 40 minutes between attempts.
5. After **five** attempts in all, it is marked failed and not tried again. You can still resend it by hand.

**A slow or dead endpoint never breaks grading.** Delivery runs beside the result, not inside it. Failures are written to the `com_nextexams` log category.

> **Warning:** retries are sent by the **Webhooks** scheduled task. Without it, a delivery that fails its first attempt stays pending. See [Scheduled tasks](../configuration/scheduled-tasks.md).

**Redirects are not followed.** An endpoint that answers 3xx never succeeds, because a redirect would let a permitted address bounce the request to a forbidden one. Point the webhook at the final URL.

### The Deliveries tab

The **Deliveries** tab lists every request sent, newest first: the event, the webhook, the status, the receiver's HTTP answer and any error. Open one to see the exact body that was sent.

| Status | Meaning |
|---|---|
| **Waiting** | Waiting for its first try or for a retry |
| **Delivered** | The receiver answered 2xx |
| **Failed** | Failed five times. It is not tried again |

- **Filter** by status or by webhook. **Failed** is the place to start when a receiver "didn't get" something.
- **Send again** sends a delivery again now, with the same body and the current secret. The same delivery goes again, with the same `X-NextExams-Delivery` id, so a receiver that dedupes on it treats a resend as a repeat.
- **Clear log** removes the delivered and failed rows. Waiting rows stay, as they are still to be sent.

The log keeps finished deliveries for **30 days** by default. A Super User can change it to 1 to 365 days on the **Settings** tab.

### The Health tab

**Health** checks, in order: the Webhooks app is on, the "Task - Next Exams Webhooks" plugin is enabled, the scheduled task **Next Exams: Flush webhooks** exists and runs, and the queue is moving. When deliveries wait longer than they should, it says so and links to the failed ones.

---

## Choosing endpoints

Next Exams refuses to send to a private or internal address. This is a security control, not a fault, and it is why a receiver on your own machine or local network appears not to work.

Refused destinations:

- anything that is not HTTP or HTTPS
- loopback addresses
- private ranges
- reserved and link-local ranges, which include cloud metadata endpoints

The check runs **when the delivery is sent** as well as when you save the endpoint. Checking only on save would be defeated by a host name that resolves to a public address when saved and an internal one later.

For a genuine on-premises receiver, a Super User can switch on **Allow addresses on this server or the local network** on the **Settings** tab. It is off by default. Turning it on means anyone who can add a webhook can make your server send requests into your internal network, so keep the webhooks permission tightly held.

---

## Webhooks versus the API

Use both:

- **A webhook says something happened**, at the moment it happens.
- **The [REST API](../rest-api/getting-started.md) reads the full record** when you need it.

A gradebook integration typically listens for `attempt.submitted` and `attempt.graded`, keeps those with `is_graded` true, then fetches that attempt with `GET /attempts/{id}` if it needs every response. Polling the API for new results instead works, but it is slower and costs more requests.

---

## Who can manage webhooks

| Action | Required permission |
|---|---|
| See your webhooks and their deliveries | `webhooks`: **view** |
| Add, edit, test, switch off or delete your webhooks; resend; clear your log | `webhooks`: **manage** |
| See a webhook's signing secret, or make a new one | The webhook's owner |
| See and manage everyone's webhooks | Super User |
| Change the settings | Super User |

---

## See also

- [Payload data](https://www.nextsoftware.dev/documentation/next-exams/webhooks/payload)
- [Verifying signatures](https://www.nextsoftware.dev/documentation/next-exams/webhooks/signatures)
- [Scheduled tasks](../configuration/scheduled-tasks.md)
- [Security and privacy](../configuration/security-and-privacy.md)
