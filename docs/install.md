<div align="center">

**العربية** &nbsp;·&nbsp; [English](install.en.md)

</div>

<div dir="rtl">

# دليل التنصيب

اختَر الطريقة حسب المكان الذي تستعمل فيه كلود. تحتاج طريقة واحدة فقط.

| أين تستعمل كلود؟ | اذهب إلى |
|---|---|
| تطبيق كلود (الموقع أو تطبيق الكمبيوتر) | [الطريقة ١](#الطريقة-١-تطبيق-كلود) |
| Claude Code، وتريد كل السكلز | [الطريقة ٢](#الطريقة-٢-claude-code-كل-السكلز-معاً) |
| Claude Code، وتريد سكل واحد | [الطريقة ٣](#الطريقة-٣-claude-code-سكل-واحد) |

---

## الطريقة ١: تطبيق كلود

الأسهل، ولا تحتاج أي برمجة.

**مرة واحدة فقط:** افتح <span dir="ltr">Settings › Capabilities</span> وفعّل <span dir="ltr">Code execution and file creation</span>.

ثم لكل سكل:

1. من [جدول السكلز](../README.md#السكلز) اضغط رابط التنزيل. ينزل عندك ملف ZIP. اتركه كما هو ولا تفك ضغطه.
2. في كلود افتح <span dir="ltr">Customize › Skills</span>.
3. اضغط <span dir="ltr">+</span> ثم <span dir="ltr">Create skill</span> ثم <span dir="ltr">Upload a skill</span>، واختَر ملف ZIP.
4. افتح محادثة جديدة واطلب بكلامك. صفحة السكل فيها جمل جاهزة تجرّبها.

**للتحديث:** نزّل ملف ZIP الجديد وارفعه بنفس الخطوات.

> إذا كان حسابك ضمن فريق أو شركة (Team أو Enterprise) ولم تجد زر الرفع، فمدير الحساب هو من يفعّل السكلز.

---

## الطريقة ٢: Claude Code، كل السكلز معاً

اكتب هذا الأمر داخل Claude Code:

</div>

```
/plugin install ai-skills --marketplace mohammeddal/ai-skills
```

<div dir="rtl">

انتهيت. اطلب بكلامك وكلود يختار السكل المناسب.

</div>

<details dir="rtl">
<summary>الأمر لم يعمل؟ نسختك من Claude Code قديمة</summary>
<br>

حدّث Claude Code، أو اكتب هذين الأمرين واحداً بعد الآخر:

<div dir="ltr">

```
/plugin marketplace add mohammeddal/ai-skills
```

```
/plugin install ai-skills@ai-skills
```

</div>

</details>

<div dir="rtl">

**للتحديث** عندما أضيف سكلز جديدة:

</div>

```
/plugin marketplace update ai-skills
```

```
/reload-plugins
```

<div dir="rtl">

---

## الطريقة ٣: Claude Code، سكل واحد

اكتب هذه الأوامر في الطرفية (Terminal). بدّل <span dir="ltr"><code>skill-name</code></span> باسم السكل من الجدول.

</div>

```bash
git clone https://github.com/mohammeddal/ai-skills.git
```

```bash
cd ai-skills
```

```bash
./install.sh skill-name
```

<div dir="rtl">

السكل الآن في <span dir="ltr"><code>~/.claude/skills</code></span> ويعمل في كل مشاريعك. إذا لم يظهر، اكتب <span dir="ltr"><code>/reload-skills</code></span> داخل Claude Code.

أوامر أخرى مفيدة:

| الأمر | ماذا يفعل |
|---|---|
| <span dir="ltr"><code>./install.sh</code></span> | يعرض أسماء السكلز الموجودة |
| <span dir="ltr"><code>./install.sh --all</code></span> | ينصّب كل السكلز |
| <span dir="ltr"><code>./install.sh skill-name --project .</code></span> | ينصّب السكل لمشروع واحد فقط، في المجلد الذي أنت فيه |

**للتحديث:** اكتب <span dir="ltr"><code>git pull</code></span> داخل مجلد <span dir="ltr"><code>ai-skills</code></span>، ثم شغّل أمر التنصيب مرة ثانية.

---

## حذف سكل

- **تطبيق كلود:** من نفس صفحة <span dir="ltr">Customize › Skills</span>.
- **Claude Code:** احذف مجلد السكل من <span dir="ltr"><code>~/.claude/skills</code></span>. وإذا نصّبت بالطريقة ٢، اكتب <span dir="ltr"><code>/plugin</code></span> واحذف <span dir="ltr"><code>ai-skills</code></span> من قائمة المنصّبة.

</div>
