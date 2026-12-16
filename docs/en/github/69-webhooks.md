# Lesson 69: Webhooks

[النسخة العربية](../../ar/github/69-webhooks.md)

## What it is

A webhook is an HTTP callback: when an event happens on GitHub — a push, a pull request, an issue comment — GitHub sends a `POST` request with a JSON payload to a URL you control. Your server verifies the signature, then reacts: notify a chat, start a deployment, or sync another system.

## Why you need it

- React to GitHub events in near real time instead of polling the API.
- Connect GitHub to systems GitHub does not know about.
- Trigger external CI, chat notifications, or ticket sync.

## Practical Example

1. Create a small HTTPS endpoint that reads the request body and returns `200` quickly.
2. In the repository, go to **Settings → Webhooks → Add webhook**.
3. Enter the payload URL, choose `application/json`, and set a long random **secret**.
4. Select only the events you need, for example **Pull requests** and **Issues**.
5. Save, then open **Recent Deliveries** to inspect the `ping` and later payloads; use **Redeliver** while testing.
6. On your server, verify the `X-Hub-Signature-256` HMAC with your secret before trusting the payload, and do slow work asynchronously.

## Commands and UI Steps

UI steps: `Repository → Settings → Webhooks → Add webhook → Payload URL + Content type + Secret + Events`. Verify signatures with the secret; a minimal check in Python:

```python
import hashlib, hmac
def valid(secret: bytes, body: bytes, header: str) -> bool:
    digest = hmac.new(secret, body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(f"sha256={digest}", header)
```

## Try it on GitHub

Open [this repository's webhook settings](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/hooks) (repository admin access required). If you do not have access, use a test repository you own: `https://github.com/OWNER/REPO/settings/hooks`.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Skipping signature verification | Anyone can POST to your URL. Without the HMAC check, forged events can trigger real actions. |
| Doing slow work before responding | GitHub expects a fast response. Acknowledge first, then process in a queue. |
| Assuming each delivery arrives once | Retries and redeliveries happen. Make handling idempotent, keyed by the delivery ID. |

## Exercise

In a test repository, add a webhook for issue events pointing at a request-inspection service you control. Open an issue, then find the delivery and identify the `action`, `issue.number`, and `repository.full_name` fields.

## Official References

- [GitHub Docs: About webhooks](https://docs.github.com/en/webhooks/about-webhooks)
- [GitHub Docs: Creating webhooks](https://docs.github.com/en/webhooks/using-webhooks/creating-webhooks)
- [GitHub Docs: Validating webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)

---

[⬅ Previous: REST API & GraphQL API](68-rest-api-and-graphql-api.md) · [Index](README.md) · [Next: GitHub Apps ➡](70-github-apps.md)
