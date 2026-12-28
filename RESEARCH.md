# Research record

## 28 December 2026

[Problem 295](https://erdosproblemaday.com/problem/295) asks whether the minimum Egyptian fraction length with distinct denominators at least $N$ exceeds $(e-1)N$ by a quantity tending to infinity. The [paper](sieve295.pdf) proves an exceptional-set bound at the third admissible length and a height restriction for every fixed excess. These allow isolated exceptions.

### Prior work and choice of target

[Branch and Codex](https://github.com/oakplank/mathematics/blob/2ac71b59ffddd11fa4a8f5f0aeefa2cf9b39be32/erdos/295/typical-excess.md) treat small logarithmic excess with an exceptional exponent arbitrarily close to 1/2 from above. [Davis and Codex](https://itsdavis.com/solved-conjectures/results/erdos-295-unit-fraction-length/short-intervals/) use primes wider than a band of edits for the first two lengths. Their exponent threshold is about 0.451416. The [December 20 paper of Soriano and Codex](https://github.com/juankysoriano/erdos-295-crossing/tree/669c60fac9e1e7bfc6d9dd7a38411740debeae72) gives an eventual exclusion of those lengths. This changed the target of the present work to the third length. It also supplied the perturbation argument used in Section 5.

### What worked and what failed

1. Comparing the top and bottom intervals in the unedited harmonic sums loses too much to the possible omissions. The lower bound needs primes surviving the full signed difference. We use the edited-core mechanism of Davis and Codex and change its prime-factor input.
2. Summing individual discrepancy errors loses too much in the sieve. Theorems 1 and 3 of Robert and Sargos allow averaging over the moduli. The first range of primes can then be treated by a convolution identity of order three.
3. Even with that step, the unsupplemented upper sieve gives a coefficient above one at exponent 3/7. Subtracting composites whose smaller prime factor lies in the bilinear range brings it below one. It is important to take the common factor involving the Selberg normalizer before bounding that factor. The midpoint certificate and geometric remainder for the logarithm replace exploratory quadrature.
4. Two independent adversarial readings of the preliminary sieve examined the Fourier reduction, multiplicities, heights and certificate. A further reading targeted the third length. A separate reading of the paper covered both theorems, including the grouping by logarithmic height. We incorporated explicit treatments of the convexity, off-band prime exclusions, the endpoint least common multiple, three large terms and the cases of zero or one large term. These are AI reviews. The main argument cites the exact external estimates and was checked against the statements of the original sources. The references are listed in the paper.

### Next question

At length $h(N)+3$, three terms above $N^2$ can remain. Two have exponentially large denominators. After their sums agree between nearby starts, the remaining difference can still contain a third reciprocal of intermediate height. A way to control that third denominator, or a pointwise lower bound on the distance of an edited harmonic block from one, would go beyond the present argument.
