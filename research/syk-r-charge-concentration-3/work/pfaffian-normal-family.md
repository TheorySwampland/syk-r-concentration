# Pfaffian normal family

Date: 2026-10-28. Status: scalar continuation complete; independent review remains pending. The universal support, local reduction, filtered homology, and Cohen–Macaulay statement below are proved using the stated Pfaffian Koszul-homology theorem. No specialization theorem for actual even exterior forms is claimed.

The unit [entry](../ENTRY.md) was reread in full. This note uses the complete odd Pfaffian form, with every even normal degree present. It does not conjugate wedge multiplication by an exponential of contraction, and does not assume regularity after replacing scalar parameters by exterior two-forms. No finite parameter rank computation is used.

## Actual scalar complex

Let $q=2h+1\ge3$, let $U$ have basis $u_1,\ldots,u_q$, and put

$$
R=\mathbb C[b_{ij}:1\le i<j\le q],
\qquad
\Omega=\sum_{i<j}b_{ij}\,\iota_{u_j^*}\iota_{u_i^*},
\qquad
\omega_U=u_1\cdots u_q.
$$

Define the odd inhomogeneous form and its actual multiplication differential by

$$
\Psi_\Omega=\exp(\Omega)\omega_U
=\sum_{k=0}^h\frac{\Omega^k}{k!}\omega_U,
\qquad
d_\Psi=\Psi_\Omega\wedge-.
\tag{1}
$$

All terms of $\Psi_\Omega$ have odd $U$ degree, so $d_\Psi^2=0$. Assigning weight two to every $b_{ij}$ and weight one to each $u_i$ makes $\Psi_\Omega$ homogeneous of weight $q$.

The linear $U$ component is

$$
\ell=\frac{\Omega^h}{h!}\omega_U
=\sum_i p_i u_i,
\tag{2}
$$

where the $p_i$ are the signed maximal Pfaffians of the generic odd skew matrix. Let $I=(p_1,\ldots,p_q)$. The higher components are the corresponding smaller Pfaffians. Equation (1) describes a pure-spinor coordinate vector, but wedge multiplication by it is not the conjugate of wedge multiplication by $\omega_U$. More explicitly, the anticommutation relations give

$$
e^\Omega\varepsilon_{u_i}e^{-\Omega}
=\varepsilon_{u_i}+\sum_jb_{ij}\iota_{u_j^*}.
$$

Their ordered product is $e^\Omega\varepsilon_{\omega_U}e^{-\Omega}$ and sends $1$ to $\Psi_\Omega$, but retains annihilation operators on general exterior inputs. Only its value on $1$ is used in the pure-spinor description.

## Scalar localization and support

At a point where some $p_i$ is invertible, the odd form $\Psi_\Omega$ has a nonzero linear component. It can be made one exterior generator by an invertible odd change of generators: choose a basis so the relevant linear coefficient is a unit, replace that generator by its normalized value in $\Psi_\Omega$, and leave the others fixed. The linear part of this substitution is invertible, so the substitution is an automorphism of the finite exterior algebra. Multiplication by one generator is acyclic. Consequently

$$
\operatorname{Supp}_R H(R\otimes\Lambda U,d_\Psi)
\subseteq V(I).
\tag{3}
$$

There is an exact recursion when a matrix entry is a unit. Skew Gaussian elimination over $R[b_{12}^{-1}]$ splits the alternating matrix by congruence into a nondegenerate two-dimensional block and a smaller odd skew matrix. With corresponding exterior generators,

$$
\Psi_\Omega=(b+u_1u_2)\Psi_{\Omega'},
\qquad b\in R[b_{12}^{-1}]^\times.
\tag{4}
$$

The factor $b+u_1u_2$ is even and invertible. It commutes with multiplication by $\Psi_{\Omega'}$, so kernels and images are unchanged when it is inserted. Thus, as ungraded modules with exterior parity retained,

$$
H_\Psi[b_{12}^{-1}]
\cong\Lambda\langle u_1,u_2\rangle\otimes H_{\Psi'}.
\tag{5}
$$

This equality concerns the actual multiplication complex. It does not remove the factor by a false contraction conjugacy.

At the generic point of $V(I)$, the matrix has rank $q-3$. Iterating (4) leaves a three-dimensional skew block with entries $x,y,z$, which generate $I$ in the resulting regular local ring. The residual odd form is its volume plus a linear form with coefficient vector $(x,y,z)$, up to invertible signs and coordinates.

For a regular sequence of three coefficients, this residual multiplication complex has one homology module $R/I$ in odd parity and zero homology in even parity. To see this directly, write the linear part as $\ell$ and the volume as $\omega_3$. The even-to-odd map is
$(s,a_2)\mapsto(s\ell,s\omega_3+\ell a_2)$, while the odd-to-even map is
$(v,z\omega_3)\mapsto\ell v$.
Koszul exactness gives $\ker(\ell:\Lambda^1\to\Lambda^2)=R\ell$ and
$\ker(\ell:\Lambda^2\to\Lambda^3)=\ell\Lambda^1$.
The resulting odd quotient is $R/I$ and the even quotient is zero.

Therefore, at the generic point $\mathfrak p=I$,

$$
\boxed{
(H_\Psi)_{\mathfrak p}
\cong
\Lambda(\mathbb C^{q-3})\otimes(R_{\mathfrak p}/I_{\mathfrak p})
\quad\text{up to the odd parity shift}.}
\tag{6}
$$

In particular its total length there is $2^{q-3}$. Both parities have length $2^{q-4}$ when $q>3$.

## Relation to Pfaffian Koszul homology

Filter the multiplication complex by $U$ degree. Its first nonzero differential is $\ell\wedge-$, so the first homology page is the ordinary Koszul homology of the maximal Pfaffians, with exterior degrees reversed:

$$
E_2^p\cong H_{q-p}(p_1,\ldots,p_q;R).
\tag{7}
$$

The filtration is finite, so it converges to a filtration of $H_\Psi$.

The needed imported result is specific: the Koszul homology of a generic codimension-three maximal-Pfaffian ideal is Cohen–Macaulay. [Sam–Weyman, *Koszul homology of codimension 3 Gorenstein ideals*, arXiv:1203.3168](https://arxiv.org/pdf/1203.3168), Introduction and Theorem 2.2, give filtrations of these modules by modules with explicit length-three pure free resolutions. The cited theorem applies to the scalar polynomial ring and maximal Pfaffian sequence (2). It does not itself describe the differential (1).

The generic Pfaffian ideal $I$ is prime of height three. This also follows from its irreducible rank locus, the Cohen–Macaulay Buchsbaum–Eisenbud quotient, and the generically reduced three-coordinate local model above. Every nonzero module in (7) is therefore $R/I$-torsion-free.

At $\mathfrak p$, the Pfaffian sequence is equivalent to a regular sequence of three elements followed by $q-3$ zero elements. Thus the total length of (7) at $\mathfrak p$ is $2^{q-3}$. By (6), this equals the total length of the limiting homology. Every higher differential in the localized spectral sequence must consequently vanish.

The global higher differentials vanish as well. Inductively, the earlier pages have not changed, and each possible target is one of the torsion-free $R/I$ modules (7). A differential that vanishes after localization at $I$ has torsion image in that target and is zero. Hence

$$
\boxed{
\operatorname{gr}_{U}H_\Psi
\cong
\bigoplus_{j=0}^{q-3}H_j(p_1,\ldots,p_q;R),
}
\tag{8}
$$

with the parity and weight shifts fixed by $p=q-j$. This is a filtration statement, not a canonical direct-sum decomposition of $H_\Psi$.

## Consequence for the scalar module

The finite filtration (8) has Cohen–Macaulay factors of codimension three. The depth lemma shows that each nonzero parity part of $H_\Psi$ is itself Cohen–Macaulay of codimension three, and therefore has a length-three free resolution over $R$.

Moreover,

$$
\boxed{I H_\Psi=0.}
\tag{9}
$$

Indeed, the literal three-generator homology calculation in (6), not merely the associated graded, shows that $(I H_\Psi)_I=0$. A Cohen–Macaulay module with support $V(I)$ has no associated prime other than $I$, so a nonzero submodule cannot have that vanishing. This proves (9). The argument does not infer annihilation from a filtration with annihilated quotients. The scalar homology is a maximal Cohen–Macaulay module on the maximal-Pfaffian variety, of generic rank $2^{q-3}$.

The filtration in (8), followed by the pure filtrations in the cited theorem, gives an exact connection to the Buchsbaum–Eisenbud family of length-three resolutions. It does not identify the full free differential module (1) with a folded resolution of its homology.

## Specialization boundary

For the physical family, one maps the scalar variable $b_{ij}$ to an actual even two-form $\beta_{ij}\in\Lambda^2W$, and adds the odd form $\eta_W$:

$$
C=\eta_W+\Psi_{\Omega(\beta)}.
$$

Every summand then has total exterior degree $q$. This retains all higher Pfaffian normals and does not impose a common exterior vector factor.

The map $R\to\Lambda^{\mathrm{even}}W$ is not flat: positive-degree exterior forms are nilpotent, and regular scalar parameter sequences can acquire annihilators. The homology module (8) or any chosen length-three resolution of it therefore cannot simply be tensored to recover the specialized multiplication complex. The original unit volume term in (1) also records extension data invisible in the homology module.

What remains is an exact free-complex comparison, with the higher extension retained, or a direct specialization argument for the actual complex $d_{\eta_W+\Psi_{\Omega(\beta)}}$. Scalar acyclicity off the maximal-Pfaffian locus gives no physical open set after this nilpotent specialization. No concrete mechanism overcoming that obstruction was obtained in this continuation. The scalar theorem is preserved as a completed result; no first-wall vanishing is claimed here.
