# Plugin events

Next Exams fires Joomla plugin events when an attempt is handed in or graded, when a certificate is issued, and when an access pass is granted, revoked or expires. A developer can listen to them in a small Joomla plugin to connect Next Exams to another extension or system on the same site, without changing Next Exams' files.

> **In short**
>
> - Seven events, all plain `Joomla\Event\Event` objects with named arguments.
> - Listen from a plugin in the `system` group.
> - The events report what happened. Next Exams reads nothing back from a listener.

For another system on another server, [webhooks](../webhooks/setup.md) are usually simpler: they send the same moments over HTTP, with no PHP to write.

## The events

| Event | When it fires |
|---|---|
| `onNextexamsAttemptSubmitted` | An attempt is handed in: by the learner, the timer, an invigilator or the auto-close sweep. Once per attempt. For an exam that grades itself, the attempt is already graded (`isGraded` 1) |
| `onNextexamsAttemptGraded` | A person finishes grading an attempt (or grades it again), and when **Recalculate** applies a changed score scale (with `rescaled` true) |
| `onNextexamsCertificateIssued` | A passing attempt earns its certificate |
| `onNextexamsPassGranted` | An access pass is granted, or extended (`extended` true) |
| `onNextexamsPassRevoked` | An access pass is revoked |
| `onNextexamsPassExpired` | The expiry sweep closes a pass whose end has passed |

An attempt that is closed as abandoned, without being handed in, fires nothing.

## Where to listen

Next Exams fires the events on the application's dispatcher and does not load a plugin group of its own. A plugin hears them when it is loaded already, so put it in the **`system`** group: Joomla loads system plugins on every request. Next Exams' own listeners (notifications, webhooks, certificates, LTI) are system plugins too.

## Arguments

Read each argument by name with `$event->getArgument('name')`. This works the same on Joomla 4.4, 5 and 6.

### onNextexamsAttemptSubmitted

| Argument | Content |
|---|---|
| `attemptId`, `examId` | The attempt and the exam |
| `userId` | The learner's Joomla user id, or `null` for a guest |
| `guestEmail` | A guest's e-mail, or empty |
| `status` | `graded` when everything was graded automatically, `submitted` while answers wait for hand marking |
| `passed`, `isGraded` | `1` or `0`. `passed` means nothing until `isGraded` is `1` |
| `autoClosed` | `true` when the auto-close sweep handed the attempt in |
| `closureReason` | Why it was closed automatically (the time limit, inactivity or the exam window), or empty |
| `notifyMode` | `normal` for a hand-in; for an automatic close, the exam's choice of which e-mail the learner gets |

### onNextexamsAttemptGraded

| Argument | Content |
|---|---|
| `attemptId`, `examId`, `userId`, `guestEmail`, `status`, `passed`, `isGraded` | As above, after grading |
| `wasGradedPass` | `1` when the attempt was already graded as a pass before this run, so a listener can tell a re-grade from a first pass |
| `rescaled` | `true` only when the event comes from **Recalculate** of a score scale |

### onNextexamsCertificateIssued

| Argument | Content |
|---|---|
| `certificateId` | The certificate |
| `attemptId`, `examId` | The attempt that earned it, and its exam |
| `userId`, `guestEmail` | The holder |
| `number` | The certificate number, such as `2026/0042` |

### onNextexamsPassGranted, onNextexamsPassRevoked, onNextexamsPassExpired

| Argument | Content |
|---|---|
| `grantId`, `planId`, `userId` | The pass, its plan and its holder |
| `source` | `manual`, `api`, or `ext:<element>` for a pass an extension granted |
| `sourceRef` | The reference it was granted with (an order line), or `null` |
| `startsAt`, `expiresAt` | UTC, `YYYY-MM-DD HH:MM:SS`. `expiresAt` is `null` for a pass that never ends |
| `status` | `active`, `revoked` or `expired`, after the change |
| `extended` | `true` when a `onNextexamsPassGranted` is an extension of an existing pass |

## Rules for a listener

- **The change is already saved** when an event fires. Read the database freely; use the ids to load more.
- **Nothing you set is read back.** You cannot change a score, stop a certificate or refuse a pass from a listener.
- **Catch your own errors.** The certificate and pass events are guarded, but an exception in an attempt listener can reach the learner's request after their attempt was saved. Wrap your work in `try`/`catch` and log the error.
- **Keep it fast.** The attempt events run while the learner waits for their result page. Do slow work later, for example from a scheduled task.
- **Write logs to your own category**, not `jerror`: Joomla shows `jerror` messages to the visitor.

## A complete example plugin

A system plugin that writes a line to a log file for each graded pass and each new certificate.

### The files

```
plg_system_examlog/
├── examlog.xml
├── services/
│   └── provider.php
└── src/
    └── Extension/
        └── ExamLog.php
```

Zip the folder and install it under **System → Install → Extensions**. Then switch it on under **System → Manage → Plugins**.

### examlog.xml

```xml
<?xml version="1.0" encoding="UTF-8"?>
<extension type="plugin" group="system" method="upgrade">
    <name>plg_system_examlog</name>
    <author>Your name</author>
    <creationDate>2026-12</creationDate>
    <version>1.0.0</version>
    <license>GNU General Public License version 2 or later</license>
    <description>Logs Next Exams passes and certificates</description>
    <namespace path="src">Acme\Plugin\System\ExamLog</namespace>
    <files>
        <folder plugin="examlog">services</folder>
        <folder>src</folder>
    </files>
</extension>
```

### services/provider.php

Joomla 6 builds a plugin from its configuration alone; Joomla 4 and 5 also take the dispatcher, first and by reference. So the dispatcher goes into a variable before it is passed.

```php
<?php

\defined('_JEXEC') or die;

use Acme\Plugin\System\ExamLog\Extension\ExamLog;
use Joomla\CMS\Extension\PluginInterface;
use Joomla\CMS\Factory;
use Joomla\CMS\Plugin\PluginHelper;
use Joomla\DI\Container;
use Joomla\DI\ServiceProviderInterface;
use Joomla\Event\DispatcherInterface;

return new class () implements ServiceProviderInterface {
    public function register(Container $container): void
    {
        $container->set(
            PluginInterface::class,
            function (Container $container) {
                $config = (array) PluginHelper::getPlugin('system', 'examlog');

                if (version_compare(JVERSION, '6.0', '>=')) {
                    $plugin = new ExamLog($config);
                } else {
                    $dispatcher = $container->get(DispatcherInterface::class);
                    $plugin     = new ExamLog($dispatcher, $config);
                }

                $plugin->setApplication(Factory::getApplication());

                return $plugin;
            }
        );
    }
};
```

### src/Extension/ExamLog.php

The methods take the base class `Joomla\Event\Event`, so the plugin works on Joomla 4.4, 5 and 6. Do not redeclare the plugin's constructor.

```php
<?php

namespace Acme\Plugin\System\ExamLog\Extension;

use Joomla\CMS\Log\Log;
use Joomla\CMS\Plugin\CMSPlugin;
use Joomla\Event\Event;
use Joomla\Event\SubscriberInterface;

\defined('_JEXEC') or die;

final class ExamLog extends CMSPlugin implements SubscriberInterface
{
    public static function getSubscribedEvents(): array
    {
        return [
            'onNextexamsAttemptSubmitted'  => 'onAttempt',
            'onNextexamsAttemptGraded'     => 'onAttempt',
            'onNextexamsCertificateIssued' => 'onCertificate',
        ];
    }

    /**
     * A final pass, whichever event brings it: an exam that grades itself
     * sends only onNextexamsAttemptSubmitted.
     */
    public function onAttempt(Event $event): void
    {
        try {
            if ((int) $event->getArgument('isGraded') !== 1 || (int) $event->getArgument('passed') !== 1) {
                return;
            }

            // Skip a re-grade of an attempt that had already passed.
            if ((int) $event->getArgument('wasGradedPass', 0) === 1) {
                return;
            }

            $this->log(sprintf(
                'Attempt %d of exam %d passed (user %d)',
                $event->getArgument('attemptId'),
                $event->getArgument('examId'),
                $event->getArgument('userId')
            ));
        } catch (\Throwable $e) {
            $this->log('Error: ' . $e->getMessage());
        }
    }

    public function onCertificate(Event $event): void
    {
        try {
            $this->log(sprintf(
                'Certificate %s issued for attempt %d',
                $event->getArgument('number'),
                $event->getArgument('attemptId')
            ));
        } catch (\Throwable $e) {
            $this->log('Error: ' . $e->getMessage());
        }
    }

    private function log(string $message): void
    {
        Log::addLogger(['text_file' => 'plg_system_examlog.php'], Log::INFO, ['plg_system_examlog']);
        Log::add($message, Log::INFO, 'plg_system_examlog');
    }
}
```

The log file is in Joomla's log folder (**System → Global Configuration → System → Path to Log Folder**).

## Next MCP

When the site also runs **Next MCP**, our central MCP server for Joomla, Next Exams answers its `onNextMcpCollectProviders` event to add its tools there. That event belongs to Next MCP; you do not need it to work with Next Exams. See [MCP Server](../configuration/mcp-server.md).

## Related pages

- [Setting up webhooks](../webhooks/setup.md): the same moments over HTTP
- [Access passes](../features/access-passes.md)
- [Certificates](../features/certificates.md)
- [REST API](../rest-api/getting-started.md)
