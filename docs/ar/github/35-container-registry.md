# الدرس 35: Container Registry

[English version](../../en/github/35-container-registry.md)

## ما هو؟

سجل الحاويات في GitHub (GitHub Container Registry — GHCR) يخزّن صور حاويات Docker/OCI على `ghcr.io`. تدفع الصور بأوامر Docker المعتادة وتسحبها في أي مكان، مع إدارة الظهور والصلاحيات مثل بقية GitHub Packages.

## لماذا تحتاجه؟

- تقع صورك بجانب الكود والـWorkflows التي تبنيها.
- الصور العامة يمكن سحبها دون مصادقة (Anonymous)؛ والخاصة تستخدم Tokens من GitHub.
- تستطيع Actions البناء والدفع بـ`GITHUB_TOKEN` — دون بيانات سجل منفصلة.

## مثال عملي خطوة خطوة (Practical Example)

### الخطوة 1: سجّل الدخول

صادِق Docker مع `ghcr.io` باستخدام Token له صلاحيات الحزم.

### الخطوة 2: وسّم وادفع

وسّم الصورة بصيغة `ghcr.io/OWNER/IMAGE:TAG` وادفعها.

### الخطوة 3: عيّن الظهور

افتح صفحة الحزمة واختر عامة أو خاصة؛ واربطها بالـRepository إن لزم.

## أوامر / خطوات الواجهة (Commands / UI Steps)

```bash
echo "$TOKEN" | docker login ghcr.io -u USERNAME --password-stdin
docker build -t ghcr.io/OWNER/IMAGE:v1.0.0 .
docker push ghcr.io/OWNER/IMAGE:v1.0.0
docker pull ghcr.io/OWNER/IMAGE:v1.0.0
```

في Actions، استخدم `docker/login-action` مع `registry: ghcr.io` واسم مستخدم `${{ github.actor }}` وكلمة مرور `${{ secrets.GITHUB_TOKEN }}`، إضافة إلى صلاحية `packages: write`. وإضافة الوسم `org.opencontainers.image.source` مشيرًا إلى الـRepository تربط الصورة به.

## جرّبه على GitHub (Try it on GitHub)

[حزم مالك الـRepository](https://github.com/mubarak-saeed?tab=packages)

## أخطاء شائعة (Common Mistakes)

- الدفع باسم مالك أو صورة فيه أحرف كبيرة — مسارات السجل يجب أن تكون بأحرف صغيرة (Lowercase).
- توقّع أن الصورة المدفوعة حديثًا عامة؛ الحزم الجديدة تبدأ خاصة حتى تغيّر الظهور.
- استخدام Token شخصي في CI بينما يكفي `GITHUB_TOKEN`.

## تمرين (Exercise)

1. ابنِ صورة صغيرة وادفعها إلى `ghcr.io` تحت حسابك.
2. اسحبها على جهاز آخر (أو بعد `docker rmi`) للتحقق من الوصول.

## المصادر الرسمية (Official References)

- [Working with the Container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)
- [Publishing Docker images (Actions)](https://docs.github.com/en/actions/publishing-packages/publishing-docker-images)

---

[⬅ السابق: GitHub Packages](34-github-packages.md) · [الفهرس](README.md) · [التالي: Deployments ➡](36-deployments.md)
