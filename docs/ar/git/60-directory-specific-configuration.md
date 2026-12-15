# الدرس 60: Directory-Specific Configuration — Conditional Includes

[English version](../../en/git/60-directory-specific-configuration.md)

## ما هو؟

ملف `~/.gitconfig` العام ينطبق على كل Repository. التضمينات الشرطية (Conditional Includes) تتيح لـGit تحميل ملف إعدادات إضافي فقط عندما يطابق شرط — الأكثر شيوعًا عندما يعيش الـRepository تحت مجلد معين. الاستخدام الكلاسيكي هوية لمشاريع العمل وأخرى للمشاريع الشخصية، تُختار تلقائيًا بالمجلد.

```mermaid
flowchart TD
    A["يقرأ Git ملف ~/.gitconfig"] --> B{"الـRepository تحت ~/work/؟"}
    B -->|"نعم"| C["تحميل ~/.gitconfig-work أيضًا<br/>(اسم العمل، البريد، مفتاح التوقيع)"]
    B -->|"لا"| D{"على Branch من نوع release/**؟"}
    D -->|"نعم"| E["تحميل ~/.gitconfig-release أيضًا"]
    D -->|"لا"| F["استخدام الإعدادات العامة كما هي"]
```

للآلية جزآن: `include.path` يحمّل ملفًا دون شرط، و`includeIf.<condition>.path` يحمّله فقط عندما يكون الشرط صحيحًا. القيم المضمّنة تُقرأ عند نقطة التضمين، فالإعدادات اللاحقة تتجاوز الأسبق.

## لماذا تحتاجه؟

- **هويات منفصلة:** Commits في `~/work/` تستخدم بريد عملك؛ وCommits في `~/personal/` تستخدم بريدك الشخصي — بلا تبديل يدوي، وبلا Commits بمؤلف خاطئ.
- **توقيع وSSH لكل سياق:** مفتاح توقيع (Signing Key، الدرس 61) أو مفتاح SSH (الدرس 62) مختلف لكل مجلد.
- **افتراضيات أكثر أمانًا في العمل:** مثلًا `core.hooksPath` أو قالب أشد فقط داخل مشاريع الشركة.

## مثال عملي خطوة خطوة (Practical Example)

1. أبقِ هويتك الشخصية في `~/.gitconfig` كالمعتاد، وأنشئ `~/.gitconfig-work` بهوية العمل:

   ```ini
   [user]
       name = Your Name
       email = you@company.example
   ```

2. أضف التضمين الشرطي في **نهاية** `~/.gitconfig`، لتفوز قيمه:

   ```ini
   [includeIf "gitdir:~/work/"]
       path = ~/.gitconfig-work
   ```

   الشرطة المائلة الأخيرة مهمة: نمط `gitdir` المنتهي بـ`/` يطابق كل ما تحت ذلك المجلد.

3. تحقق من داخل Repository عمل وآخر شخصي:

   ```bash
   cd ~/work/some-project
   git config user.email
   # you@company.example

   cd ~/personal/some-project
   git config user.email
   # your personal email
   ```

4. عندما لا تكون متأكدًا من أي ملف جاءت قيمة، اسأل Git:

   ```bash
   git config --show-origin --get user.email
   ```

   ```text
   file:/home/you/.gitconfig-work	you@company.example
   ```

### شروط أخرى (Other Conditions)

```ini
# Case-insensitive directory match (useful on Windows/macOS)
[includeIf "gitdir/i:~/Work/"]
    path = ~/.gitconfig-work

# Only on release branches
[includeIf "onbranch:release/**"]
    path = ~/.gitconfig-release

# Only when the repository has a remote matching this URL pattern
[includeIf "hasconfig:remote.*.url:https://github.com/company/**"]
    path = ~/.gitconfig-company
```

## الشروط في لمحة (Conditions at a Glance)

| الشرط | يطابق عندما |
|---|---|
| `gitdir:<pattern>` | مجلد `.git` للـRepository تحت النمط |
| `gitdir/i:<pattern>` | نفسه، دون حساسية لحالة الأحرف |
| `onbranch:<pattern>` | اسم الـBranch الحالي يطابق النمط |
| `hasconfig:remote.*.url:<pattern>` | رابط Remote يطابق النمط |

تفاصيل أنماط تستحق المعرفة:

- `~/` يتوسع إلى مجلدك الرئيسي (Home Directory).
- النمط المنتهي بـ`/` يُلحق به `**` تلقائيًا، فـ`gitdir:~/work/` يغطي كل الـRepositories تحت `~/work/`.
- النمط الذي لا يبدأ بـ`~/` أو `./` أو `/` يُعامل كـ`**/<pattern>`، مطابقًا في أي عمق.
- `path` الملف المضمّن قد يبدأ بـ`~/`، أو يكون نسبيًا إلى الملف الذي يحتوي التضمين.

## أوامر جاهزة (Commands)

```bash
# Which identity applies here?
git config user.name
git config user.email

# Where did that value come from?
git config --show-origin --get user.email

# Show every value and its origin
git config --list --show-origin

# Add an unconditional include (always loaded)
git config --global include.path ~/.gitconfig-aliases
```

## أخطاء شائعة (Common Mistakes)

- **شرطة مائلة أخيرة مفقودة:** `gitdir:~/work` دون الشرطة لا يعني «كل ما تحت work» كما يتوقع معظم الناس. أنهِ أنماط المجلدات بـ`/`.
- **وضع التضمين قبل القيم التي يجب أن يتجاوزها:** التضمينات تتوسع حيث تظهر. ضع التضمينات الشرطية في نهاية `~/.gitconfig` ليفوز الملف الشرطي.
- **الاختبار خارج Repository:** شرطا `gitdir` و`onbranch` يحتاجان سياق Repository. شغّل فحوصك داخل مجلد مشروع فعلي.
- **توقّع عمل `onbranch` قبل أول Commit أو على HEAD منفصل (Detached HEAD):** لا اسم Branch للمطابقة بعد، فالتضمين ببساطة لا ينطبق.
- **عمل Commit لملفات الهوية في مشروع:** `~/.gitconfig-work` إعدادات جهاز شخصية. مكانها مجلدك الرئيسي، أبدًا في Repository.
- **نسيان أن الإعدادات المحلية ما زالت تفوز:** `user.email` مضبوط بـ`git config` العادي داخل Repository واحد يتجاوز كل تضمين. تحقق بـ`--show-origin` عندما تفاجئك قيمة.

## تمرين (Exercise)

1. أنشئ `~/work/demo` و`~/personal/demo`، وهيّئ Repository في كل منهما، واضبط هويتك الشخصية عالميًا.
2. أنشئ `~/.gitconfig-work` ببريد مختلف وأضف كتلة `includeIf "gitdir:~/work/"` إلى `~/.gitconfig`.
3. في الـRepositoryين، شغّل `git config user.email` و`git config --show-origin --get user.email`؛ وتأكد أن كل مجلد يحلّ إلى الهوية والملف الصحيحين.
4. أضف تضمين `onbranch:release/**` يغيّر `user.name`، وأنشئ Branch باسم `release/1.0` في أحد الـRepositoryين، وشاهد الاسم يتغير عندما تبدّل Branches.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-config (conditional includes)](https://git-scm.com/docs/git-config)

---

[السابق: Git Aliases](59-git-aliases.md) · [فهرس مسار Git](README.md) · [التالي: Signing Commits and Tags](61-signing-commits-and-tags.md)
