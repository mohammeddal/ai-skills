<div align="center">

[العربية](video-skills.md) &nbsp;·&nbsp; **English**

</div>

# 3 skills to make videos with Claude

Skills I mentioned in my videos. Other people made them; the links go to their own pages.

> Read a skill's `SKILL.md` before you install it, and install only what you trust. Claude Code needs the Pro plan or higher.

## 1. Bang Motion

Makes video openers and motion graphics in the browser.

**Link:** [github.com/bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion), by Bang Tutorial<br>
**Stars:** 3.6k<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type inside Claude Code:

```
/plugin marketplace add bangtutorial/bang-motion
/plugin install bang-motion@bang-motion
```

**You need:** To export an MP4 you need Node and ffmpeg on your computer.

**Try:** "Make me a five-second opener for my channel"

> For Arabic text: ask it to animate whole words, never letter by letter, so the letters stay joined.

## 2. Vox Explainer

Turns any topic into a Vox-style explainer video: script, voice, images, motion and music.

**Link:** [github.com/CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill), by CK42BB<br>
**Stars:** 416<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type in the Terminal:

```
git clone https://github.com/CK42BB/vox-explainer-skill ~/.claude/skills/vox-explainer
```

**You need:** An Atlas Cloud key, paid per use. The maker estimates $3 to $8 per one-minute film (July 2026 prices). You also need ffmpeg on your computer.

**Try:** "Make an explainer video about the history of coffee"

> The install line on the skill's page says YOURUSER; the right one is the line here. We haven't checked whether its voice speaks Arabic.

## 3. Claude Drawing

Makes Claude paint pictures with code, in 83 styles from ink wash to watercolour.

**Link:** [github.com/cloveric/claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill), by cloveric<br>
**Stars:** 603<br>
**Licence:** MIT<br>
**Works in:** Claude Code

**Install:** type in the Terminal:

```
git clone https://github.com/cloveric/claude-drawing-skill.git ~/.claude/skills/claude-drawing
pip install -r ~/.claude/skills/claude-drawing/requirements.txt
```

**You need:** Python on your computer.

**Try:** "Paint me a sunset in watercolour style"

---

Star counts as of 8 Dec 2026. [Back to the front page](../README.en.md#skills-from-my-videos)
