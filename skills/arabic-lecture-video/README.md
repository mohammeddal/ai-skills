<div dir="rtl">

# arabic-lecture-video

يحوّل محاضرتك إلى فيديو تعليمي قصير بالعربي: رسومات تتحرك، وكابشن واضح، وسؤال في النهاية.

| | |
|---|---|
| **ماذا يفعل** | ترفع ملف PDF أو سلايدات أو ملاحظات، فيكتب كلود خطة الدرس ويصنع فيديو MP4 (1280×720) مع ملف كابشن SRT. |
| **ماذا تحتاج** | تطبيق كلود مع تفعيل <span dir="ltr">Code execution and file creation</span> من <span dir="ltr">Settings › Capabilities</span>. |
| **التنزيل** | [arabic-lecture-video.zip](https://github.com/mohammeddal/ai-skills/raw/main/downloads/arabic-lecture-video.zip) |
| **الفيديو** | على إنستغرام: [<span dir="ltr">@mohammeddala_ali</span>](https://www.instagram.com/mohammeddala_ali/) |

## التنصيب

- **تطبيق كلود:** نزّل ملف ZIP، ثم <span dir="ltr">Customize › Skills › Upload a skill</span> واختر الملف.
- **Claude Code:** <span dir="ltr"><code>./install.sh arabic-lecture-video</code></span>

الخطوات كاملة في [دليل التنصيب](../../docs/install.md).

## ماذا تقول لكلود

ارفع المحاضرة، ثم اكتب:

- «حوّلها إلى فيديو تعليمي»
- «سوّي فيديو شرح بالعربي للقسم الثاني فقط، دقيقة واحدة»
- «اعمل فيديو تجريبي» (بدون ملف: يستعمل المثال الموجود في السكل عن عمر النصف للدواء)

## الصوت

- **بدون شيء إضافي:** كلود يضع صوتاً آلياً. يعمل، لكن صوته آلي.
- **بصوتك:** سجّل المحاضرة بصوتك وارفع التسجيل مع الملف، فيضبط كلود المشاهد على صوتك.
- **صوت ذكاء اصطناعي أوضح:** سجّل النص بأداة صوت مثل Gemini، ثم ارفع الملف الصوتي بنفس الطريقة.

## قبل أن تشاركه

راجع كل رقم وكل مصطلح وجواب السؤال مع المحاضرة الأصلية قبل أن تعرض الفيديو على طلابك. كلود يذكر الصفحات التي أخذ منها كل معلومة لتسهّل عليك المراجعة.

## ما في المجلد

- <span dir="ltr"><code>SKILL.md</code></span>: التعليمات التي يقرأها كلود.
- <span dir="ltr"><code>references.md</code></span>: شكل خطة الدرس (storyboard).
- <span dir="ltr"><code>scripts/</code></span>: برنامج Python يرسم المشاهد ويصنع الفيديو.
- <span dir="ltr"><code>examples/</code></span>: مثال كامل بالعربي.
- <span dir="ltr"><code>assets/</code></span>: خطوط Noto Sans Arabic و DejaVu Sans، ولكل خط رخصته في نفس المجلد.

</div>

---

# arabic-lecture-video

Turns your lecture into a short teaching video in Arabic (or English): moving diagrams, clear captions and a question at the end.

| | |
|---|---|
| **What it does** | Upload a PDF, slides or notes. Claude writes a lesson plan and makes an MP4 (1280×720) with an SRT caption file. |
| **What you need** | The Claude app with Code execution and file creation turned on in Settings › Capabilities. |
| **Download** | [arabic-lecture-video.zip](https://github.com/mohammeddal/ai-skills/raw/main/downloads/arabic-lecture-video.zip) |
| **Video** | On Instagram: [@mohammeddala_ali](https://www.instagram.com/mohammeddala_ali/) |

## Install

- **The Claude app:** download the ZIP, then Customize › Skills › Upload a skill and pick the file.
- **Claude Code:** `./install.sh arabic-lecture-video`

Full steps in the [install guide](../../docs/install.en.md).

## What to say to Claude

Upload the lecture, then type:

- "Turn it into a teaching video"
- "Make a one-minute Arabic video of section 2 only"
- "Make a sample video" (with no file it uses the skill's own half-life example)

## The voice

- **Nothing extra:** Claude adds a synthetic voice. It works, but it sounds robotic.
- **Your voice:** record the lecture yourself and upload the recording with the file; Claude times the scenes to it.
- **A clearer AI voice:** record the script with a voice tool such as Gemini, then upload that audio file the same way.

## Before you share it

Check every number, term and the quiz answer against the original lecture before you show the video to students. Claude names the pages each point came from to make that easier.

## What's in the folder

- `SKILL.md`: the instructions Claude reads.
- `references.md`: the lesson plan (storyboard) format.
- `scripts/`: the Python program that draws the scenes and makes the video.
- `examples/`: a complete Arabic example.
- `assets/`: the Noto Sans Arabic and DejaVu Sans fonts, each with its licence in the same folder.
