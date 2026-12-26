# Maximal eigenvalues of flat two-tori

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25664857.svg)](https://doi.org/10.5281/zenodo.25664857)

**bigjokker · Version 1.0.0 · 26 December 2026**

This edition contains two articles. Each has its own complete proofs, and neither depends on the other.

- **[Maximal eigenvalues of flat two-tori](paper.pdf)** (8 pages; source [paper.tex](paper.tex)): the largest value of every eigenvalue among flat two-tori, the shapes near it, a sharp stability bound and the upper tail.
- **[Local maxima of eigenvalues on flat two-tori](local.pdf)** (15 pages; source [local.tex](local.tex)): the second highest local maximum wherever it exists, every local maximum above a sharp linear threshold, and a finite enumeration for any index.

[Verification](VERIFY.md) · [Background](SOURCES.md) · [Citation](CITATION.cff) · [Licenses](LICENSE.md)

Both articles count every **positive** Laplace eigenvalue with multiplicity and work up to isometry and scaling, reflections included. Pair index $k$ refers to positions $2k-1$ and $2k$, which always carry the same eigenvalue. The eigenvalue times the area is divided by $4\pi^2$.

## A shape for every index

Take the list of **positive** Laplace eigenvalues of a flat two-dimensional torus of area one, counting repetitions. Choose any position. Which shape makes that entry largest?

Positions $2k-1$ and $2k$ have the same answer. Start with a horizontal unit vector. Place the endpoint of the second vector halfway across, at height $\sqrt{k^2-1/4}$. Rescale the parallelogram to area one and identify opposite sides. The largest possible eigenvalue at either position is

$$\frac{4\pi^2 k^2}{\sqrt{k^2-1/4}}.$$

The [paper](paper.pdf) proves this for every $k$, with uniqueness up to isometry. Kao, Lai and Osting obtained the same value on the reduced shapes $\alpha+iB$ with $\alpha^2+B^2\ge(k-1)^2$, a restriction that is automatic for $k=1,2$ ([Proposition 3.3](https://numdam.org/item/10.1051/cocv/2016008.pdf#page=12)), and their [Remark 3.5](https://numdam.org/item/10.1051/cocv/2016008.pdf#page=14) asks about removing it. The paper gives a direct proof over all flat two-tori. All arguments concern Euclidean tori with flat metrics; nothing here concerns other Riemannian metrics. [SOURCES.md](SOURCES.md) gives the literature and the conventions.

![At k equal to three there are four nonzero points strictly inside a circle of radius three and six on it. The right panel plots shapes meeting the threshold and the sharp distance witness.](shapes.svg)

The diagram is the separate file [shapes.svg](shapes.svg) in the same folder as this README (archive path `maximal-eigenvalues-flat-two-tori-1.0.0/shapes.svg`). Open it in a web browser or an image viewer; it is not embedded in the PDF. The left panel counts vectors in the frequency lattice of the maximizing torus for $k=3$. The right panel uses the shape coordinates $\alpha$ and $B$ of the paper and shows the region where $\Lambda_3\ge3.012$. Its vertical scale is enlarged. The two pictures use different units.

## What the proof adds

- [Page 2](paper.pdf#page=2) counts points in an open disk one row at a time. The count is strict even if a row ends at two lattice points.
- [Page 3](paper.pdf#page=3) turns the count into the maximum, with the sixfold tie included.
- [Pages 4–5](paper.pdf#page=4) describe every shape above a specified high threshold and give the greatest possible hyperbolic distance from the maximizer.
- [Page 6](paper.pdf#page=6) computes how often these thresholds are reached under the invariant probability measure on shapes.

One consequence is that a single shape can satisfy $\lambda_{2k}\,\mathrm{area}/(4\pi^2)\ge k$ for at most one positive integer $k$.

**Example by hand.** At $k=3$ the maximizing shape has, inside the circle of radius three, two nonzero horizontal pairs, and on the circle three pairs; they give positions five through ten ([VERIFY.md](VERIFY.md), item 3 for the article).

## Local maxima

The companion article asks which shapes are **local** maxima of a given eigenvalue. At the ninth and tenth positive eigenvalues ($k=5$), a rectangle and a rhombus are tied for the second highest local maximum. One has six frequencies at the chosen eigenvalue, the other eight. [Page 12](local.pdf#page=12) shows the two configurations.

- [Theorem 1](local.pdf#page=1) determines the second highest local maximum at every index where one exists, with all maximizing shapes. The tie in the picture is the only tie for second place.
- [Theorem 2](local.pdf#page=2) lists all local maxima above $(\sqrt3-1)(k+1)$. They come from a simple integer formula and one extra hexagonal case at $k=10$. A sequence approaches the threshold from below.
- [The angle test](local.pdf#page=4) applies at any position within a multiple eigenvalue. [The enumeration](local.pdf#page=13) gives every local maximum for a requested index range using integer and rational arithmetic.

**Example by hand.** In the reduced basis $(1,0),(\alpha,B)$ the rectangle $(\alpha,B)=(0,\sqrt{15})$ is drawn at radius 4 and the rhombus $(1/4,\sqrt{15}/4)$ at radius 2. Each disk contains four interior pairs. The rectangle has three boundary pairs and the rhombus four, so the eigenvalue has multiplicity six and eight. Squared radius divided by $B$ gives $16/\sqrt{15}$ in both cases ([VERIFY.md](VERIFY.md), item 1 for the companion).

## Read or test

All proofs in both articles can be checked with pencil and paper. For exact checks use Python 3.10 or later in the extracted folder. Only the standard library is used, and no network is needed.

```text
python -I -B verify.py
python -I -B check.py
python -I -B maxima.py 5 --list
```

The first command checks the file manifest and runs the checks of both articles. The second is the sample check of the first article. The third lists every local maximum for pair indices 1 through 5; the final block has four shapes at three distinct values. [Verification](VERIFY.md) explains the scope of the checks, the expected output and how to reproduce the diagram and both PDFs.

AI systems assisted with the research, calculations, writing and internal review. This edition had internal AI-assisted review only and has no independent human referee report; independent human review would be welcome. The programs are under the MIT License; the papers, sources, diagram, guides and metadata are under CC BY 4.0 ([LICENSE.md](LICENSE.md)).
