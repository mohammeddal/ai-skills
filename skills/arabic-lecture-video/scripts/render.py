"""Render a structured lecture to an H.264/AAC MP4 and a caption file.

Two looks: "pen" (the default: a stylus draws each scene on alternating light and dark grounds, with
anatomy scenes traced from real medical drawings) and "classic" (calm dark cards). See pen.py."""

import argparse
from array import array
from functools import lru_cache
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
import wave

from PIL import Image, ImageDraw, ImageFont, features

from voice import Voice, find_ffmpeg, read_recording


WIDTH, HEIGHT = 1280, 720
RATE = 24000
FPS = 25
ASSETS = Path(__file__).resolve().parent.parent / "assets"
BG = "#101c2d"
PANEL = "#17273b"
CARD = "#20354a"
OUTLINE = "#354d65"
INK = "#f2f6fb"
MUTED = "#afc2d6"
ACCENT = "#6be3cb"
GOLD = "#ffcf79"
GRAPH = (218, 297, 1122, 539)


@lru_cache
def font(size, bold, mixed):
    family = "DejaVuSans" if mixed else "NotoSansArabic"
    style = "-Bold" if bold else ("" if mixed else "-Regular")
    return ImageFont.truetype(str(ASSETS / f"{family}{style}.ttf"), size)


def text_font(text, size, bold=False):
    return font(size, bold, bool(re.search(r"[a-zA-Z]", text)))


def pill(draw, box, color, outline=None, radius=17):
    draw.rounded_rectangle(box, radius=radius, fill=color, outline=outline, width=2)


def write(draw, xy, text, size, rtl, *, bold=False, color=INK, align="r"):
    draw.text(
        xy, text, fill=color, font=text_font(text, size, bold),
        direction="rtl" if rtl else "ltr", anchor=align + "m",
    )


def centered_lines(draw, text, center, max_width, size, rtl, bold=False, color=INK):
    direction = "rtl" if rtl else "ltr"
    for candidate in range(size, 13, -2):
        chosen = text_font(text, candidate, bold)
        lines = []
        line = ""
        for word in text.split():
            extended = f"{line} {word}".strip()
            if line and draw.textlength(extended, font=chosen, direction=direction) > max_width:
                lines.append(line)
                line = word
            else:
                line = extended
        if line:
            lines.append(line)
        if len(lines) <= 2 and all(
            draw.textlength(line, font=chosen, direction=direction) <= max_width for line in lines
        ):
            break
    else:
        raise ValueError(f"Text is too long for a visual slot: {text!r}")
    cx, cy = center
    step = candidate + 8
    for index, line in enumerate(lines):
        draw.text(
            (cx, cy + (index - (len(lines) - 1) / 2) * step),
            line, fill=color, font=chosen, direction=direction, anchor="mm",
        )


def blend(start, end, fraction):
    start = start.lstrip("#")
    end = end.lstrip("#")
    return tuple(
        round(int(start[index:index + 2], 16) * (1 - fraction)
              + int(end[index:index + 2], 16) * fraction)
        for index in (0, 2, 4)
    )


def arrow(draw, start, end, color):
    x1, y = start
    x2, _ = end
    sign = 1 if x2 > x1 else -1
    draw.line([start, end], fill=color, width=4)
    draw.polygon([(x2, y), (x2 - sign * 10, y - 7), (x2 - sign * 10, y + 7)], fill=color)


def draw_cards(draw, scene, rtl, progress):
    nodes = scene["nodes"]
    count = len(nodes)
    gap = 40
    width = min(335, (1072 - gap * (count - 1)) // count)
    start = (WIDTH - (width * count + gap * (count - 1))) // 2
    quiz = scene["layout"] == "quiz"

    for index, node in enumerate(nodes):
        slot = count - 1 - index if rtl else index
        x = start + slot * (width + gap)
        strength = max(0, min(1, progress - index))
        if quiz:
            strength = 1
        top, bottom = (325, 460) if quiz else (304, 491)
        highlighted = quiz and scene["answer"] == index and progress >= count
        outline = GOLD if highlighted else OUTLINE
        if index and scene["layout"] == "flow":
            direction = -1 if rtl else 1
            edge = x + width if rtl else x
            arrow(draw, (edge - direction * (gap - 4), 396), (edge - direction * 5, 396),
                  ACCENT if strength > 0.7 else OUTLINE)
        pill(draw, (x, top, x + width, bottom), CARD, outline, radius=22)
        if not strength:
            draw.line((x + width / 2 - 22, 396, x + width / 2 + 22, 396),
                      fill=OUTLINE, width=4)
            continue
        if quiz:
            marker = ("أ", "ب", "ج", "د")[index] if rtl else chr(65 + index)
            write(draw, (x + width / 2, top + 30), marker, 22, rtl,
                  bold=True, color=GOLD if highlighted else MUTED, align="m")
        elif node.get("value"):
            write(draw, (x + width / 2, top + 65), node["value"], 46, rtl,
                  bold=True, color=blend(CARD, ACCENT, strength), align="m")
        else:
            on_x, on_y = x + width / 2, top + 60
            radius = 15 * strength
            draw.ellipse((on_x - radius, on_y - radius, on_x + radius, on_y + radius),
                         fill=blend(CARD, ACCENT, strength))
            draw.ellipse((on_x - 4, on_y - 4, on_x + 4, on_y + 4), fill=CARD)
        centered_lines(draw, node["label"], (x + width / 2, bottom - 49), width - 32, 31,
                       rtl, bold=True, color=blend(CARD, INK, strength))


def draw_graph(draw, scene, rtl, progress):
    x1, y1, x2, y2 = GRAPH
    points = scene["points"]
    min_x, max_x = points[0]["x"], points[-1]["x"]
    low = min(0, min(point["y"] for point in points))
    high = max(0, max(point["y"] for point in points))
    if high == low:
        high = low + 1
    ceiling = high + (high - low) * 0.14
    for part in range(5):
        number = low + (high - low) * part / 4
        y = y2 - (y2 - y1) * (number - low) / (ceiling - low)
        draw.line((x1, y, x2, y), fill=OUTLINE, width=1)
        write(draw, (x1 - 16, y), f"{number:.3g}", 18, False, color=MUTED)
    draw.line((x1, y1, x1, y2, x2, y2), fill=MUTED, width=2)

    def position(point):
        x = x1 + (x2 - x1) * (point["x"] - min_x) / (max_x - min_x)
        y = y2 - (y2 - y1) * (point["y"] - low) / (ceiling - low)
        return x, y

    for index, point in enumerate(points):
        px, py = position(point)
        fraction = max(0, min(1, progress - index))
        write(draw, (px, y2 + 17), f"{point['x']:.4g}", 18, False, color=MUTED, align="m")
        if not fraction:
            continue
        if index:
            prev_x, prev_y = position(points[index - 1])
            draw.line(
                (prev_x, prev_y, prev_x + (px - prev_x) * fraction, prev_y + (py - prev_y) * fraction),
                fill=ACCENT, width=6,
            )
        if fraction >= 0.95:
            draw.ellipse((px - 8, py - 8, px + 8, py + 8), fill=ACCENT)
            label_y = py - 23 if py - 23 > y1 else py + 25
            write(draw, (px, label_y), f"{point['y']:.4g}", 22, False,
                  bold=True, color=ACCENT, align="m")
    write(draw, (x1, y1 - 18), scene["y_label"], 21, rtl, align="l", color=MUTED)
    write(draw, (x2, y2 + 38), scene["x_label"], 21, rtl, color=MUTED)


def frame(lesson, scene, scene_index, cue, progress, lesson_progress):
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)
    rtl = lesson["language"] == "ar"
    edge = 1216 if rtl else 64
    align = "r" if rtl else "l"
    title = scene["title"]
    title_size = 56
    direction = "rtl" if rtl else "ltr"
    while title_size > 32 and draw.textlength(
        title, font=text_font(title, title_size, True), direction=direction
    ) > 1152:
        title_size -= 2
    if draw.textlength(title, font=text_font(title, title_size, True), direction=direction) > 1152:
        raise ValueError(f"Scene {scene_index + 1} title is too long.")
    write(draw, (edge, 54), lesson["subject"], 21, rtl, color=ACCENT, align=align, bold=True)
    write(draw, (edge, 125), title, title_size, rtl, align=align, bold=True)
    if scene.get("subtitle"):
        centered_lines(draw, scene["subtitle"], (640, 181), 1128, 23, rtl, color=MUTED)
    pill(draw, (64, 221, 1216, 600), PANEL, OUTLINE, radius=24)

    if scene["layout"] == "graph":
        draw_graph(draw, scene, rtl, progress)
    else:
        draw_cards(draw, scene, rtl, progress)

    pill(draw, (64, 617, 1216, 685), "#0c1522", radius=15)
    centered_lines(draw, cue.get("caption", cue["speech"]), (640, 650), 1104, 26, rtl)
    draw.rectangle((0, 714, WIDTH, 719), OUTLINE)
    length = int(WIDTH * lesson_progress)
    if length:
        start = WIDTH - length if rtl else 0
        draw.rectangle((start, 714, start + length - 1, 719), ACCENT)
    return image


def required_text(data, key, limit=None):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip() or (limit and len(value) > limit):
        raise ValueError(f"{key!r} must be text" + (f" of at most {limit} characters." if limit else "."))
    return value


def load_lesson(path):
    lesson = json.loads(path.read_text(encoding="utf-8"))
    if lesson.get("language") not in {"ar", "en"}:
        raise ValueError("language must be ar or en.")
    required_text(lesson, "subject", 70)
    style = lesson.setdefault("style", "pen")
    if style not in {"pen", "classic"}:
        raise ValueError("style must be pen or classic.")
    scenes = lesson["scenes"]
    if not 1 <= len(scenes) <= 30:
        raise ValueError("A lesson must contain between 1 and 30 scenes.")
    for scene in scenes:
        required_text(scene, "title", 105)
        cues = scene["cues"]
        if not 1 <= len(cues) <= 12:
            raise ValueError("A scene must have 1–12 narration cues.")
        layout = scene["layout"]
        if layout == "graph":
            required_text(scene, "x_label", 50)
            required_text(scene, "y_label", 50)
            points = scene["points"]
            if not 2 <= len(points) <= 8:
                raise ValueError("A graph must have 2–8 points.")
            xs = [point["x"] for point in points]
            if xs != sorted(set(xs)):
                raise ValueError("Graph x values must be unique and ascending.")
            for point in points:
                if not all(math.isfinite(point[key]) for key in ("x", "y")):
                    raise ValueError("Graph values must be finite.")
            count = len(points)
        elif layout in {"flow", "compare", "quiz"}:
            nodes = scene["nodes"]
            if not 1 <= len(nodes) <= 4:
                raise ValueError("Use 1–4 visual cards.")
            for node in nodes:
                required_text(node, "label", 42)
                if node.get("value"):
                    required_text(node, "value", 12)
            if layout == "quiz" and not 0 <= scene["answer"] < len(nodes):
                raise ValueError("Quiz answer must be a zero-based choice index.")
            count = len(nodes)
        elif layout == "anatomy":
            if style != "pen":
                raise ValueError("The anatomy layout needs the pen style.")
            from pen import library
            pictures = library()["pictures"]
            if scene.get("picture") not in pictures:
                raise ValueError(f"picture must be one of: {', '.join(pictures)}.")
            labels = scene.get("labels", [])
            if not 1 <= len(labels) <= 6:
                raise ValueError("An anatomy scene needs 1–6 labels.")
            for label in labels:
                required_text(label, "text", 40)
                if "point" in label:
                    if label["point"] not in pictures[scene["picture"]]["points"]:
                        raise ValueError(f"Unknown point {label['point']!r} on {scene['picture']}.")
                elif not (isinstance(label.get("at"), list) and len(label["at"]) == 2
                          and all(isinstance(v, (int, float)) and 0 <= v <= 1 for v in label["at"])):
                    raise ValueError("Each label needs a named point or \"at\": [x, y] between 0 and 1.")
            count = len(labels)
        else:
            raise ValueError(f"Unknown scene layout: {layout}.")
        last_reveal = 0
        for cue in cues:
            required_text(cue, "speech", 310)
            if "caption" in cue:
                required_text(cue, "caption", 145)
            elif len(cue["speech"]) > 145:
                raise ValueError("Add a short caption when speech exceeds 145 characters.")
            if "reveal" in cue:
                reveal = cue["reveal"]
                if not isinstance(reveal, int) or not last_reveal <= reveal <= count:
                    raise ValueError("Reveal must be a nondecreasing number from zero through the item count.")
                last_reveal = reveal
            hold = cue.get("hold", 0.3)
            if not 0 <= hold <= 10:
                raise ValueError("Caption hold must be between 0 and 10 seconds.")
    return lesson


def speech_pcm(voice, ffmpeg, cue, scratch):
    raw = scratch / "speech.wav"
    voice.speak(cue["speech"], raw)
    pcm = read_recording(ffmpeg, raw)
    signal = array("h")
    signal.frombytes(pcm)
    first = next((index for index, sample in enumerate(signal) if abs(sample) > 140), None)
    if first is None:
        raise ValueError(f"No speech detected for {cue['speech']!r}")
    last_from_end = next(index for index, sample in enumerate(reversed(signal)) if abs(sample) > 140)
    start = max(0, first - int(0.06 * RATE))
    end = min(len(signal), len(signal) - last_from_end + int(0.08 * RATE))
    padding = round(cue.get("hold", 0.3) * RATE)
    return signal[start:end].tobytes() + b"\0" * 2 * padding


def split_recording(pcm, cues):
    duration = len(pcm) / 2 / RATE
    lengths = [cue.get("seconds") for cue in cues]
    if any(value is not None for value in lengths):
        if any(value is None or not isinstance(value, (float, int)) or not 0 < value
               or not math.isfinite(value) for value in lengths):
            raise ValueError("Recording cue seconds must all be positive numbers.")
        if abs(sum(lengths) - duration) > 1:
            raise ValueError("Cue seconds must match the recording duration within one second.")
    else:
        lengths = [max(8, len(cue["speech"])) for cue in cues]
    total = sum(lengths)
    return [duration * length / total for length in lengths]


def timestamp(seconds):
    ms = round(seconds * 1000)
    hours, ms = divmod(ms, 3_600_000)
    minutes, ms = divmod(ms, 60_000)
    whole, ms = divmod(ms, 1000)
    return f"{hours:02}:{minutes:02}:{whole:02},{ms:03}"


def reading_seconds(cue):
    words = len(cue.get("caption", cue["speech"]).split())
    return max(2.2, words * 0.42 + 0.8) + cue.get("hold", 0.3)


def render(lesson, output, recording, speed, silent=False):
    if not features.check_feature("raqm"):
        raise RuntimeError("This renderer needs a Pillow build with libraqm for Arabic shaping.")
    ffmpeg = find_ffmpeg()
    with TemporaryDirectory(prefix="lecture-") as directory:
        scratch = Path(directory)
        cues = [cue for scene in lesson["scenes"] for cue in scene["cues"]]
        if silent:
            durations = [reading_seconds(cue) for cue in cues]
            pcm = b"\0" * 2 * round(sum(durations) * RATE)
        elif recording:
            pcm = read_recording(ffmpeg, recording)
            if not pcm:
                raise ValueError("The voice recording contains no audio.")
            durations = split_recording(pcm, cues)
        else:
            voice = Voice(lesson["language"], speed)
            clips = [speech_pcm(voice, ffmpeg, cue, scratch) for cue in cues]
            durations = [len(clip) / 2 / RATE for clip in clips]
            pcm = b"".join(clips)
        total = sum(durations)
        if not 0 < total <= 900:
            raise ValueError("A video must be between 0 and 15 minutes.")
        audio = scratch / "narration.wav"
        with wave.open(str(audio), "wb") as stream:
            stream.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
            stream.writeframes(pcm)

        if lesson["style"] == "pen":
            import pen
            cue_times, timing, clock = [], [], 0.0
            for scene in lesson["scenes"]:
                spans = []
                for _ in scene["cues"]:
                    spans.append((clock, clock + durations[len(cue_times)]))
                    cue_times.append(spans[-1])
                    clock = spans[-1][1]
                timing.append(spans)
            output.parent.mkdir(parents=True, exist_ok=True)
            partial = scratch / "complete.mp4"
            pen.render(lesson, cue_times, timing, total, None if silent else audio, partial, ffmpeg)
            shutil.move(str(partial), output)
            output.with_suffix(".srt").write_text("".join(
                f"{i}\n{timestamp(a)} --> {timestamp(b)}\n{cue.get('caption', cue['speech'])}\n\n"
                for i, ((a, b), cue) in enumerate(zip(cue_times, cues), 1)), encoding="utf-8")
            print(f"{output} | {total:.1f} s | {len(cues)} captions | {pen.W}x{pen.H} | pen look"
                  + (" | silent" if silent else ""))
            return

        index, clock, frame_count = 0, 0.0, 0
        credits, caption_blocks = [], []
        for scene_index, scene in enumerate(lesson["scenes"]):
            previous = 0
            count = len(scene.get("nodes", scene.get("points", [])))
            for cue_index, cue in enumerate(scene["cues"]):
                duration = durations[index]
                index += 1
                if scene["layout"] == "quiz":
                    default = count if cue_index == len(scene["cues"]) - 1 else 0
                else:
                    default = math.ceil(count * (cue_index + 1) / len(scene["cues"]))
                target = cue.get("reveal", max(default, previous))
                steps = min(10, max(1, int(duration * FPS / 3))) if target != previous else 0
                step_duration = 3 / FPS
                frames = [(previous + (target - previous) * (step / steps), step_duration)
                          for step in range(steps)]
                frames.append((target, duration - steps * step_duration))
                for reveal, frame_duration in frames:
                    if frame_duration <= 0.000001:
                        continue
                    filename = f"frame-{frame_count:05}.png"
                    shot = frame(lesson, scene, scene_index, cue, reveal, clock / total)
                    shot.save(scratch / filename, compress_level=2)
                    credits.append(f"file {filename}\nduration {frame_duration:.9f}\n")
                    frame_count += 1
                    clock += frame_duration
                caption_blocks.append(
                    f"{index}\n{timestamp(clock - duration)} --> {timestamp(clock)}\n"
                    f"{cue.get('caption', cue['speech'])}\n"
                )
                previous = target
        credits.append(f"file frame-{frame_count - 1:05}.png\n")
        manifest = scratch / "frames.txt"
        manifest.write_text("".join(credits), encoding="utf-8")
        output.parent.mkdir(parents=True, exist_ok=True)
        partial = scratch / "complete.mp4"
        subprocess.run([
            ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-f", "concat",
            "-safe", "1", "-i", str(manifest), "-i", str(audio), "-vf", f"fps={FPS}",
            "-t", f"{total:.6f}", "-c:v", "libx264", "-crf", "21", "-preset", "fast",
            "-pix_fmt", "yuv420p", "-threads", "2",
            "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(partial),
        ], check=True)
        shutil.move(str(partial), output)
        output.with_suffix(".srt").write_text("\n".join(caption_blocks), encoding="utf-8")
        print(f"{output} | {total:.1f} s | {len(cues)} captions | {WIDTH}x{HEIGHT}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lesson", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--voiceover", type=Path)
    parser.add_argument("--speed", type=int, default=150, help="Synthetic speech rate.")
    parser.add_argument("--silent", action="store_true",
                        help="No narration: each caption stays on screen long enough to read.")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".mp4":
        parser.error("The output must end in .mp4.")
    try:
        if args.silent and args.voiceover:
            parser.error("Use --silent or --voiceover, not both.")
        render(load_lesson(args.lesson), args.output, args.voiceover, args.speed, args.silent)
    except (RuntimeError, ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Rendering failed: {error}\n")


if __name__ == "__main__":
    main()
