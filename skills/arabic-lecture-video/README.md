<div dir="rtl">

# arabic-lecture-video

يحوّل محاضرتك إلى فيديو تعليمي قصير بالعربي: قلم يرسم كل مشهد أمام الطالب، ورسومات حقيقية لجسم الإنسان، وكابشن واضح، وسؤال في النهاية.

| | |
|---|---|
| **ماذا يفعل** | ترفع ملف PDF أو سلايدات أو ملاحظات، فيكتب كلود خطة الدرس ويصنع فيديو MP4 (1280×720) مع ملف كابشن SRT. المشاهد تتناوب بين خلفية فاتحة وغامقة، والقلم يكتب العناوين ويرسم البطاقات والرسم البياني، ويرسم الأعضاء ثم يلوّنها ويكتب أسماءها. |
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
- «اعمل فيديو تجريبي» (بدون ملف: يستعمل المثال الموجود في السكل عن عمر النصف للدواء ورحلته بالجسم)
- «أضف مشهد للقلب وأشّر على البطينين»

## الصوت

- **بدون صوت:** قل لكلود «بدون صوت»، فيبقى كل كابشن على الشاشة وقتاً يكفي لقراءته.
- **صوت آلي:** إذا لم تطلب شيئاً، يضع كلود صوتاً آلياً. يعمل، لكن صوته آلي.
- **بصوتك:** سجّل المحاضرة بصوتك وارفع التسجيل مع الملف، فيضبط كلود المشاهد على صوتك.
- **صوت ذكاء اصطناعي أوضح:** سجّل النص بأداة صوت مثل Gemini، ثم ارفع الملف الصوتي بنفس الطريقة.

## قبل أن تشاركه

راجع كل رقم وكل مصطلح وجواب السؤال مع المحاضرة الأصلية قبل أن تعرض الفيديو على طلابك. كلود يذكر الصفحات التي أخذ منها كل معلومة لتسهّل عليك المراجعة.

## ما في المجلد

- <span dir="ltr"><code>SKILL.md</code></span>: التعليمات التي يقرأها كلود.
- <span dir="ltr"><code>references.md</code></span>: شكل خطة الدرس (storyboard).
- <span dir="ltr"><code>scripts/</code></span>: برنامج Python يرسم المشاهد ويصنع الفيديو (<span dir="ltr"><code>pen.py</code></span> للقلم، و <span dir="ltr"><code>render.py</code></span> للتشغيل).
- <span dir="ltr"><code>examples/</code></span>: مثال كامل بالعربي.
- <span dir="ltr"><code>assets/anatomy/</code></span>: ١١ رسمة لجسم الإنسان من Servier Medical Art (رخصة CC BY 4.0): القلب، الرئتان، الدماغ، الجهاز الهضمي، الكبد، المعدة، الكلية، الخلية العصبية، العين، الهيكل العظمي، والخلية. المصادر في <span dir="ltr"><code>CREDITS.md</code></span>.
- <span dir="ltr"><code>assets/</code></span>: خطوط Almarai و Noto Sans Arabic و DejaVu Sans، ولكل خط رخصته في نفس المجلد.

</div>

---

# arabic-lecture-video

Turns your lecture into a short teaching video in Arabic (or English): a pen draws each scene in front of the student, real drawings of the human body, clear captions and a question at the end.

| | |
|---|---|
| **What it does** | Upload a PDF, slides or notes. Claude writes a lesson plan and makes an MP4 (1280×720) with an SRT caption file. Scenes alternate light and dark grounds; the pen writes the headings, draws the cards and graph, and traces organs before colouring and labelling them. |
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
- "Make a sample video" (with no file it uses the skill's own example: a drug's half-life and its path through the body)
- "Add a heart scene and point to the ventricles"

## The voice

- **No voice:** tell Claude "no voice" and each caption stays on screen long enough to read.
- **Synthetic voice:** if you don't ask for anything, Claude adds one. It works, but it sounds robotic.
- **Your voice:** record the lecture yourself and upload the recording with the file; Claude times the scenes to it.
- **A clearer AI voice:** record the script with a voice tool such as Gemini, then upload that audio file the same way.

## Before you share it

Check every number, term and the quiz answer against the original lecture before you show the video to students. Claude names the pages each point came from to make that easier.

## What's in the folder

- `SKILL.md`: the instructions Claude reads.
- `references.md`: the lesson plan (storyboard) format.
- `scripts/`: the Python program that draws the scenes and makes the video (`pen.py` for the pen, `render.py` to run it).
- `examples/`: a complete Arabic example.
- `assets/anatomy/`: 11 drawings of the human body from Servier Medical Art (CC BY 4.0): heart, lungs, brain, digestive system, liver, stomach, kidney, neuron, eye, skeleton and cell. Sources in `CREDITS.md`.
- `assets/`: the Almarai, Noto Sans Arabic and DejaVu Sans fonts, each with its licence in the same folder.
