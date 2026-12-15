# الدرس 59: Git Aliases

[English version](../../en/git/59-git-aliases.md)

## ما هو؟

الـAlias اختصار تعرّفه في إعدادات Git: اسم قصير يتوسع إلى أمر Git أطول. بعد تعريف `st` بوصفه `status -sb`، كتابة `git st` تشغّل `git status -sb`.

تعيش الـAliases في إعداداتك تحت قسم `alias`. وهي شخصية: لا يُعمل لها Commit ولا Clone ولا تُشارك مع الزملاء ما لم تخبرهم.

```mermaid
flowchart LR
    A["git lg -5"] --> B{"هل lg أمر Git<br/>مدمج؟"}
    B -->|"نعم"| C["تشغيل المدمج"]
    B -->|"لا"| D{"هل lg معرّف<br/>كـAlias؟"}
    D -->|"نعم"| E["التوسع إلى قيمة الـAlias<br/>وإلحاق الوسائط الإضافية"]
    D -->|"لا"| F["خطأ: ليس أمر git"]
```

## لماذا تحتاجه؟

- **السرعة:** الأوامر التي تشغّلها عشرات المرات يوميًا تصبح حرفين أو ثلاثة.
- **افتراضياتك المفضلة:** تضمين الـFlags التي تريدها دائمًا، مثل عرض Graph لـ`git log`.
- **عادات مقروءة:** Alias مسمّى مثل `git unstage` أسهل تذكّرًا من الـFlags الدقيقة.

## مثال عملي خطوة خطوة (Practical Example)

1. عرّف بضعة Aliases يومية:

   ```bash
   git config --global alias.st "status -sb"
   git config --global alias.co "switch"
   git config --global alias.br "branch"
   git config --global alias.lg "log --oneline --graph --decorate"
   git config --global alias.last "log -1 --stat"
   git config --global alias.unstage "restore --staged"
   ```

2. استخدمها تمامًا كالأوامر المدمجة. الوسائط الإضافية تُلْحق بالتوسع:

   ```bash
   git st
   git lg -5
   git unstage notes.txt
   ```

   `git lg -5` يشغّل `git log --oneline --graph --decorate -5`، عارضًا آخر خمسة Commits كـGraph.

3. اعرض ما عرّفته:

   ```bash
   git config --global --get-regexp '^alias\.'
   ```

   ```text
   alias.st status -sb
   alias.co switch
   alias.br branch
   alias.lg log --oneline --graph --decorate
   alias.last log -1 --stat
   alias.unstage restore --staged
   ```

4. أزل واحدًا لم تعد تريده:

   ```bash
   git config --global --unset alias.co
   ```

### Shell Aliases

إذا بدأت القيمة بـ`!`، يشغّلها Git كأمر Shell بدل أمر Git، من المجلد الأعلى للـRepository:

```bash
git config --global alias.hello '!echo hello from a shell alias'
git hello
```

هذا مخرج الطوارئ للاختصارات متعددة الخطوات، مثلًا `!git add -A && git status -sb`. أبقِ Shell Aliases قصيرة؛ وأي شيء معقد مكانه Script حقيقي.

## قواعد وحدود (Rules and Limits)

| القاعدة | التفصيل |
|---|---|
| لا تستطيع الـAliases تجاوز المدمجة | `alias.status` يُتجاهل؛ `git status` يشغّل الأمر الحقيقي دائمًا |
| الوسائط تُلْحق | `git lg -5` يضيف `-5` إلى نهاية التوسع |
| تستطيع الـAliases مناداة Aliases | قد يتوسع `alias.lg` إلى اسم Alias آخر |
| `!` تعني Shell | الباقي يعمل في الـShell، من جذر الـRepository |
| الـAliases شخصية | تعيش في `~/.gitconfig`، أبدًا في الـRepository |

## أوامر جاهزة (Commands)

```bash
# Define aliases
git config --global alias.st "status -sb"
git config --global alias.lg "log --oneline --graph --decorate"
git config --global alias.unstage "restore --staged"

# Shell alias
git config --global alias.hello '!echo hello'

# List all aliases
git config --global --get-regexp '^alias\.'

# Remove one alias
git config --global --unset alias.st

# Edit the config file directly (aliases are under [alias])
git config --global --edit
```

## أخطاء شائعة (Common Mistakes)

- **محاولة إعادة تعريف مدمج:** `git config --global alias.status "log"` لا يفعل شيئًا؛ يتجاهل Git الـAliases التي تظلّل أوامر حقيقية. اختر اسمًا مختلفًا.
- **نسيان علامات الاقتباس:** دونها يقسّم الـShell القيمة ولا يُحفظ إلا الكلمة الأولى. ضع التوسع بين اقتباس دائمًا.
- **إخفاء عمليات خطرة خلف أسماء ودودة:** Alias مثل `git undo` يشغّل `reset --hard` سيدمّر عملًا في النهاية. سمِّ الـAliases المدمّرة بحيث يكون خطرها واضحًا، أو لا تنشئها.
- **الاعتماد على الـAliases في التوثيق أو الـScripts:** الزملاء وأجهزة CI ليس لديهم Aliases الخاصة بك. اكتب الأمر الكامل في أي شيء مشترك.
- **الإفراط في الاختصار:** إذا لم تستطع تذكّر ما يفعله `git xq`، فلا يوفّر شيئًا. اختصر الأوامر التي تشغّلها يوميًا حقًا.
- **توقّع عمل الـAliases خارج Git:** `git st` يعمل، و`st` وحده لا، ما لم تعرّف أيضًا Shell Alias في ملف Shell Profile.

## تمرين (Exercise)

1. عرّف `st` و`lg` و`last` و`unstage` كما أعلاه، ثم اعرضها بـ`git config --global --get-regexp '^alias\.'`.
2. شغّل `git lg -3` وتأكد أن الوسيط الإضافي وصل إلى `git log`.
3. أنشئ Shell Alias واحدًا بـ`!` وشغّله من مجلد فرعي في Repository؛ لاحظ أنه يُنفَّذ من جذر الـRepository.
4. جرّب تعريف `alias.status` وتأكد أن `git status` ما زال يشغّل الأمر المدمج؛ ثم أزل الـAlias عديم الفائدة.

## المصادر الرسمية (Official References)

يتبع هذا الدرس توثيق Git الرسمي:

- [Git documentation: git-config (aliases)](https://git-scm.com/docs/git-config)

---

[السابق: Commit Message Templates](58-commit-message-templates.md) · [فهرس مسار Git](README.md) · [التالي: Directory-Specific Configuration — Conditional Includes](60-directory-specific-configuration.md)
