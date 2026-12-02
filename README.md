# SymComps

An interactive web app for exploring the **symmetrical components** of a three-phase voltage set.

**▶ Live app: https://rbbass.github.io/SymComps/**

The app has three tabs:

- **Sweep animation:** watch the sequence components change as the phase voltages move from a balanced set to an unbalanced one.
- **Phase → Sequence:** enter V<sub>a</sub>, V<sub>b</sub>, V<sub>c</sub> and get the sequence components V<sub>a0</sub>, V<sub>a1</sub>, V<sub>a2</sub>.
- **Sequence → Phase:** enter V<sub>a0</sub>, V<sub>a1</sub>, V<sub>a2</sub> and get the phase voltages V<sub>a</sub>, V<sub>b</sub>, V<sub>c</sub>.

All values are entered and shown in polar form, `|V| ∠ θ°` (RMS magnitude, angle in degrees). Each tab draws its phase voltages and sequence phasors on a polar plot.

## Sweep animation

1. Enter the **final** phase voltages. The defaults are 481∠30°, 190∠245°, 120∠105°.
2. Press **Run**. The voltages sweep over 15 s from the fixed start set, a balanced 480 V ABC set (480∠0°, 480∠240°, 480∠120°).
3. Use **Pause** to stop and resume, or drag the **Progress** slider to any point in the sweep.

Two tables under the inputs show the phase-a sequence components and the phase voltages at the current point.

## Phase → Sequence and Sequence → Phase

These two tabs are calculators. Enter the three phasors of one vector, and the other vector is calculated immediately:

- **Phase → Sequence:** **V**<sub>012</sub> = **A**<sup>−1</sup> **V**<sub>abc</sub>
- **Sequence → Phase:** **V**<sub>abc</sub> = **A** **V**<sub>012</sub>

The results and the plot update as you type. Both tabs show an **Equations** panel with the transformation matrix **A** and both equations, and they highlight the equation the current tab uses.

Each tab has its own link, so you can link straight to a calculator:

- https://rbbass.github.io/SymComps/#abc-to-012
- https://rbbass.github.io/SymComps/#012-to-abc

### System phase rotation

Both calculators have an **ABC / ACB** selector for the system's phase rotation. The positive sequence turns the same way as the system:

| Rotation | Positive sequence | Balanced example |
|---|---|---|
| ABC | V<sub>b</sub> lags V<sub>a</sub> by 120° | 480∠0°, 480∠240°, 480∠120° |
| ACB | V<sub>b</sub> leads V<sub>a</sub> by 120° | 480∠0°, 480∠120°, 480∠240° |

A balanced set entered with the other rotation comes out as pure negative sequence. Switching the rotation swaps a and a² in **A** and **A**<sup>−1</sup>, and the Equations panel updates to match. The setting is shared by both calculators. The sweep animation always uses ABC.

## Reading the plots

| Line style | Phasors |
|---|---|
| Solid, ◆ marker | V<sub>a</sub>, V<sub>b</sub>, V<sub>c</sub> |
| Green solid, ○ marker | V<sub>0</sub>, zero sequence (identical for all phases) |
| Dotted, + marker | V<sub>1</sub>, positive sequence |
| Dash-dot, ★ marker | V<sub>2</sub>, negative sequence |

Colour shows the phase: **black** = a, **red** = b, **blue** = c. The plot scale adjusts to fit the largest phasor.

All tables show values to three significant digits.

## The math

The operator a = 1∠120° = −½ + j√3⁄2. For ABC rotation:

```
    [1  1   1 ]               [1  1   1 ]
A = [1  a²  a ]   A⁻¹ = 1/3 · [1  a   a²]
    [1  a   a²]               [1  a²  a ]
```

so the phase-a sequence components are

```
V0 = (Va +    Vb +    Vc) / 3
V1 = (Va + a  Vb + a² Vc) / 3
V2 = (Va + a² Vb + a  Vc) / 3
```

The b- and c-phase components are rotations of these: V1b = a²V1, V1c = aV1, V2b = aV2, V2c = a²V2. V0 is the same for all three phases. For ACB rotation, swap a and a² everywhere above.

## Files

| File | Description |
|---|---|
| `index.html` | The web app: a single HTML/JavaScript page served by GitHub Pages. Its only external resource is [MathJax](https://www.mathjax.org/), loaded from a CDN to display the equations. |
| `symcomps.py` | Python version of the sweep animation, using NumPy and Matplotlib. |

### Running locally

- **Web app:** open `index.html` in a browser. The equations need an internet connection for MathJax; everything else works offline.
- **Python:** `pip install numpy matplotlib`, then `python symcomps.py`. Start and final values are constants at the top of the file.
