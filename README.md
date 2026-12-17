<p align="center">
  <img width="100%" src="examples/cover.svg" alt="AESTHETIC-SCIENCE. Impress the eye. Inform the mind.">
</p>

# AESTHETIC-SCIENCE

An agent skill for scientific figures, reports and interactive data stories. It helps an agent develop a visual point of view, choose the right comparison and check what the reader can actually infer.

**Impress** means giving the reader a reason to stop. **Inform** means they can recover the result, the comparison and the exception. A memorable design should help them do both.

[Download the skill](https://github.com/nagisanzenin/AESTHETIC-SCIENCE/releases/latest/download/aesthetic-science.zip) · [Offline gallery](https://github.com/nagisanzenin/AESTHETIC-SCIENCE/releases/latest/download/gallery.html) · [Research](skills/aesthetic-science/references/evidence.md) · [Nghiên cứu tiếng Việt](docs/NGHIEN-CUU.md)

## Try it

Extract the release ZIP into your agent's skills directory. Keep the entire `aesthetic-science/` folder together. If an older copy exists, review local changes before replacing it.

| Host | Project location | Example invocation |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/aesthetic-science/SKILL.md` | `$aesthetic-science` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/aesthetic-science/SKILL.md` | `/aesthetic-science` |
| Other [Agent Skills](https://agentskills.io/specification) hosts | Copy [the skill folder](skills/aesthetic-science) to the host's discovery path | Use the host's skill selector |
| Plain coding agents with file access | Keep the checkout available | Ask the agent to read [SKILL.md](skills/aesthetic-science/SKILL.md) and follow the relevant references |

> Use $aesthetic-science to turn these results into a one-page report. I like the precision of a field guide and the drama of a night sky. Keep all failed runs visible. Give me a figure I can edit and a caption that explains what the interval means.

Instructions work without Python. The optional SVG renderer uses Python 3.9+ and the standard library. The skill guides the host's native chart, document and design tools. Actual rendering capabilities depend on the agent.

## Taste in practice

One museum. Six rooms. Five complete pairs. The same synthetic pilot can open with a question or with the result.

<p align="center">
  <img width="48%" src="examples/museum/simple.svg" alt="Question-led version of the museum acoustics study.">
  <img width="48%" src="examples/museum/plate.svg" alt="Result-led version. Mean reverberation time fell 27% across five paired rooms. The foyer increased and the lab has no second reading.">
</p>

The narrow strips evoke the rhythm of sound. Their endpoints carry the measurements. One room moved the other way. The lab is still visible even though it lacks a second reading. Without a target for each room, a shorter time alone cannot establish that acoustics improved.

[Raw observations](examples/museum/rooms.csv) · [Editable plate](examples/museum/plate.py) · [Caption and text equivalent](examples/museum/caption.txt)

## Scientific precision

<img src="examples/benchmark/carbon.svg" width="100%" alt="Cost ratios relative to no skill across 16 tasks per model. Opus 0.816, Neon 0.766, Hydrogen 0.707, DeepSeek 0.696 and Astra 0.580.">

These estimates use public [nonhuman results](https://github.com/nagisanzenin/nonhuman/tree/43fb948fbbb9a449f6598d328d3185e50421a7e7/results). Each point divides total weighted token cost with the skill by total cost without it. The intervals resample matched tasks. They cannot tell us how much another run of the same task would vary.

[Values and intervals](examples/benchmark/cost.json) · [Recompute from a pinned source](examples/benchmark/extract.py)

## Let the subject shape the design

<img src="examples/signal/beats.svg" width="100%" alt="The signal envelope touches zero at 0.25 and 0.75 seconds. Peaks occur every half second.">

The waveform is an analytic example. The average of two equal-amplitude sine waves at 20 and 22 Hz is $\sin(42\pi t)\cos(2\pi t)$. The dashed bounds come from the absolute value of the second factor. The cover uses a separate decorative line study. Both are [drawn in code](examples/art.py).

## Change the visual language

The [offline gallery](https://github.com/nagisanzenin/AESTHETIC-SCIENCE/releases/latest/download/gallery.html) lets you compare the museum layouts, try ten visual directions on two datasets, download editable SVGs and draft a brief from your choices. Download the HTML and open it in a browser. It works locally without a server.

The [taste guide](skills/aesthetic-science/references/taste.md) covers how to learn from specific preferences. [Art direction](skills/aesthetic-science/references/directions.md) explores composition, typography and color. [Scientific decisions](skills/aesthetic-science/references/science.md) covers distributions, intervals, time series, maps, networks and diagrams. [Delivery](skills/aesthetic-science/references/delivery.md) covers reports, accessibility and interaction.

### Reproduce the examples

Run from the repository root. The helper draws paired observations and point intervals. For other forms use the host's native tools. See the [input format and limitations](skills/aesthetic-science/references/tools.md).

```bash
python3 skills/aesthetic-science/scripts/figure.py examples/paired.json --theme folio -o example.svg
python3 skills/aesthetic-science/scripts/figure.py examples/benchmark/cost.json --theme iris --compact -o phone.svg
python3 skills/aesthetic-science/scripts/figure.py --check-themes
python3 examples/gallery.py
python3 -m unittest discover -s tests -v
```

To recompute the benchmark JSON, pass a local clone of nonhuman containing commit `43fb948` to `python3 examples/benchmark/extract.py /path/to/nonhuman`. To rebuild the museum study, run `python3 plate.py` and `python3 plate.py --simple` inside `examples/museum`.

## How to judge the results

Use separate checks for appeal, understanding and evidence. The [evaluation protocol](docs/EVALUATION.md) includes practical prompts, expected scientific invariants and limits of the current tests. The [research notes](skills/aesthetic-science/references/evidence.md) distinguish empirical findings, standards and design hypotheses.

[MIT license](LICENSE)
