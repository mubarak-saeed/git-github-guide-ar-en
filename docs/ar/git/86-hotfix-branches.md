# الدرس 86: Hotfix branches

[English version](../../en/git/86-hotfix-branches.md)

## ما هو؟

**Hotfix Branch** هو Branch قصير العمر لإصلاح خطأ خطير في الإصدار الموجود أصلًا في الإنتاج (Production). يتفرع من `main` — الكود المُطلق — لا من `develop`، لأن `develop` قد يحتوي ميزات غير منتهية يجب ألا تُطلق في إصلاح طارئ.

يندمج الإصلاح Merge في `main`، ويُوسم إصدار Patch جديدًا (مثلًا `v1.1.1`)، ويندمج عودةً إلى `develop` فلا يعود الخطأ، ويُحذف الـBranch. إن كان Release Branch مفتوحًا حاليًا، يندمج Hotfix هناك بدل `develop`، ويصل إلى `develop` حين ينتهي ذلك الإصدار.

```mermaid
flowchart LR
    M["main (v1.1.0 in production)"] --> H["hotfix/1.1.1"]
    H --> FIX[Fix + test]
    FIX -->|merge + tag v1.1.1| M2[main]
    FIX -->|merge back| D[develop]
    M2 --> DEP[Deploy immediately]
```

## لماذا تحتاجه؟

- الإنتاج لا يستطيع انتظار الإصدار المجدول التالي حين يصطدم المستخدمون بانهيار أو ثغرة أمنية.
- التفريع من `main` يضمن أن الإصلاح يحتوي **فقط** الإصلاح — لا ميزات نصف منتهية تركب معه.
- الـMerge عودةً إلى `develop` يبقي الإصلاح في كل إصدار مستقبلي.

## مثال عملي خطوة خطوة (Practical Example)

افترض أن `v1.1.0` حيّ وأن تسجيل الدخول ينهار عند كلمة مرور فارغة.

### الخطوة 1: التفريع من `main`

```bash
git switch main
git pull
git switch -c hotfix/1.1.1 main
```

### الخطوة 2: عمل أصغر إصلاح يحل المشكلة

```bash
printf 'critical fix\n' >> login.txt
git commit -am "fix: prevent login crash on empty password"
```

أضف أو حدّث اختبارًا للخطأ حين يكون لمشروعك اختبارات، وقاوم التنظيفات غير المرتبطة — كل تغيير إضافي مخاطرة إضافية في إصدار طارئ.

### الخطوة 3: Merge في `main` ووسم إصدار Patch

```bash
git switch main
git merge --no-ff hotfix/1.1.1
git tag -a v1.1.1 -m "Release 1.1.1"
```

انشر هذا الـTag Deploy إلى الإنتاج.

### الخطوة 4: Merge عودةً إلى `develop` وحذف الـBranch

```bash
git switch develop
git merge --no-ff hotfix/1.1.1
git branch -d hotfix/1.1.1
git tag -l
git log --oneline --decorate -4
```

تحتوي قائمة Tags الآن `v1.1.1`، و`develop` يحتوي الإصلاح، فلن يعيد الإصدار العادي التالي إدخال الانهيار.

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git switch -c hotfix/1.1.1 main` | بدء الإصلاح الطارئ من كود الإنتاج |
| `git commit -am "fix: ..."` | عمل Commit للإصلاح الأدنى |
| `git switch main && git merge --no-ff hotfix/1.1.1` | إيصال الإصلاح إلى `main` |
| `git tag -a v1.1.1 -m "Release 1.1.1"` | وسم إصدار Patch |
| `git switch develop && git merge --no-ff hotfix/1.1.1` | إبقاء الإصلاح في إصدارات مستقبلية |
| `git branch -d hotfix/1.1.1` | حذف Hotfix Branch المنتهي |
| `git push origin main develop v1.1.1` | نشر الـMerges وTag |

## أخطاء شائعة (Common Mistakes)

- **تفريع Hotfix من `develop`:** ستُطلق ميزات غير منتهية مع الإصلاح الطارئ. تفرّع دائمًا من `main` (أو من Release Tag).
- **تهريب تغييرات إضافية:** Refactors وإصلاحات «بينما أنا هنا» تزيد مخاطرة كسر الإنتاج أكثر. أبقِ Hotfix أدنى حد.
- **نسيان الـMerge عودةً إلى `develop`:** عندها يعيد الإصدار التالي إدخال الخطأ نفسه الذي أسرعت لإصلاحه.
- **نسيان Patch Tag:** بلا `v1.1.1`، لا أحد يستطيع معرفة بالضبط أي Commit يعمل في الإنتاج.
- **الإصلاح مباشرةً على `main` بلا Branch:** حتى في طارئ، الـBranch يعطيك مراجعة وفحوصات CI وسجلًا نظيفًا للإصلاح.
- **تخطي اختبار الانحدار (Regression Test):** Hotfix بلا اختبار يدعو الخطأ نفسه للعودة. أضف الاختبار مع الإصلاح متى أمكن.

## تمرين (Exercise)

1. في Repository تجريبي، اوسم `main` الحالي `v1.0.0` وأنشئ `develop` بـCommit إضافي واحد، محاكيًا عملًا غير منتهٍ.
2. أنشئ `hotfix/1.0.1` من `main`، واعمل Commit لإصلاح صغير، وأكّد أن Commit `develop` **ليس** على Branchك بـ`git log --oneline -3`.
3. ادمج Hotfix Merge في `main`، ووسمه `v1.0.1`، وادمجه عودةً إلى `develop`، واحذف الـBranch.
4. تحقق بـ`git tag -l` و`git log --oneline --graph --decorate --all`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس المصادر الرسمية التالية:

- [A successful Git branching model: Hotfix branches (nvie.com)](https://nvie.com/posts/a-successful-git-branching-model/)
- [Pro Git: Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
- [Git documentation: git-switch](https://git-scm.com/docs/git-switch)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)

---

[السابق: Release branches](85-release-branches.md) · [فهرس مسار Git](README.md) · [التالي: Atomic commits](87-atomic-commits.md)
