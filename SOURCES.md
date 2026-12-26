# Context and conventions

This edition is about **flat** two-dimensional tori. There is no conclusion here about the optimum over all Riemannian metrics of a fixed area. Both articles cite the same three works; the first section below is for [paper.pdf](paper.pdf), the second for [local.pdf](local.pdf).

## What was known

- [Chiu-Yen Kao, Rongjie Lai and Braxton Osting (2017)](https://doi.org/10.1051/cocv/2016008), *ESAIM Control, Optimisation and Calculus of Variations* 23, 685–720. [Proposition 3.3](https://numdam.org/item/10.1051/cocv/2016008.pdf#page=12) (printed p. 696) gives the value $4\pi^2k^2/\sqrt{k^2-1/4}$ for the positive indices $2k-1,2k$ on the reduced shapes $\alpha+iB$ with $\alpha^2+B^2\ge(k-1)^2$ (their (3.7)-(3.9)); the factor $4\pi^2$ is divided out in the paper. [Remarks 3.4 and 3.5](https://numdam.org/item/10.1051/cocv/2016008.pdf#page=14) (printed p. 698) note that the restriction is automatic for the positive indices 1 to 4, that is $k=1,2$, and ask whether the unrestricted flat maximum has the same solution for every index; they reformulate this as a closed ellipse count. The paper's open-disk count tests the opposite strict inequality and handles the equality cases. Their index runs over positive entries, $k=\lceil j/2\rceil$ for their index $j$.
- [Jean Lagacé (2020)](https://doi.org/10.4153/S0008414X19000130), *Canadian Journal of Mathematics* 72, 967–987. The [preprint](https://arxiv.org/abs/1809.01469), p. 3, Theorem 1.2 and equation (3), studies the degeneration of maximizing flat tori; its proposed basis, scaled to covolume one, has the shape of $1$ and $\tfrac12+i\sqrt{k^2-1/4}$ in the notation here.
- [Chiu-Yen Kao, Braxton Osting and Jackson C. Turner (2023)](https://doi.org/10.1137/22M1478823), *SIAM Journal on Applied Algebra and Geometry* 7, 172–193. The [preprint](https://arxiv.org/abs/2202.08351), p. 2, equation (5), summarizes the two-dimensional case: the planar local maximum, the global result for the first four positive indices and the multiplicity six. Their even index $\kappa$ is $2k$ here.

The candidate itself belongs to the earlier literature. This article gives a direct open-disk inequality, derives the global flat optimum, and studies its upper level sets. It makes no claim of priority over unlocated work.

## How to compare normalizations

A torus $\mathbb R^2/\Gamma$ has area equal to the covolume of $\Gamma$. Its frequency lattice $\Gamma^*$ has reciprocal covolume, using integer pairings. The eigenvalues on functions are $4\pi^2$ times the squared lengths there. This explains the factor $4\pi^2$ and why a disk in the proof is drawn in the frequency lattice. The same shape occurs on the two sides because the dual of a plane lattice is a rotated and rescaled copy. In the shape coordinates $z=\alpha+iB$ of the paper the maximizing shape is $z_*=\tfrac12+i\sqrt{k^2-1/4}$.

The proof uses no downloaded tables. The diagram, examples and programs were made for this article. The scripts use Python's standard library. The paper records AI assistance. Neither the cited authors nor their publishers are represented as reviewers of this article. It had internal AI-assisted review only.

## Sources for the companion on local maxima

The references in [the companion](local.pdf#page=15) give the context for its question. The normalizations and indexing vary across the literature.

- [Kao, Lai and Osting, ESAIM COCV (2017)](https://doi.org/10.1051/cocv/2016008). See Section 3.3 and Figure 4 for the flat two-torus problem and plots of local maxima. [Journal PDF](https://www.numdam.org/item/COCV_2017__23_2_685_0.pdf)
- [Lagacé, Canadian Journal of Mathematics (2020)](https://doi.org/10.4153/S0008414X19000130). Eigenvalue optimization in the large-index regime and lattice counts. [Preprint](https://arxiv.org/abs/1809.01469)
- [Kao, Osting and Turner, SIAM J. Applied Algebra and Geometry (2023)](https://doi.org/10.1137/22M1478823). Conditions for local optimality in general dimension. The theorem numbers in the discussion refer to [the available preprint](https://arxiv.org/abs/2202.08351).

The companion concerns ordinary positive eigenvalues of the scalar Laplacian on flat tori. Extra geometric restrictions, other dimensions and the optimization problem over all metrics on the torus lie outside its scope. Its proofs give both the necessity and sufficiency of the strict angle condition in the plane.

The drawing and tables of the companion are derived there. The scripts require no external data. This is a focused bibliography with no claim of priority or exhaustive literature coverage.
