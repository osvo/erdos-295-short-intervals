# The third admissible length in short Egyptian fractions

Juan Camilo Osorio Oviedo · 28 December 2026 · Preprint for review

[Read the paper](sieve295.pdf) · [LaTeX source](sieve295.tex) · [Problem 295](https://erdosproblemaday.com/problem/295) · [Research record](RESEARCH.md)

For each positive integer $N$, let $k(N)$ be the minimum number of distinct integers at least $N$ whose reciprocals sum to one. Let $h(N)$ be the number of terms needed for the consecutive reciprocal sum starting at $N$ to reach or pass one.

**Theorem 1.** The number of starts $N$ up to $X$ admitting any of the first three possible lengths satisfies

$$
\#\{N\le X:k(N)\le h(N)+2\}\ll X^{3/7}.
$$

The denominators have no upper bound. This is partial progress. Whether $k(N)-(e-1)N$ tends to infinity along all starts is still open here.

## How the proof works

- Proposition 2 finds large prime factors in a positive proportion of every interval of length $X^{3/7}$ at scale $X$. It combines [Robert and Sargos](https://doi.org/10.1515/CRELLE.2006.012) with a variable Selberg sieve level and a deduction for composites.
- Proposition 4 applies this estimate to the separation argument of [Davis and Codex](https://itsdavis.com/solved-conjectures/results/erdos-295-unit-fraction-length/short-intervals/).
- Lemma 5 uses [Soriano and Codex's perturbation argument](https://github.com/juankysoriano/erdos-295-crossing/blob/669c60fac9e1e7bfc6d9dd7a38411740debeae72/paper/crossing.pdf) with [Yuan and Gao's linear form, displays (2) and (3)](https://github.com/AOZHIER/erdos-288-log-bounds/blob/2af1d229dc9353fd72b760e8e4c71d72b485d28a/manuscript/singleton-linear-form.md). These recent preprints are cited inputs. Soriano and Codex previously excluded the first two lengths for sufficiently large starts. Our bound includes the third.
- Theorem 6 gives a necessary range for an intermediate denominator at any fixed excess, outside a quantified exceptional set.

## Reproduction

Run from the repository root using Python 3.9 or later with assertions enabled. Neither program needs third-party packages.

```sh
python check_constant.py
python finite_checks.py
```

The first program certifies an upper bound of $999957107/10^9<1$ for the analytic coefficient by rational arithmetic. Section 3.4 justifies the two midpoint estimates. The second program runs finite stress tests, including 4,696,500 cases of the composite subtraction. [Expected output](checks.txt) is provided. The finite tests do not prove any asymptotic bound.

To rebuild the manuscript with a full TeX Live installation, run `latexmk -pdf -interaction=nonstopmode -halt-on-error sieve295.tex`.

## Contributions

Juan Camilo Osorio Oviedo commissioned this investigation and authorized submission. OpenAI Codex (GPT-6) developed the mathematical work, manuscript and programs. Separate AI agents performed adversarial reviews. No human peer review, human verification by the named submitter or formal proof-assistant verification is claimed.
