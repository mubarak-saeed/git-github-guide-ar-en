# الدرس 59: Two-factor Authentication

[English version](../../en/github/59-two-factor-authentication.md)

## ما هو؟

المصادقة الثنائية (Two-factor authentication — 2FA) تضيف إثبات هوية ثانيًا عند تسجيل الدخول — رمز تطبيق مصادقة (Authenticator app)، أو مفتاح مرور (Passkey)، أو مفتاح أمان (Security key)، أو (حيث يتوفر) رمز SMS — فوق كلمة المرور.

## لماذا تحتاجه؟

- كلمة المرور المسروقة أو المعاد استخدامها وحدها لم تعد تفتح حسابك.
- تحمي كل ما يصل إليه حسابك: الكود والرموز والمنظمات.
- يشترط GitHub المصادقة الثنائية على مساهمين كثيرين، فتفعيلها مبكرًا يتجنب المفاجآت.

## مثال عملي خطوة خطوة (Practical Example)

1. اذهب إلى **Settings → Password and authentication → Two-factor authentication → Enable**.
2. اختر تطبيق مصادقة (موصى به) وامسح رمز QR؛ وأكّد بالرمز المكوّن من 6 أرقام.
3. احفظ **رموز الاسترداد** (Recovery codes) في مدير كلمات مرور أو نسخة مطبوعة — هي طريق عودتك إن فقدت الجهاز.
4. أضف اختياريًا مفتاح مرور أو مفتاح أمان كطريقة إضافية، ثم سجّل الخروج والدخول للاختبار.

## أوامر / خطوات الواجهة (Commands / UI Steps)

1. **Settings → Password and authentication** ← فعّل **Two-factor authentication**.
2. أعدّ تطبيق مصادقة وأكّد الرمز.
3. نزّل رموز الاسترداد وخزّنها بأمان.
4. أضف طريقة ثانية (مفتاح مرور أو مفتاح أمان) إن توفرت.

## جرّبه على GitHub (Try it on GitHub)

➡ [افتح إعدادات أمان حسابك](https://github.com/settings/security)

## أخطاء شائعة (Common Mistakes)

| الخطأ | السبب والحل |
|---|---|
| عدم حفظ رموز الاسترداد | فقدان هاتفك دونها قد يقفل حسابك عليك. |
| تخزين رموز الاسترداد في مكان كلمة المرور نفسه فقط | احتفظ بنسخة دون اتصال أو مؤمّنة منفصلًا. |
| الاعتماد على SMS عندما يتوفر تطبيق أو مفتاح مرور | تطبيقات المصادقة ومفاتيح المرور أقوى وتعمل دون إشارة جوال. |

## تمرين (Exercise)

1. فعّل المصادقة الثنائية بتطبيق مصادقة.
2. خزّن رموز الاسترداد في مكانين آمنين.
3. سجّل الخروج والدخول مجددًا باستخدام العامل الثاني.

## المصادر الرسمية (Official References)

- [About two-factor authentication](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/about-two-factor-authentication)
- [Configuring two-factor authentication](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication)
- [Accessing GitHub using two-factor authentication](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/accessing-github-using-two-factor-authentication)

---

[⬅ السابق: Commit Signing](58-commit-signing.md) · [الفهرس](README.md) · [التالي: Codespaces ➡](60-codespaces.md)
