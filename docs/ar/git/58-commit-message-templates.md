# الدرس 58: Commit Message Templates

[English version](../../en/git/58-commit-message-templates.md)

## ما هو؟

قالب رسالة Commit (Commit Message Template) ملف نصي يحمّله Git في محرّرك كل مرة تشغّل فيها `git commit` دون `-m`. وبدل محرّر فارغ، تبدأ من هيكل فيه تنبيهات للموضوع (Subject) وسبب التغيير وأي شيء يريد فريقك تسجيله دائمًا.

الأسطر التي تبدأ بـ`#` تعليقات (Comments): يجرّدها Git من الرسالة النهائية، فيستطيع القالب شرح نفسه دون تلويث History.

```mermaid
flowchart LR
    A["git commit<br/>(دون -m)"] --> B["يُفتح المحرّر<br/>والقالب محمّل"]
    B --> C["تملأ الفراغات<br/>وتحذف ما لا تحتاجه"]
    C --> D["تُجرَّد أسطر التعليقات"]
    D --> E["يُنشأ Commit<br/>بالنص المتبقي"]
```

## لماذا تحتاجه؟

- **رسائل متسقة:** كل Commit يتبع الشكل نفسه (مثلًا Conventional Commits، الدرس 7) دون حفظ الصيغة.
- **شروح أفضل:** تنبيهات مثل «لماذا هذا التغيير لازم؟» تنتج رسائل يستطيع ذاتك المستقبلية استخدامها فعلًا.
- **كتابة أسرع:** ملء الفراغات يهزم التحديق في محرّر فارغ.

## مثال عملي خطوة خطوة (Practical Example)

1. أنشئ ملف القالب، مثلًا `~/.gitmessage`:

   ```text
   # type(scope): short summary, 50 characters or fewer

   # Why is this change needed?

   # What changed, and how was it tested?

   # Related issue: #
   ```

2. أخبر Git أن يستخدمه:

   ```bash
   git config --global commit.template ~/.gitmessage
   ```

3. اعمل Stage لتغيير وCommit **دون** `-m`:

   ```bash
   git add notes.txt
   git commit
   ```

   يُفتح المحرّر والقالب محمّل أصلًا، يليه ملخص الحالة (Status) المعتاد من Git في تعليقات. استبدل تنبيهات التعليقات بنص حقيقي، مثلًا:

   ```text
   docs: explain the setup steps

   New contributors kept asking how to run the project,
   so the README now lists the exact commands.

   Tested by following the steps in a clean folder.
   ```

4. احفظ وأغلق المحرّر. رسالة الـCommit تحتوي نصك فقط؛ وكل سطر `#` اختفى. تحقق بـ:

   ```bash
   git log -1
   ```

### مشاركة قالب مع مشروع

ملف القالب نفسه يمكن عمل Commit له في الـRepository (غالبًا باسم `.gitmessage`)، لكن Git لن يلتقطه تلقائيًا بعد Clone — الإعدادات لا يُعمل لها Clone أبدًا. كل مطوّر يختار الاشتراك مرة واحدة:

```bash
git config commit.template .gitmessage
```

التشغيل داخل الـRepository يخزّن الإعداد محليًا لذلك المشروع فقط. وثّق الأمر في دليل المساهمة (Contributing Guide) للمشروع.

## إعدادات ذات صلة (Related Settings)

| الإعداد | الأثر |
|---|---|
| `commit.template` | مسار ملف القالب المحمّل في المحرّر |
| `commit.cleanup=strip` | الافتراضي: إزالة أسطر التعليقات والمسافات الأخيرة |
| `commit.cleanup=scissors` | قصّ كل ما تحت سطر المقص (Scissors Line)؛ مفيد مع `git commit -v` |
| `commit.cleanup=verbatim` | إبقاء الرسالة كما كُتبت بالضبط، تعليقاتها ضمنًا |
| `commit.verbose=true` | عرض الـDiff دائمًا في المحرّر، مثل `git commit -v` |

لاحظ أن `git commit -m "..."` و`git commit -F file` يتجاوزان القالب تمامًا — ينطبق فقط عندما يُفتح المحرّر.

## أوامر جاهزة (Commands)

```bash
# Create and register a personal template
git config --global commit.template ~/.gitmessage

# Register a project template (inside the repository)
git config commit.template .gitmessage

# Check which template is configured
git config --get commit.template

# Remove the setting again
git config --global --unset commit.template

# Commit using the template (editor opens)
git commit

# See the resulting message
git log -1
```

## أخطاء شائعة (Common Mistakes)

- **ترك تعليقات التنبيه في مكانها وتوقّعها في الرسالة:** أسطر التعليقات تُجرَّد بالتصميم. اكتب نصك الحقيقي على أسطر غير تعليق.
- **ترك نص مؤقت (Placeholder) دون تعليق:** إذا احتوى القالب سطرًا حقيقيًا مثل `type(scope): summary` دون `#`، فسينتهي في Commits كلما نسي أحدهم تحريره. أبقِ التنبيهات تعليقات، أو اجعلها قابلة للتحرير بوضوح.
- **توقّع أن يستخدم `-m` القالب:** لا يفعل. القالب يظهر فقط عندما يُفتح المحرّر.
- **افتراض أن الفريق يشارك قالبك تلقائيًا:** عمل Commit لملف `.gitmessage` لا يكفي؛ كل مطوّر يجب أن يضبط `commit.template` مرة واحدة.
- **مسار خاطئ بعد نقل الملف:** عندها يفشل Git في تحميل القالب. تحقق بـ`git config --get commit.template` وتأكد أن الملف موجود.
- **ضبط `commit.cleanup=verbatim` وإبقاء التعليقات:** مع التنظيف الحرفي (Verbatim)، كل سطر تنبيه `#` يهبط في History. اترك التنظيف على افتراضيه ما لم يكن لديك سبب محدد.

## تمرين (Exercise)

1. أنشئ `~/.gitmessage` فيه تنبيه موضوع وتنبيه «لماذا» وتنبيه «كيف اختُبر»، كلها أسطر تعليقات.
2. سجّله بـ`git config --global commit.template ~/.gitmessage`.
3. في مشروع تجريبي، اعمل تغييرًا وCommit دون `-m`؛ املأ القالب وتأكد بـ`git log -1` أنه لم ينجُ أي سطر تعليق.
4. اعمل Commit مرة بـ`-m` ولاحظ أن القالب لا يظهر.
5. انقل القالب إلى الـRepository التجريبي باسم `.gitmessage`، واعمل له Commit، وسجّله محليًا بـ`git config commit.template .gitmessage`.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-commit](https://git-scm.com/docs/git-commit)
- [Git documentation: git-config (`commit.template`, `commit.cleanup`)](https://git-scm.com/docs/git-config)

---

[السابق: Git Hooks](57-git-hooks.md) · [فهرس مسار Git](README.md) · [التالي: Git Aliases](59-git-aliases.md)
