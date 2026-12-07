# E-mail

Next Exams sends its own e-mails to learners and administrators: a confirmation when an attempt is handed in, the result when it is graded, a certificate when a learner passes, and notices for graders. It sends them through Joomla's mailer, so they work with whatever mail set-up your site already has.

> **What you need**
>
> - Joomla able to send mail: test it in **System → Global Configuration → Server**, with **Send Test Mail**.
> - The **Notifications & Email** app on in **App Manager**, and **Notifications enabled** in **Configuration → Settings → Notifications**.
> - The scheduled task that retries failed mail. See [Scheduled tasks](../configuration/scheduled-tasks.md).

The full guide, with every event, token and setting, is [Notifications](../configuration/notifications.md). This page is the short version, next to the other ways Next Exams talks to the outside world.

## Which e-mails Next Exams sends

| E-mail | Sent to |
|---|---|
| Attempt submitted | The learner, as a confirmation |
| Attempt closed automatically | The learner, when their attempt was closed without them handing it in |
| Attempt graded | The learner, once every answer is graded |
| Needs grading | The administrator address, when an attempt has answers to mark by hand |
| Attempt submitted (admin) | The administrator address, for every attempt (off by default) |
| Certificate issued | The certificate holder, once the exam's results are released |
| Certificate expiry reminder, Certificate expired | The certificate holder |
| Analytics report | The recipients of a scheduled report |
| Monitor invite | An invigilator without an account |

Access passes have e-mails of their own too, for example a reminder before a pass ends. See [Access passes](../features/access-passes.md).

## Change the wording

Every e-mail is a template you can edit: **Next Exams → Configuration → Email Templates**. A template has a subject and an HTML body with tokens such as `{exam_title}`, `{recipient_name}` and `{result_url}`. The result tokens (`{score}`, `{percent}`, `{passed}`) stay empty until the exam's results are released, so an e-mail never gives a result away early.

*The email template editor: pick the event, then change the subject and the body. The tokens you may use are listed beside it.*

## E-mail from an automation tool instead

Next Exams' own e-mails cover the learner and one administrator address. To send other e-mails, for example to a learner's manager or to a mailing list, send the event to [n8n](n8n.md), [Zapier](zapier.md) or [Make](make.md) with a [webhook](../webhooks/setup.md) and send the e-mail from there.

## When mail does not arrive

1. Send a test mail from Joomla (**System → Global Configuration → Server**). If that fails, nothing else matters.
2. Check that the **Notifications & Email** app and **Notifications enabled** are both on.
3. For administrator notices, check that **Administrator email** is set in **Configuration → Settings → Notifications**. It has no default.
4. Check that the scheduled task for notifications exists, so a failed send is tried again.

More checks: [When mail does not arrive](../configuration/notifications.md#when-mail-does-not-arrive).

## Related pages

- [Notifications](../configuration/notifications.md)
- [Scheduled tasks](../configuration/scheduled-tasks.md)
- [Certificates](../features/certificates.md)
