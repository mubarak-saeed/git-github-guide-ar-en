# الدرس 69: Webhooks

[English version](../../en/github/69-webhooks.md)

## ما هو؟

Webhook هو رد نداء HTTP (HTTP Callback): عندما يحدث حدث (Event) على GitHub — Push أو Pull Request أو تعليق على Issue — يرسل GitHub طلب `POST` بحمولة JSON (Payload) إلى رابط تتحكم فيه. خادمك (Server) يتحقق من التوقيع (Signature)، ثم يتفاعل: إشعار محادثة، أو بدء نشر (Deployment)، أو مزامنة نظام آخر.

## لماذا تحتاجه؟

- التفاعل مع أحداث GitHub في وقت شبه فوري بدل استطلاع API دوريًا (Polling).
- ربط GitHub بأنظمة لا يعرفها GitHub.
- تشغيل CI خارجي أو إشعارات محادثة أو مزامنة تذاكر (Tickets).

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ نقطة نهاية HTTPS صغيرة تقرأ جسم الطلب وتعيد `200` بسرعة.
2. في Repository اذهب إلى **Settings → Webhooks → Add webhook**.
3. أدخل Payload URL، واختر `application/json`، وعيّن **Secret** عشوائيًا طويلًا.
4. اختر الأحداث التي تحتاجها فقط، مثل **Pull requests** و**Issues**.
5. احفظ، ثم افتح **Recent Deliveries** لفحص `ping` والحمولات اللاحقة؛ واستخدم **Redeliver** أثناء الاختبار.
6. على خادمك، تحقق من HMAC في `X-Hub-Signature-256` باستخدام Secret قبل الوثوق بالحمولة، ونفّذ العمل البطيء بشكل غير متزامن (Asynchronously).

## أوامر / خطوات الواجهة (Commands / UI Steps)

خطوات الواجهة: `Repository → Settings → Webhooks → Add webhook → Payload URL + Content type + Secret + Events`. تحقق من التوقيعات باستخدام Secret؛ فحص بسيط في Python:

```python
import hashlib, hmac
def valid(secret: bytes, body: bytes, header: str) -> bool:
    digest = hmac.new(secret, body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(f"sha256={digest}", header)
```

## جرّبه على GitHub (Try it on GitHub)

افتح [إعدادات Webhooks لهذا Repository](https://github.com/mubarak-saeed/git-github-guide-ar-en/settings/hooks) (يتطلب صلاحية Admin على Repository). إذا لم تكن لديك الصلاحية، استخدم Repository اختباريًا تملكه: `https://github.com/OWNER/REPO/settings/hooks`.

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| تخطّي التحقق من التوقيع (Signature) | أي شخص يستطيع إرسال POST إلى رابطك. بدون فحص HMAC، قد تشغّل أحداث مزوّرة إجراءات حقيقية. |
| تنفيذ عمل بطيء قبل الرد | GitHub يتوقع ردًا سريعًا. أكّد الاستلام أولًا، ثم عالج في قائمة انتظار (Queue). |
| افتراض وصول كل تسليم مرة واحدة | إعادة المحاولة (Retries) وإعادة التسليم تحدثان. اجعل المعالجة غير متأثرة بالتكرار (Idempotent)، بمفتاح هو معرّف التسليم (Delivery ID). |

## تمرين (Exercise)

في Repository اختباري، أضف Webhook لأحداث Issues يشير إلى خدمة فحص طلبات تتحكم فيها. افتح Issue، ثم اعثر على التسليم وحدّد حقول `action` و`issue.number` و`repository.full_name`.

## المصادر الرسمية (Official References)

- [GitHub Docs: About webhooks](https://docs.github.com/en/webhooks/about-webhooks)
- [GitHub Docs: Creating webhooks](https://docs.github.com/en/webhooks/using-webhooks/creating-webhooks)
- [GitHub Docs: Validating webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)

---

[⬅ السابق: REST API & GraphQL API](68-rest-api-and-graphql-api.md) · [الفهرس](README.md) · [التالي: GitHub Apps ➡](70-github-apps.md)
