<div align="center">

**العربية** &nbsp;·&nbsp; [English](video-skills.en.md)

</div>

<div dir="rtl">

# ٣ سكلز للمونتاج بكلود

سكلز ذكرتها في فيديوهاتي. صنعها أشخاص آخرون، والروابط تذهب إلى صفحاتهم الأصلية.

> اقرأ ملف <span dir="ltr"><code>SKILL.md</code></span> قبل أن تنصّب أي سكل، ونصّب فقط ما تثق به. Claude Code يحتاج خطة Pro أو أعلى.

## ١. Bang Motion

يصنع مقدمات وموشن كرافك للفيديو داخل المتصفح.

**الرابط:** <span dir="ltr">[github.com/bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion)</span>، من Bang Tutorial<br>
**النجوم:** ٣٫٦ ألف<br>
**الرخصة:** MIT<br>
**يعمل في:** Claude Code

**التنصيب:** اكتب داخل Claude Code:

</div>

```
/plugin marketplace add bangtutorial/bang-motion
/plugin install bang-motion@bang-motion
```

<div dir="rtl">

**تحتاج:** لتصدير الفيديو MP4 تحتاج Node و ffmpeg على جهازك.

**جرّب:** «اصنع لي مقدمة خمس ثوانٍ لقناتي»

> للكتابة العربية: اطلب أن تتحرك الكلمة كاملة، لا حرفاً حرفاً، حتى تبقى الحروف متصلة.

## ٢. Vox Explainer

يحوّل أي موضوع إلى فيديو شرح بأسلوب Vox: نص، صوت، صور، حركة، وموسيقى.

**الرابط:** <span dir="ltr">[github.com/CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill)</span>، من CK42BB<br>
**النجوم:** ٤١٦<br>
**الرخصة:** MIT<br>
**يعمل في:** Claude Code

**التنصيب:** اكتب في الطرفية (Terminal):

</div>

```
git clone https://github.com/CK42BB/vox-explainer-skill ~/.claude/skills/vox-explainer
```

<div dir="rtl">

**تحتاج:** مفتاح من Atlas Cloud، يُدفع حسب الاستعمال. صاحب السكل يقدّر الكلفة بين ٣ و٨ دولارات لكل فيديو مدته دقيقة (أسعار يوليو ٢٠٢٦). وتحتاج ffmpeg على جهازك.

**جرّب:** «اصنع فيديو شرح عن تاريخ القهوة»

> أمر التنصيب في صفحة السكل فيه كلمة YOURUSER. الأمر الصحيح هو الذي هنا. ولم نتأكد بعد أن صوته يتكلم العربية.

## ٣. Claude Drawing

يجعل كلود يرسم لوحات بالكود، بـ ٨٣ أسلوباً من الحبر إلى الألوان المائية.

**الرابط:** <span dir="ltr">[github.com/cloveric/claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill)</span>، من cloveric<br>
**النجوم:** ٦٠٣<br>
**الرخصة:** MIT<br>
**يعمل في:** Claude Code

**التنصيب:** اكتب في الطرفية (Terminal):

</div>

```
git clone https://github.com/cloveric/claude-drawing-skill.git ~/.claude/skills/claude-drawing
pip install -r ~/.claude/skills/claude-drawing/requirements.txt
```

<div dir="rtl">

**تحتاج:** Python على جهازك.

**جرّب:** «ارسم لي منظر غروب بأسلوب الألوان المائية»

---

عدد النجوم كما كان في ٨ ديسمبر ٢٠٢٦. [ارجع إلى الصفحة الرئيسية](../README.md#سكلز-من-فيديوهاتي)

</div>
