# Tools

For whoever maintains this repo. Followers don't need anything here.

## Add a skill

1. Copy `tools/skill-template/` to `skills/<skill-name>/` (lowercase letters, digits and hyphens; the folder name and the `name:` in `SKILL.md` must match).
2. Write `SKILL.md` (what Claude reads) and `README.md` (what people read, Arabic then English).
3. Run `tools/pack.sh <skill-name>` to build `downloads/<skill-name>.zip`.
4. Add one row to the skills table in `README.md` and `README.en.md` (keep it to three columns so it fits a phone):

   ```
   | [`skill-name`](skills/skill-name) | What it does, in one line | [ZIP](https://github.com/mohammeddal/ai-skills/raw/main/downloads/skill-name.zip) |
   ```

5. Test it: `./install.sh <skill-name> --project /tmp/try`, then ask Claude for the job in a fresh session.

Before every push, check that nothing private is in the change: no names of people or employers, no account IDs, no keys, no paths from a personal computer.
