<div align="center">

[العربية](install.md) &nbsp;·&nbsp; **English**

</div>

# Install guide

Pick the way that matches where you use Claude. You only need one.

| Where do you use Claude? | Go to |
|---|---|
| The Claude app (web or desktop) | [Way 1](#way-1-the-claude-app) |
| Claude Code, and you want all the skills | [Way 2](#way-2-claude-code-all-the-skills-at-once) |
| Claude Code, and you want one skill | [Way 3](#way-3-claude-code-one-skill) |

---

## Way 1: the Claude app

The easiest way, with no coding.

**One time only:** open Settings › Capabilities and turn on "Code execution and file creation".

Then, for each skill:

1. In the [skills table](../README.en.md#skills), press the download link. You get a ZIP file. Leave it as it is; don't unzip it.
2. In Claude, open Customize › Skills.
3. Press **+**, then **Create skill**, then **Upload a skill**, and choose the ZIP.
4. Start a new chat and ask in your own words. The skill's page has ready sentences to try.

**To update:** download the new ZIP and upload it the same way.

> If your account belongs to a team or company (Team or Enterprise) and you can't find the upload button, the account owner is the one who turns skills on.

---

## Way 2: Claude Code, all the skills at once

Type this command inside Claude Code:

```
/plugin install ai-skills --marketplace mohammeddal/ai-skills
```

Done. Ask in your own words and Claude picks the right skill.

<details>
<summary>The command didn't work? Your Claude Code is an older version</summary>
<br>

Update Claude Code, or type these two commands one after the other:

```
/plugin marketplace add mohammeddal/ai-skills
```

```
/plugin install ai-skills@ai-skills
```

</details>

**To update** when I add new skills:

```
/plugin marketplace update ai-skills
```

```
/reload-plugins
```

---

## Way 3: Claude Code, one skill

Type these in the Terminal. Replace `skill-name` with the skill's name from the table.

```bash
git clone https://github.com/mohammeddal/ai-skills.git
```

```bash
cd ai-skills
```

```bash
./install.sh skill-name
```

The skill is now in `~/.claude/skills` and works in all your projects. If it doesn't show up, type `/reload-skills` inside Claude Code.

Other useful commands:

| Command | What it does |
|---|---|
| `./install.sh` | Lists the skills in the repo |
| `./install.sh --all` | Installs every skill |
| `./install.sh skill-name --project .` | Installs the skill for one project only, in the folder you're in |

**To update:** run `git pull` inside the `ai-skills` folder, then run the install command again.

---

## Remove a skill

- **The Claude app:** from the same Customize › Skills page.
- **Claude Code:** delete the skill's folder from `~/.claude/skills`. If you installed with Way 2, type `/plugin` and remove `ai-skills` from the installed list.
