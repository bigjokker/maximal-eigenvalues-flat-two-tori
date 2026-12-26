# How to check the results

This edition has two articles: [paper.pdf](paper.pdf), *Maximal eigenvalues of flat two-tori*, and [local.pdf](local.pdf), *Local maxima of eigenvalues on flat two-tori*. Their proofs are on the page and do not depend on each other or on the programs. The programs below check examples, the finite tables of the proofs and the enumeration in exact arithmetic.

Extract the archive, open a terminal in the extracted folder and use Python 3.10 or later. Replace `python` with `python3` or `py -3` if needed. Only the standard library is used. No network, solver, TeX installation or data file is needed for the checks, and they write no files.

## One command for both articles

```text
python -I -B verify.py
```

Expected output

```text
File digests match: 18
Maximal eigenvalues of flat two-tori (paper.pdf):
Maximizers with three pairs on the circle: 120
Sharp rational distance checks: 160
Reduced shapes checked through pair 20: 6263
Shapes meeting a threshold: 291
All checks passed.
Diagram matches.
Local maxima of eigenvalues on flat two-tori (local.pdf):
Concavity endpoints and induction bounds passed
Two intervals, 27 residues and the exception passed
Threshold, exceptional value and first 12 Pell examples passed
Twelve printed rows and all maxima through pair index 40 passed
Local maxima counted by index and shape: 1431
Both articles: all checks passed.
```

Run it with no arguments, from any directory. It first checks the exact list and digests in [SHA256SUMS](SHA256SUMS): a changed or missing file, or a missing or extra entry, is an error. Then it runs `check.py` and compares `shapes.svg` with a fresh output of `diagram.py`. Finally it runs `arithmetic.py`, reads the printed table of `local.tex` and compares it with `maxima.py`, and rechecks every local maximum through pair index 40 by direct vector counts. Any failure stops the command with an error message and a nonzero exit status. It does not look for extra files, does not check the wording of the guides or the papers, and does not rebuild the PDFs.

## Maximal eigenvalues of flat two-tori (paper.pdf)

### By hand

1. On page 2 take the open interval $(0,4)$. It contains three integers. This is why a row of length $\ell$ supplies at least $\ell-1$ points, with no rounding up at an endpoint. The claim $G_m(t)>2m/\sqrt3$ is made for $m+\tfrac14\le t<m+\tfrac54$; the step from $t$ to $t-1$ lowers $m$ by one. For the induction subtract the radicands at $(t,j)$ and $(t-1,j-1)$ to get $2(t-j)$. Check the two endpoints of the base interval $[5/4,9/4]$ before applying concavity.
2. On page 3 the disk radius is the distance of pair $k$. There can be at most $k-1$ sign pairs in the open disk. If two independent directions occur there, the covolume bound excludes optimality. Otherwise the reduced second vector has length at least one after normalization: if the shortest vector is inside, the second vector lies off the line of interior vectors; if not, reduction gives it.
3. At $k=3$ the maximizing squared form is $i^2+ij+9j^2$. Inside radius three there are two nonzero horizontal pairs. On its boundary there are three pairs, with representatives $(3,0),(0,1),(-1,1)$ in basis coordinates. These give entries five through ten.
4. On page 5 compare the two endpoints before passing to the quotient. At $L=k$ the farther endpoint is $ik$. At the top threshold both endpoints are the same shape. For the last step an image with $q\ge2$ is at vertical distance at least $\log(2B/M)$ from a point $\alpha+iB$ of the region, which exceeds the bound at every point of the region.
5. For the limit on page 6, integrate $\alpha^2-s/4$ from $\sqrt{s}/2$ to $1/2$ and divide by the integral for $s=0$.

### Exact sample checks

```text
python -I -B check.py
```

Expected output

```text
Maximizers with three pairs on the circle: 120
Sharp rational distance checks: 160
Reduced shapes checked through pair 20: 6263
Shapes meeting a threshold: 291
All checks passed.
```

The program enumerates all integer pairs inside explicit closed disks and then checks the strict counts separately. The grid uses twenty-fourths of a unit through height 21, clipped to the reduced domain. Each nonhorizontal pair is represented by its positive second coordinate. It checks both threshold inequalities against the direct list, including every equality on the grid. The distance checks compare squared expressions after checking their signs. A second set of rational examples attains the sharp distance bound on its boundary circle. These finite tests illustrate the proofs. The theorems for arbitrary real shapes do not depend on the grid.

### Reproduce the figure and paper

```text
python -I -B diagram.py my-figure.svg
tectonic paper.tex
```

Use a fresh file name for the diagram. Omit the file name to print the SVG to standard output. Coordinates in the picture are rounded only for display. The PDF is included for readers without TeX. The edition PDF was rebuilt byte for byte from `paper.tex` with Tectonic 0.17.0 on Linux, letter paper and the fixed source date `SOURCE_DATE_EPOCH=1798243200` (26 December 2026, 00:00 UTC). Other TeX versions give an equivalent PDF with different bytes. A fresh TeX installation may need to obtain its standard packages. The numerical check runs offline.

## Local maxima of eigenvalues on flat two-tori (local.pdf)

### By hand

1. On page 12, in the reduced basis $(1,0),(\alpha,B)$, the rectangle $(0,\sqrt{15})$ is drawn at radius 4 and the rhombus $(1/4,\sqrt{15}/4)$ at radius 2. For the rectangle the interior pairs are $(1,0),(2,0),(3,0)$ and $(0,\sqrt{15})$, and the boundary pairs are $(4,0)$ and $(\pm1,\sqrt{15})$. For the rhombus the interior pairs are $(1,0)$ and $(-3/4,B),(1/4,B),(5/4,B)$, and the boundary pairs are $(2,0)$, $(-7/4,B)$ and $(\pm1/2,2B)$ with $B=\sqrt{15}/4$. Both values are $16/\sqrt{15}$; the multiplicities are six and eight. Consecutive boundary directions of the rhombus have inner products $1, 7/2, 11/4, 7/2$, all positive.
2. Page 4 requires **open** arcs. Take the square lattice at pair index 8 and squared radius 5. The six interior pairs are followed by four boundary pairs $(2,1),(1,2),(-1,2),(-2,1)$, so $s=2$. Every two-step gap is exactly $\pi/2$. For the matrix $H$ with rows $(-4,3)/5$ and $(3,4)/5$ the values $v^tHv$ on the four unit directions are $0, 24/25, 0, -24/25$. Two slopes vanish, one is negative and one positive, so the second deformed squared length is $5\cosh u>5$ for small $u>0$: the square is not a local maximum at index 8, although it is one at index 7.
3. The hexagonal shell $i^2+ij+j^2=7$ has nine pairs inside and six directions on it. Rotation by $\pi/3$ advances two places, so the same shape and the same value $14/\sqrt3$ give local maxima at $k=10$ and $k=11$, but not at $k=12$. Only $k=10$ is above the threshold of Theorem 2, since $11(\sqrt3-1)<14/\sqrt3<12(\sqrt3-1)$; compare $363>361$ and $432<484$.
4. Theorem 2 lists $\lfloor\omega(k+1)\rfloor$ shapes, plus the hexagon at $k=10$, with $\omega=0.282237\ldots$. At $k=10$ these are $l=1,2,3$ with values $200/\sqrt{399}$, $81/\sqrt{80}$ and $128/\sqrt{247}$; at $k=100$ there are 28.

### Exact checks

```text
python -I -B arithmetic.py
python -I -B maxima.py 12
```

The first command checks the rational estimates and the two finite integer lists used in the proof. It prints

```text
Concavity endpoints and induction bounds passed
Two intervals, 27 residues and the exception passed
Threshold, exceptional value and first 12 Pell examples passed
```

The second prints

```text
k  shapes  values  t>=2  top squared  next distinct squared
1 1 1 0 4/3 -
2 1 1 0 64/15 -
3 2 2 0 324/35 16/3
4 3 3 1 1024/63 12
5 4 3 1 2500/99 256/15
6 5 5 1 5184/143 625/24
7 7 6 3 9604/195 1296/35
8 7 7 2 16384/255 2401/48
9 9 7 4 26244/323 4096/63
10 11 11 5 40000/399 6561/80
11 13 11 6 58564/483 10000/99
12 13 11 6 82944/575 14641/120
```

The first columns are the counts of the table in Section 9: shapes, distinct values and shapes with $t\ge2$ at each pair index. The last two columns give the squares of the highest and the second highest value.

```text
python -I -B maxima.py 5 --list
```

Each line under an index gives (A, P, C, H) and the **square** of the normalized eigenvalue. The form is A i² + P i j + C j² and H is the chosen shell. The cross coefficient P is twice the off-diagonal Gram entry. The reduced basis has α = P/(2A) and B = √(4AC−P²)/(2A). At index 5 look for (1, 0, 15, 16) and (2, 1, 2, 8), both with squared value 256/15. These are the two pictures on [page 12](local.pdf#page=12).

If given, the last pair index must be a positive integer; without it the command uses 12. The command lists every index through the requested one. Larger inputs take more time and memory. All comparisons use integers or rational numbers. The proof of completeness of the enumeration is on [pages 13–14](local.pdf#page=13); the direct check inside `verify.py` instead counts integer vectors in a square and tests open arcs by the signs of determinants and dot products.

### Rebuild the companion

```text
tectonic local.tex
```

The edition `local.pdf` was rebuilt byte for byte from `local.tex` with Tectonic 0.17.0 on Linux and the same fixed source date `SOURCE_DATE_EPOCH=1798243200`. Other TeX versions give an equivalent PDF with different bytes.

## File integrity

`SHA256SUMS` covers the supplied files other than itself. From the package directory use `sha256sum -c SHA256SUMS` on systems with that utility; on Windows, PowerShell's `Get-FileHash -Algorithm SHA256` prints the same digests in upper case. Alternatively use `python -I -B verify.py`, described at the top. These digests detect changes relative to the supplied manifest. They do not authenticate the publisher. An edited or regenerated PDF can have a different digest even when it is visually identical.
