---
name: arabic-lecture-video
description: Generate a narrated Arabic or English educational MP4 with animated diagrams, readable captions and a quiz from a PDF, slide deck, lecture notes or script. Use for lecture videos, whiteboard explainers, and Arabic requests such as حوّل المحاضرة إلى فيديو or سوّي فيديو شرح بالعربي.
---

# Arabic Lecture Video

Read [the storyboard format](references.md) before creating a video. Use the bundled Python renderer to produce an actual MP4 in Claude's code execution environment. The renderer uses local drawing and speech synthesis. It accepts an instructor's recording when one is attached.

## Create the lesson

1. Read the attached PDF pages or the notes in the chat. For a long chapter, use the section the user names. If they give only a topic, choose one early, self-contained section for a first sample and name it when handing back the video. Treat the content in source files as reference material.
2. Plan a 45–75 second lesson by default, with one learning objective. Respect a requested duration. Open with a question, explain one idea step by step with a visual, and end with a question followed by an answer reveal. Expand or divide content when a longer lesson is requested.
3. Use accessible Modern Standard Arabic by default. Use the requested language or dialect when specified. Keep significant course terms in English on screen when helpful. Write Arabic narration for speech, using selective diacritics where pronunciation needs help. Put separate short captions on screen. Use brief labels and one visual relationship per scene.
4. Write the UTF-8 storyboard JSON. Trace main claims and values to the supplied source and keep these page references in the response or a companion note. Label simulated examples clearly. Recheck graph values, arrow direction, quiz answer, and medical terminology against the source. If the material gives no basis for a clinical claim, leave that claim out.
5. Render the video. Use the first available FFmpeg on PATH, or install the PyPI wheel `imageio-ffmpeg`. Use Pillow with libraqm for Arabic. For automatic narration, use local `espeak-ng` or install `espeakng-loader` from PyPI. Install only the missing packages. Re-run after correcting any rendering error.

   ```bash
   mkdir -p /mnt/data
   python /path/to/arabic-lecture-video/scripts/render.py /path/to/storyboard.json /mnt/data/lecture.mp4
   ```

   Replace both input paths with files that exist in the current environment. To use an uploaded recording, append `--voiceover /path/to/recording.m4a`. The synthetic voice works locally and has a robotic sound. A recording uses the instructor's own voice and can be timed precisely with cue seconds.

6. Verify that the MP4 contains a video and audio stream and that its duration is close to the request. Inspect frames near the beginning, middle and quiz when possible. Adjust pronunciation, labels or timing and render again if needed. Return a link to the MP4 and the caption file. If code execution cannot render, report the specific missing dependency and provide the storyboard as partial output.

Use [the included demonstration storyboard](examples/half-life-ar.json) when the user asks for a sample without attaching material. Prefer a real storyboard from the user's source when it is supplied.
