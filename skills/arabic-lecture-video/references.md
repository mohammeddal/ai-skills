# Storyboard and rendering

Make a UTF-8 JSON document. See [the Arabic example](examples/half-life-ar.json) for all fields on a complete video. These are the choices for each scene.

| Field | Accepted content |
| --- | --- |
| `language` | `ar` for right-to-left layout and Arabic speech, or `en` for English |
| `style` | `pen` (the default: a stylus draws each scene on alternating light and dark grounds) or `classic` (calm dark cards) |
| `subject` | Short course or topic above the slide title |
| `scenes[].title` | How the scene should read as a headline |
| `scenes[].subtitle` | Optional supporting text, one short sentence |
| `scenes[].layout` | `flow` for directional arrows, `compare` for cards, `graph` for a numeric line graph, `quiz` for a multiple-choice reveal, or `anatomy` for a labelled medical drawing (pen style only) |
| `scenes[].nodes` | One to four card objects with a short `label` and optional short `value`. Use for flow, compare and quiz. |
| `scenes[].picture` | For anatomy, one drawing from the table below |
| `scenes[].labels` | For anatomy, one to six `{"text": "...", "point": "..."}` labels. `text` is at most 40 characters. `point` is a named part from the table below; for any other spot use `"at": [x, y]`, fractions of the drawing's width and height from its top left |
| `scenes[].answer` | For quiz, the correct card index starting at zero |
| `scenes[].points` | For graph, two to eight `{"x": number, "y": number}` points with strictly increasing x values |
| `scenes[].x_label`, `scenes[].y_label` | Graph axis labels, with units where appropriate |
| `scenes[].cues[].speech` | The exact words to narrate in one short beat |
| `scenes[].cues[].caption` | Optional shorter caption. Required when speech is over 145 characters. |
| `scenes[].cues[].reveal` | Optional total number of visible cards or points after the current beat. Use zero for the question cue and the full option count for the answer cue. |
| `scenes[].cues[].hold` | Optional seconds of silence after a synthetic speech cue. The default is 0.3. Add a longer pause to allow students to think. |
| `scenes[].cues[].seconds` | Optional timing for a full instructor recording. Set on every cue and use real measured durations that add up to the recording duration. Otherwise the renderer estimates boundaries. |

## Anatomy drawings

Real medical drawings from Servier Medical Art (CC BY 4.0), bundled in `assets/anatomy/`. The renderer writes their credit on every anatomy scene. Name the credit in your reply too: "Illustrations adapted from Servier Medical Art, CC BY 4.0". Front views show the body's right side on the viewer's left, as in an anatomy book; the point names already account for this.

| `picture` | Drawing | Named `point`s |
| --- | --- | --- |
| `digestive` | Digestive system (الجهاز الهضمي) | `mouth`, `esophagus`, `liver`, `gallbladder`, `stomach`, `small_intestine`, `large_intestine`, `rectum` |
| `heart` | Heart (front view) (القلب (من الأمام)) | `aorta`, `superior_vena_cava`, `inferior_vena_cava`, `pulmonary_artery`, `right_atrium`, `left_atrium`, `right_ventricle`, `left_ventricle` |
| `kidney` | Kidney (section) (الكلية (مقطع)) | `cortex`, `pyramid`, `renal_pelvis`, `ureter` |
| `lungs` | Lungs (الرئتان) | `trachea`, `bronchi`, `right_lung`, `left_lung` |
| `brain` | Brain (side view) (الدماغ (من الجانب)) | `frontal_lobe`, `parietal_lobe`, `occipital_lobe`, `temporal_lobe` |
| `liver` | Liver (الكبد) | `right_lobe`, `left_lobe` |
| `stomach` | Stomach (المعدة) | `esophagus`, `fundus`, `body`, `pylorus` |
| `neuron` | Neuron (الخلية العصبية) | `dendrites`, `cell_body`, `nucleus`, `axon`, `myelin`, `axon_terminals` |
| `eye` | Eye (section) (العين (مقطع)) | `cornea`, `lens`, `vitreous`, `retina`, `optic_nerve` |
| `skeleton` | Skeleton (الهيكل العظمي) | `skull`, `ribs`, `spine`, `pelvis`, `humerus`, `femur`, `tibia` |
| `cell` | Cell (empty) (خلية (فارغة)) | `membrane`, `cytoplasm` |

Use the closest drawing and label only what the source lecture names. Do not label a part the drawing does not show. Each label reveals with its cue, so order labels as the narration names them.

## Reading order

For Arabic, cards and flow arrows read right to left. Numeric charts keep the conventional left-to-right time axis. Keep captions under about 100 characters for classroom readability and split a long voiceover into several short beats.

The renderer outputs a widescreen 1280×720 MP4 with burned-in captions and a matching SRT. In the pen style, scenes alternate a light and a dark ground, the pen writes each heading in reading order, draws each card, curve and label as its cue begins, and traces anatomy drawings before colouring them. Rendering takes about as long as the video plays. To test it on a normal Python environment with FFmpeg already available, run:

```bash
python -m pip install Pillow numpy espeakng-loader
python scripts/render.py examples/half-life-ar.json lecture.mp4
```

The pen style also needs `numpy`. Add `--silent` for a video with no narration: each caption then stays on screen long enough to read. Install `imageio-ffmpeg` only if FFmpeg is absent. The speech package is unnecessary if using `--voiceover` or a working `espeak-ng` binary. To check Arabic support, run `python -c "from PIL import features; print(features.check_feature('raqm'))"`. The scripts expect a Pillow wheel with libraqm enabled. The bundled fonts (Almarai, Noto Sans Arabic, DejaVu Sans) and drawings are distributed under their included licences.
