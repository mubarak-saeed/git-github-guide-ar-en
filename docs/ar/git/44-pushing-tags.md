# الدرس 44: Pushing Tags

[English version](../../en/git/44-pushing-tags.md)

## ما هو؟

إنشاء Tag ينشئه على جهازك فقط. و`git push` العادي **لا** يرسل Tags إلى Remote — يجب أن تدفعها صراحة:

```bash
git push origin v1.0.0
```

بمجرد أن يكون Tag على Remote (مثلًا GitHub)، يستلمه كل من يعمل Clone أو Fetch لـRepository، ويظهر كنقطة Release يستطيعون عمل Checkout لها.

```mermaid
flowchart LR
    A["git tag -a v1.0.0<br/>(محلي فقط)"] --> B["git push origin v1.0.0"]
    B --> C["Tag على Remote<br/>مرئي للجميع"]
    D["git push origin main"] -.->|"لا يرسل Tags"| C
```

## لماذا تحتاجه؟

- Release لا يوجد لفريقك ومستخدميك إلا بمجرد أن يكون Tag الخاص به على Remote.
- على GitHub، Tags المدفوعة تظهر تحت Tags/Releases الخاصة بـRepository، ويمكن تحويلها إلى GitHub Release مع ملاحظات وملفات قابلة للتنزيل.
- CI/CD Pipelines تبدأ عادة Deployment عندما يُدفع Version Tag.

## مثال عملي خطوة خطوة (Practical Example)

### دفع Tag واحد

```bash
git push origin v1.0.0
```

```text
To https://github.com/you/project.git
 * [new tag]         v1.0.0 -> v1.0.0
```

### دفع كل Tags دفعة واحدة

```bash
git push origin --tags
```

هذا يرسل كل Local Tag ليس عند Remote بعد. استخدمه بحذر: يدفع أيضًا Tags خاصة أو تجريبية قد لا تريد نشرها.

### دفع Branch مع Annotated Tags الخاصة به

```bash
git push --follow-tags origin main
```

‏`--follow-tags` يدفع Branch إضافة إلى أي **Annotated** Tags تشير إلى Commits تُدفع. Lightweight Tags غير مشمولة. هذا خيار يومي آمن عندما تصدر من `main`.

### التحقق مما عند Remote

```bash
git ls-remote --tags origin
```

```text
1f96101d2ed5e777afc1e5222207eeb1c547599d	refs/tags/v1.0.0
15575e4e51bb9f7355b2c1ff204d19e02e775f0b	refs/tags/v1.0.0^{}
```

سطر `^{}` هو Commit الذي يشير إليه Annotated Tag. أما Lightweight Tag فعنده سطر واحد فقط، يشير مباشرة إلى Commit.

### استلام Tags من Remote

Tags التي تشير إلى داخل History الذي تجلبه تصل تلقائيًا مع `git fetch` و`git pull`. ولجلب كل Tags صراحة:

```bash
git fetch origin --tags
```

## أوامر جاهزة (Commands)

| الأمر (Command) | ماذا يفعل؟ |
|---|---|
| `git push origin v1.0.0` | دفع Tag واحد |
| `git push origin --tags` | دفع كل Local Tags |
| `git push --follow-tags origin main` | دفع Branch مع Annotated Tags الخاصة به |
| `git ls-remote --tags origin` | عرض Tags على Remote |
| `git fetch origin --tags` | جلب كل Tags من Remote |

## أخطاء شائعة (Common Mistakes)

- **افتراض أن `git push` أرسل Tag:** لا يفعل. إذا كان Tag مفقودًا على GitHub، فهذا هو السبب دائمًا تقريبًا. ادفعه صراحة.
- **دفع كل Tags دون تحقق:** ‏`--tags` ينشر كل Local Tag، بما في ذلك Test Tags مثل `test1` أو `backup`. شغّل `git tag` أولًا ونظّف، أو ادفع Tags واحدًا واحدًا.
- **توقّع أن يرسل `--follow-tags` ‏Lightweight Tags:** يتابع Annotated Tags فقط. هذا سبب إضافي لتعليم Releases بـAnnotated Tags.
- **تحريك Tag بعد دفعه:** إذا علّمت Commit مختلفًا بنفس الاسم وعملت Force Push، فكل من جلب Tag القديم أصلًا عنده الآن نسخة متعارضة. عامل Tags المنشورة كدائمة؛ أصدر رقم نسخة جديدًا بدلًا من ذلك.
- **تعليم Commit لم يُدفع بعد بـTag:** دفع Tag يدفع أيضًا Commit الذي يشير إليه، ما قد ينشر عملًا لم تكن جاهزًا لمشاركته. تحقق مما يشير إليه Tag بـ`git show v1.0.0` أولًا.

## تمرين (Exercise)

1. في مشروع تجريبي مع Remote، أنشئ Annotated Tag باسم `v1.0.0` وLightweight Tag باسم `draft`.
2. شغّل `git push origin main` عاديًا، ثم `git ls-remote --tags origin` وتأكد أن أيًا من Tagين لم يصل.
3. ادفع Release فقط: `git push origin v1.0.0`، وتحقق بـ`git ls-remote --tags origin`.
4. قرر إن كان يجب نشر `draft` أبدًا؛ ولاحظ كيف كان `--tags` سيرسله أيضًا.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-push](https://git-scm.com/docs/git-push)
- [Git documentation: git-tag](https://git-scm.com/docs/git-tag)
- [Git documentation: Tagging basics (Pro Git)](https://git-scm.com/book/en/v2/Git-Basics-Tagging)

---

[السابق: Annotated Tags](43-annotated-tags.md) · [فهرس مسار Git](README.md) · [التالي: حذف Tags محليًا وعن بُعد](45-deleting-tags-locally-and-remotely.md)
