# Least starting bounds for √3 in Archimedes' circle measurement

Research note, 16 December 2026 · [PDF](archimedes-sqrt3-bounds.pdf) · [LaTeX source](archimedes-sqrt3-bounds.tex)

DOI: [10.5281/zenodo.25310048](https://doi.org/10.5281/zenodo.25310048)

**Draft. The arguments have not been peer reviewed.**

## Credit

The calculation is Archimedes' *Measurement of a Circle*, Proposition 3, as given by T. L. Heath (*The Works of Archimedes*, 1897, and *A History of Greek Mathematics*, vol. II, 1921). This note builds on that record and asks a modern question about it. It says nothing about how Archimedes actually found his numbers.

## The question in plain words

Archimedes proved 223/71 < π < 22/7 by walking around polygons with 6, 12, 24, 48 and 96 sides. He started from two fractions close to √3:

265/153 < √3 < 1351/780

At each doubling he had to take a square root, and he rounded each one to a convenient fraction. Could he have started with smaller, simpler fractions and still reached the same result?

![Polygons inside and outside the circle, and the bounds for π they give](figures/fig1_polygons.png)

## What was found

- **Outer polygon (upper bound 22/7).** If the scale is kept and each square root is rounded down in eighths, 153 is the smallest starting denominator that still reaches π < 22/7, and the three additions Archimedes made are forced. If square roots may be rounded with denominators up to 15, the smaller 168/97 works.
- **Inner polygon (lower bound 223/71).** If each square root is rounded up with denominators up to 8 and then 32, and each of the first two denominators must go down, the smallest chain is exactly the recorded 1351/780 → 1823/240 → 1007/66.
- **One rule changed.** Allowing ninths in the first step lowers the start to 362/209, which rejoins Archimedes' calculation at 1007/66, because 362² − 3·209² = 1. Allowing 33 in the second step gives 657.

![Archimedes' chain and the shorter chain from 362/209 meeting at 1007/66](figures/fig2_chains.png)

### How the argument runs

```mermaid
flowchart LR
  A["start p/q near √3"] --> B["double the polygon three times:<br/>z → z + √(1 + z²), rounding each root"]
  B --> C{"does the 96-gon give<br/>223/71 < π < 22/7?"}
  C -->|"test every p/q up to the<br/>historical denominator"| D["the least start<br/>under each rounding rule"]
```

## Files

| Path | Contents |
|---|---|
| `archimedes-sqrt3-bounds.pdf` / `.tex` | the note |
| `figures/` | the two figures and `make_figures.py` |
| `scripts/verify_archimedes.py` | exact enumeration with integer square roots, output in `archimedes_checks.txt` |
| `scripts/Archimedes.md` | longer write-up with sources |
| `scripts/independent/archimedes_check.py` | separate check written from the statements, with output |
| `CHANGES.md` | changes from the first draft |

## Running the checks

Python 3.10 or later, standard library only.

```
cd scripts && python3 verify_archimedes.py
python3 independent/archimedes_check.py
```

## Cite

Nicholas Perry, *Least starting bounds for √3 in Archimedes' circle measurement*, research note, Zenodo, 2026. doi:[10.5281/zenodo.25310048](https://doi.org/10.5281/zenodo.25310048)
