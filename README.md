<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-ar-dark.png">
  <img src="assets/banner-ar-light.png" width="100%" alt="سكلز جاهزة للذكاء الاصطناعي: اختَر السكل، نصّبه بدقيقة، اطلب بكلامك">
</picture>

**العربية** &nbsp;·&nbsp; [English](README.en.md)

</div>

<div dir="rtl">

## ما هذا المكان؟

هنا تجد السكلز التي أشرحها في فيديوهاتي. كل سكل جاهز: تنزّله، تنصّبه مرة واحدة، ثم تطلب من كلود بكلامك العادي.

## ما هو السكل؟

السكل مجلد صغير فيه تعليمات مكتوبة تعلّم كلود مهمة واحدة بطريقة محددة. لا تحتاج أن تشرح له المطلوب في كل مرة: تنصّب السكل مرة واحدة، وكلود يستعمله وحده عندما تطلب تلك المهمة.

## ابدأ بثلاث خطوات

**١. اختَر السكل**<br>
من جدول السكلز في الأسفل. كل سكل له صفحة تشرح ماذا يفعل وماذا يحتاج.

**٢. نصّبه**<br>
في تطبيق كلود أو في Claude Code. الطريقتان مشروحتان خطوة بخطوة في [دليل التنصيب](docs/install.md).

**٣. اطلب بكلامك**<br>
اكتب لكلود ما تريده كما تكتب لصديق. صفحة كل سكل فيها جمل جاهزة تجرّبها.

## السكلز

| السكل | ماذا يفعل | التنزيل |
|---|---|:---:|
| [`arabic-lecture-video`](skills/arabic-lecture-video) | يحوّل محاضرتك إلى فيديو تعليمي بالعربي، برسومات وكابشن وسؤال | [ZIP](https://github.com/mohammeddal/ai-skills/raw/main/downloads/arabic-lecture-video.zip) |

اضغط **Watch** أعلى الصفحة ليصلك كل سكل جديد.

## سكلز من فيديوهاتي

سكلز صنعها أشخاص آخرون وذكرتها في فيديوهاتي. كل صفحة فيها رابط السكل الأصلي، وأمر التنصيب، وجملة تجرّبها.

<!-- videos:start -->
| الفيديو | السكلز |
|---|---|
| [أفكار وأسماء مختلفة من كلود (antialgorithm)](from-videos/same-name.md) | antialgorithm |
| [فريق موظفين من كلود، وأنت المدير (Agency Agents)](from-videos/one-man-company.md) | Agency Agents |
| [حوّل درسك إلى لعبة (Game-Anything)](from-videos/lesson-into-a-game.md) | Game-Anything |
| [٥ سكلز يبدأ بها كل مبتدئ](from-videos/five-beginner-skills.md) | Humanizer، Skill Creator، Excel، Caveman، PowerPoint |
| [٣ سكلز للمونتاج بكلود](from-videos/video-skills.md) | Bang Motion، Vox Explainer، Claude Drawing |
| [اشرح لي كأني طفل (ELI5)](from-videos/eli5.md) | ELI5 |
| [رسومات تتبع الماوس (Hairline)](from-videos/hairline.md) | Hairline |
| [كلود يشاهد أي فيديو (/watch)](from-videos/watch.md) | /watch |
| [سكلز جاهزة للمحاسبين والمحامين وأطباء الأسنان](from-videos/job-kits.md) | إضافات أنثروبيك للشغل، Claude for Legal، Dental AI Skills |
| [من فيديوهات سابقة](from-videos/older-reels.md) | Roast Room، Claude Code Game Studios، rea-video |
| [سكلز أخرى تستحق التجربة](from-videos/more-skills.md) | /court، Taste Skill، Impeccable، Ponytail، Graphify وغيرها |
<!-- videos:end -->

## التنصيب باختصار

- **في تطبيق كلود** (الموقع أو تطبيق الكمبيوتر): نزّل ملف ZIP للسكل من الجدول، ثم ارفعه من <span dir="ltr">Customize › Skills</span>.
- **في Claude Code، كل السكلز معاً:** أمر واحد، وتصلك السكلز الجديدة بالتحديث.
- **في Claude Code، سكل واحد:** انسخ المستودع وشغّل <span dir="ltr"><code>./install.sh</code></span> مع اسم السكل.

الشرح الكامل مع الأوامر: [دليل التنصيب](docs/install.md).

## أسئلة سريعة

**هل أحتاج خبرة في البرمجة؟**<br>
لا. في تطبيق كلود ترفع ملفاً واحداً فقط.

**على أي خطة يعمل؟**<br>
السكلز تعمل على كل خطط كلود، بشرط تفعيل <span dir="ltr">Code execution and file creation</span> من الإعدادات.

**كيف أحدّث سكل نصّبته من قبل؟**<br>
نزّل النسخة الجديدة ونصّبها بنفس الطريقة، فتأخذ مكان القديمة.

**هل أستطيع أن أعرف ماذا يفعل السكل قبل تنصيبه؟**<br>
نعم. كل سكل ملفات نصية مفتوحة أمامك في مجلد <span dir="ltr"><code>skills</code></span>. اقرأ ملف <span dir="ltr"><code>SKILL.md</code></span> قبل التنصيب، وهذه عادة جيدة مع أي سكل تنزّله من الإنترنت.

**عندي سؤال أو السكل لم يعمل معي؟**<br>
اكتب سؤالك في تعليق على الفيديو الذي شرح السكل، أو افتح Issue هنا.

## من أنا

**م. محمد دلة علي**، خبير ذكاء اصطناعي وبيانات. أشرح أدوات الذكاء الاصطناعي بالعربي، وكل شرح جديد يُنشر أولاً على إنستغرام: [<span dir="ltr">@mohammeddala_ali</span>](https://www.instagram.com/mohammeddala_ali/)

## الرخصة

[MIT](LICENSE). استعمل السكلز وعدّل عليها وشاركها كما تريد.

</div>
