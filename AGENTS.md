
# Courses: rules for AI assistants

Reply to the owner in the language he uses (Urdu / Roman Urdu / English). Give Termux commands one per line.

## Structure
- Course data: `courses/_data/<slug>.json` (start from `_template.json`). Categories: `courses/_data/_categories.json`.
- Generator: `scripts/gen_courses.py`. Catalog: `scripts/gen_catalog.py` -> `app-catalog.json`.
- Publish script: `scripts/publish_courses.py` (runs the generator, keeps existing course pages, adds lang.js and voice).
- Voice: `courses/voice.js` plays `audio/map.json` MP3s for each `<details>` box. Urdu `ur-PK-UzmaNeural`, English `en-US-JennyNeural` (female).
- GitHub Actions `.github/workflows/course-voice.yml` builds pages and audio and commits them.

## Always
1. Run `git pull` first (the bot pushes commits).
2. Do NOT run `gen_courses.py` on its own: it erases hand edits and the lang.js line.
3. Do not create MP3s on the phone; GitHub does it.
4. Show `git status --short` and `git diff --stat` before commit. Stop if content is deleted unexpectedly.

## New course
Create the JSON (both `ur` and `en`), commit, push. The workflow does the rest. Check the Actions tab.

## Change an existing course
- Edit its `index.html` directly (both `courses/...` and `courses/en/...`) to keep hand edits. Keep the JSON in step.
- Then GitHub -> Actions -> "Course voice" -> Run workflow. Only changed text gets new audio.
- Regenerating from JSON means deleting that `index.html`; ask the owner first, hand edits are lost.

## Exceptions
- Tajweed (`custom: true`): never add AI voice to Quran text.
- AI Tools (`courses/ai-tools/`, custom slides page): lessons are `LESSONS` and `EN` inside `index.html`. Its voice is made by `scripts/make_voice.py courses/ai-tools/index.html`; the workflow runs this automatically.

## Animated maps
- `courses/anim/<course-slug>.json` shows an animated flow map (`courses/motion.js`).
- Format: {"<number>": [{"icon": "..", "ur": "..", "en": ".."}, ...]}. Number = lesson (slide courses) or day (day courses), starting at 1. Use 3-5 short, factually correct steps.
- Every new course gets this file with a map for each lesson/day that describes a process. To add to an old course, create the file only; do not edit the page.
