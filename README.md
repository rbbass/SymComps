# SymComps

An animated visualization of the **symmetrical components** of a three-phase voltage set.

**▶ Live app: https://rbbass.github.io/SymComps/**

The phase voltages V<sub>a</sub>, V<sub>b</sub>, V<sub>c</sub> sweep smoothly from a balanced set to an unbalanced set you choose. As they move, the zero-, positive- and negative-sequence phasors are recomputed and drawn on a polar plot, so you can watch how an imbalance shows up as V<sub>0</sub> and V<sub>2</sub>.

## Using the web app

1. Enter the **final** phase voltages in polar form, `|V| ∠ θ°` (RMS magnitude and angle in degrees). The defaults are 481∠30°, 190∠245°, 120∠105°.
2. Press **Run**. The voltages sweep over 15 s from the fixed start set, a balanced 480 V ABC set (480∠0°, 480∠240°, 480∠120°).
3. Use **Pause** to stop and resume, or drag the **Progress** slider to any point in the sweep.

The table under the inputs shows the phase-a sequence components (V<sub>0</sub>, V<sub>1</sub>, V<sub>2</sub>) at the current point.

### Reading the plot

| Line style | Phasors |
|---|---|
| Solid, ◆ marker | V<sub>a</sub>, V<sub>b</sub>, V<sub>c</sub> |
| Green solid, ○ marker | V<sub>0</sub>, zero sequence (identical for all phases) |
| Dotted, + marker | V<sub>1</sub>, positive sequence |
| Dash-dot, ★ marker | V<sub>2</sub>, negative sequence |

Colour shows the phase: **black** = a, **red** = b, **blue** = c.

## The math

With the operator a = 1∠120°, the phase-a sequence components are

```
V0 = (Va +    Vb +    Vc) / 3
V1 = (Va + a  Vb + a² Vc) / 3
V2 = (Va + a² Vb + a  Vc) / 3
```

The b- and c-phase components are rotations of these: V1b = a²V1, V1c = aV1, V2b = aV2, V2c = a²V2, and V0 is the same for all three phases.

## Files

| File | Description |
|---|---|
| `index.html` | The web app. A single self-contained page (HTML/JavaScript, no dependencies) served by GitHub Pages. |
| `symcomps.py` | Python version using NumPy and Matplotlib. |

### Running locally

- **Web app:** open `index.html` in a browser.
- **Python:** `pip install numpy matplotlib`, then `python symcomps.py`. Start and final values are constants at the top of the file.