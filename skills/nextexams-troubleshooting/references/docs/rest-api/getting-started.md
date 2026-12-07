# Getting started with the REST API

The Next Exams REST API lets another program work with your exams without a browser: keep the question bank in step with another system, pull attempts and results into a gradebook or a data warehouse, publish exams on a schedule.

It is served by Joomla's own Web Services application, so every address has the same shape:

```text
https://your-site.example/api/index.php/v1/nextexams/…
```

If Joomla is installed in a subfolder, the subfolder comes before `/api` — for example `https://example.com/exams/api/index.php/v1/nextexams/exams`.

Every endpoint is described field by field in the **API Reference** section of this documentation, generated from the same OpenAPI document your site serves at `/media/com_nextexams/openapi.yaml`.

---

## What you can do with it

| Resource | Read | Write |
|---|---|---|
| Subjects | List, get | Create, update, publish, delete |
| Tags | List, get | Create, update, publish, delete |
| Questions | List, get, version history, question types | Create, replace, publish, delete |
| Exams | List, get (settings and structure) | Publish, delete |
| Attempts | List, get (with every response) | — |
| Reports | Overview, item analysis, per student | — |
| Access passes | Plans, passes | Grant, extend, revoke |

Attempts and reports are **read-only by design**. An attempt is a record of what a person did, so no API scope lets a program create or alter one.

An exam's structure (its sections, questions and random-draw rules) is read here and built in the Exam Studio.

---

## The REST API page

Everything about the API is on one page: **Next Exams → Configuration → REST API**. It has four tabs; **Settings** and **Health** are shown to Super Users only:

| Tab | What it is for |
|---|---|
| **Keys** | Make, edit and revoke API keys |
| **Settings** | Rate limits, the wrong-key lockout, allowed addresses and browser origins (Super Users only) |
| **Health** | Checks that the API can be reached, step by step |
| **Usage** | Copy-ready examples of the common calls |

A Super User should open **Health** first on a new site. It checks each thing the API needs and says how to fix the one that fails:

1. **The REST API app is on** (*Next Exams → App Manager*, listed as API Tokens). It is on by default. Switching it off refuses every request at once: it is the emergency stop if you think a key has leaked and cannot tell which one.
2. **The "Web Services - Next Exams" plugin is on.** Installing Next Exams enables it. If it is off, every address above answers 404.
3. **The web server passes the `Authorization` header to PHP.** Press **Check now**: it sends one test request.
4. **The site is served over HTTPS.**
5. **You have a key**, and **an integration has made its first call**.

Joomla's own API switch (*Global Configuration → Server*) is not involved. Next Exams checks its own keys.

---

## Making a key

1. On the **Keys** tab, choose **New key**.
2. Give it a **name** that says what it is for, such as "Moodle gradebook sync".
3. Tick what the key may do. The quick choices **Read only**, **Build exams** and **Everything I may** fill the list for you. You can only give a key a permission your own role has.
4. Choose how long it lives: **30**, **90** or **365 days**, or **never expires**.
5. Save, and **copy the key now**.

**The key is shown once.** Only a hash is stored, so nobody can show it to you again. If you lose it, revoke it and make another.

REST keys start with `nxk_`. The list shows a masked prefix, so you can tell keys apart without exposing them. One person can have up to 25 live keys of each kind.

### My keys and everyone's

The list shows **your** keys. A Super User can switch to **Show everyone's** to see every REST key on the site, with its owner, and revoke one that should not be there.

A key works only on the REST API. Keys for AI assistants are made on the **MCP Server** page and are refused here, and a REST key is refused on the MCP server.

### Revoking a key

**Revoke** stops a key for good, at once. The key stays in the list, marked revoked, so you can still see who had it and when it was last used. A revoked key cannot be switched back on: make a new one.

To stop a key for a while instead, edit it and switch it off.

---

## Scopes

| Scope | Grants |
|---|---|
| `subjects:read` | List and read subjects |
| `subjects:write` | Create, update, publish and unpublish subjects |
| `subjects:delete` | Delete subjects |
| `questions:read` | List and read questions, their versions, and tags |
| `questions:write` | Create, replace, publish and unpublish questions; create and edit tags |
| `questions:delete` | Delete questions and tags |
| `exams:read` | List and read exams |
| `exams:write` | Change exams. Also needed, on top of `questions:write`, for any question write that puts a question into an exam |
| `exams:delete` | Delete exams |
| `exams:publish` | Publish and unpublish exams |
| `lookups:read` | The list of question types |
| `attempts:read` | List and read attempts |
| `reports:read` | Per-exam reports |
| `passes:read` | List and read pass plans and passes |
| `passes:write` | Grant, extend and revoke passes |

**Scoping is default-deny.** Every endpoint is mapped to the scope it needs, and anything not mapped is refused. A new endpoint in a later release is not quietly reachable by your existing tokens.

---

## Authentication

Send the token as a bearer credential:

```bash
curl https://your-site.example/api/index.php/v1/nextexams/exams \
  -H "Authorization: Bearer nxk_your_token"
```

### The three gates

Every request passes three independent checks, and any one can refuse it:

1. **The token's scope** for this endpoint. Refused with `403 MISSING_SCOPE`.
2. **The Next Exams role** of the user who created the token. Refused with `403 FORBIDDEN`.
3. **Joomla's `core.manage`** permission on Next Exams for that user. Refused with `403 ACCESS_DENIED`.

**A token can never do more than its creator can.** A write scope on a token whose creator has a read-only role gives that token nothing, because the role check still refuses.

### Binding and lifetime

| Property | Behaviour |
|---|---|
| Owner | The user who made it. It cannot be changed afterwards |
| Secret | Fixed. Editing a key never changes its secret |
| Lifetime | 30, 90 or 365 days, or never. An expired key answers `401 INVALID_TOKEN` |
| Switched off | Refused with `401 INVALID_TOKEN` until switched on again |
| Revoked | Refused with `401 INVALID_TOKEN` for good. The row stays in the list |
| Owner blocked | Refused with `403 ACCOUNT_UNUSABLE`, as is an owner who must reset their password |
| Last used | Recorded, so you can find keys nobody uses any more |

### When the web server drops the Authorization header

Some Apache and PHP setups strip the `Authorization` header before PHP sees it. Your token is then never received, and every request answers `401 MISSING_TOKEN` even though you sent one.

Send the token in a custom header instead. Custom `X-` headers always reach PHP:

```bash
curl https://your-site.example/api/index.php/v1/nextexams/exams \
  -H "X-NextExams-Token: nxk_your_token"
```

If you control the server, Joomla's shipped `htaccess.txt` contains the rewrite rule that passes `Authorization` through.

---

## Checking the API is reachable

```bash
curl -i https://your-site.example/api/index.php/v1/nextexams/question-types \
  -H "Authorization: Bearer nxk_your_token"
```

| Answer | Meaning |
|---|---|
| `200` with a list of types | Everything works (the token needs `lookups:read`) |
| `401 MISSING_TOKEN` | No token arrived. Try the `X-NextExams-Token` header |
| `401 INVALID_TOKEN` | Wrong, expired, switched-off or revoked key |
| `403 API_DISABLED` | The REST API app (API Tokens) is off |
| `403 IP_NOT_ALLOWED` | Your address is not on the allowed list (Settings tab) |
| `429 RATE_LIMITED` | Too many requests, or too many wrong keys from your address. Wait for `Retry-After` seconds |
| `404` with a numeric `code` | The Web Services - Next Exams plugin is disabled, or the address is wrong |

---

## Settings

The **Settings** tab is shown to Super Users only.

| Setting | Default | What it does |
|---|---|---|
| Reads per minute | 600 | Read requests one key may make in a minute. 0 = no limit |
| Changes per minute | 120 | Write requests one key may make in a minute. 0 = no limit |
| Wrong keys allowed from one address | 30 | After this many wrong keys, the address is refused |
| Within (minutes) | 10 | How long the wrong-key count and the lockout last |
| Allowed addresses | empty | One IP address or CIDR range per line. Empty = every address may call |
| Browser origins (CORS) | empty | Web pages on these origins may call the API from a browser. Empty = none |

A request over a limit answers `429 RATE_LIMITED` with a `Retry-After` header. Each key has its own budget, so one busy integration does not slow the others.

**The lockout counts only wrong keys.** A request with a good key never adds to it. While an address is locked out, even a good key is refused from it, so a script that guesses keys cannot test one that works.

An address not on the allowed list answers `403 IP_NOT_ALLOWED`, whatever the key.

---

## Who can manage keys

| Action | Required permission |
|---|---|
| See your keys | `api_tokens`: **view** |
| Make, edit, switch off or revoke your keys | `api_tokens`: **manage** |
| See and revoke everyone's keys | Super User |
| Change the settings | Super User |

---

## See also

- [Conventions and errors](https://www.nextsoftware.dev/documentation/next-exams/rest-api/conventions)
- [Endpoint details](https://www.nextsoftware.dev/documentation/next-exams/rest-api/endpoint-details)
- [Worked example and advice](https://www.nextsoftware.dev/documentation/next-exams/rest-api/best-practices)
- [Roles and permissions](../configuration/roles-and-permissions.md)
- [Setting up webhooks](../webhooks/setup.md)
- [MCP server](../configuration/mcp-server.md)
