# Storyboard and rendering

Make a UTF-8 JSON document. See [the Arabic example](examples/half-life-ar.json) for all fields on a complete video. These are the choices for each scene.

| Field | Accepted content |
| --- | --- |
| `language` | `ar` for right-to-left layout and Arabic speech, or `en` for English |
| `subject` | Short course or topic above the slide title |
| `scenes[].title` | How the scene should read as a headline |
| `scenes[].subtitle` | Optional supporting text, one short sentence |
| `scenes[].layout` | `flow` for directional arrows, `compare` for cards, `graph` for a numeric line graph, or `quiz` for a multiple-choice reveal |
| `scenes[].nodes` | One to four card objects with a short `label` and optional short `value`. Use for flow, compare and quiz. |
| `scenes[].answer` | For quiz, the correct card index starting at zero |
| `scenes[].points` | For graph, two to eight `{"x": number, "y": number}` points with strictly increasing x values |
| `scenes[].x_label`, `scenes[].y_label` | Graph axis labels, with units where appropriate |
| `scenes[].cues[].speech` | The exact words to narrate in one short beat |
| `scenes[].cues[].caption` | Optional shorter caption. Required when speech is over 145 characters. |
| `scenes[].cues[].reveal` | Optional total number of visible cards or points after the current beat. Use zero for the question cue and the full option count for the answer cue. |
| `scenes[].cues[].hold` | Optional seconds of silence after a synthetic speech cue. The default is 0.3. Add a longer pause to allow students to think. |
| `scenes[].cues[].seconds` | Optional timing for a full instructor recording. Set on every cue and use real measured durations that add up to the recording duration. Otherwise the renderer estimates boundaries. |

For Arabic, cards and flow arrows read right to left. Numeric charts keep the conventional left-to-right time axis. Keep captions under about 100 characters for classroom readability and split a long voiceover into several short beats.

The renderer outputs a widescreen 1280×720 MP4 with burned-in captions and a matching SRT. To test it on a normal Python environment with FFmpeg already available, run:

```bash
python -m pip install Pillow espeakng-loader
python scripts/render.py examples/half-life-ar.json lecture.mp4
```

Install `imageio-ffmpeg` only if FFmpeg is absent. The speech package is unnecessary if using `--voiceover` or a working `espeak-ng` binary. To check Arabic support, run `python -c "from PIL import features; print(features.check_feature('raqm'))"`. The scripts expect a Pillow wheel with libraqm enabled. The bundled fonts are distributed under their included licenses.
