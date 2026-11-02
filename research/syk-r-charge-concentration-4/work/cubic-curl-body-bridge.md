# The body quadratic and the smaller even bridge

Date: 2026-11-01. Status: the actual principal cancellation and smaller-even linear-form homology below have complete derivations, pending independent review. They retain the primitive channel left by the common-factor curl specialization and do not prove that an independent body quadratic injects it.

The unit [entry](../ENTRY.md) was reread in full. This note continues the exact [linear curl specialization](cubic-curl-linear-specialization.md), whose notation is retained: $C_0=\eta+C_1+C_2+C_3$ on $W'\oplus L$, $\dim L=3$, $\dim W'=2b-1$, and $P,Q,R,S$ are the actual $\eta$-cohomology groups in degrees $b-2,b-1,b,b+1$. Write $M=H_{C_0}$, $H=H_\eta$, $C_1=\sum_i v_i\beta_i$, and $\nu=v_1v_2v_3$. The actual symmetric curl representatives are $\alpha_l=\sum_j(\iota_j\nu)s_{lj}$, with $s_{ij}=s_{ji}\in P$ and $\sum_j\overline\beta_j s_{ij}=0$. Their external-quadratic closure is the complete system (18) in that note. No finite physical cases, numerical ranks, or independent review are used here.

## An exact principal cancellation for an injective body map

Write the second and third normal components of $C_0$ as

$$
C_2=\sum_{i<j}v_iv_j\gamma_{ij},
\qquad \gamma_{ji}=-\gamma_{ij},
\qquad C_3=\nu f.
$$

The actual contraction identity gives

$$
\iota_i C_0
=\beta_i+\sum_jv_j\gamma_{ij}+(\iota_i\nu)f.
$$

Multiplication by this full contraction is chain-homotopic to zero. On a row $\alpha_l=\sum_j(\iota_j\nu)s_{lj}$, the last term vanishes by $L$-degree. The middle terms have $L$-degree three, so no further transferred correction can survive. Consequently

$$
\boxed{
\overline\beta_i\alpha_l
=-\left[\nu\sum_j\overline\gamma_{ij}s_{lj}\right]
\quad\text{in }M^{b+2}.
}
\tag{1}
$$

The right side is still taken modulo the full external-closure incoming image. Formula (1) exhibits an actual principal cancellation: the selected map $\overline\beta_i:P\to R$ is injective by the smaller-even cone theorem, but its raw degree-two image on the curl row is canceled by the principal boundary, leaving a degree-three normal term governed by the linear coefficients $\gamma_{ij}$. Thus injection on the older endpoint by itself does not establish injection on the realized curl rows. This is an identity of the actual principal complex, not an abstract matrix-space counterexample.

An independent body quadratic can have a stronger action, but it must separate the complete external-closure incoming image. The maps already appearing in $C_1$ cannot serve as injective witnesses solely by their one-copy injection on $P$.

## A smaller even predecessor retains a trivial exterior module

Choose an independent body quadratic $\beta_0\in\Lambda^2W'$ for which $\overline\beta_0:P\to R$ is injective, and set

$$
Y=\eta+z\beta_0\quad\text{on }W'\oplus\mathbb Cz,
\qquad G=H_Y.
$$

Duality makes $\overline\beta_0:Q\to S$ surjective. The actual cone sequence then makes $Y$ concentrated in the smaller even dimension $2b$, with the three exact sequences

$$
\begin{aligned}
0&\longrightarrow zP\longrightarrow G^{b-1}
\longrightarrow\ker(\beta_0:Q\to S)\longrightarrow0,\\
0&\longrightarrow zQ\longrightarrow G^b
\longrightarrow R\longrightarrow0,\\
0&\longrightarrow z(R/\beta_0P)\longrightarrow G^{b+1}
\longrightarrow S\longrightarrow0.
\end{aligned}
\tag{2}
$$

Here $\dim Q=\dim R$ and $\dim P=\dim S$. In particular, the entire $zQ$ middle subspace survives for every such $\beta_0$; one-copy injection on $P$ does not remove it.

Multiplication by $z$ factors through the projection and inclusion in (2). Its rank in both adjacent nonzero maps is $\dim Q-\dim P$. Let $H_z^j(G)$ denote its linear-form homology. Then

$$
\boxed{
H_z^{b-1}(G)\simeq zP,
\quad
0\longrightarrow z(Q/\ker\beta_0)
\longrightarrow H_z^b(G)
\longrightarrow\beta_0P\longrightarrow0,
\quad
H_z^{b+1}(G)\simeq S.
}
\tag{3}
$$

All other degrees vanish. Thus its dimension profile is $(\dim P,2\dim P,\dim P)$. The middle extension is not assigned an exterior-linear splitting.

There is a further actual restriction on this retained module. For generic $\eta$, the supplied coefficient-variation identity gives $\Lambda^3W'\,H=0$. It follows that

$$
\boxed{(W'\oplus\mathbb Cz)\,H_z(G)=0.}
\tag{4}
$$

Indeed, a bottom class is represented by $za$ with $a\in P$. For $w\in W'$, one has $\beta_0wa=0$ in $S$ by $\Lambda^3W'\,H=0$, so $wa$ lies in the kernel in the first line of (2). Hence $zwa$ is a $z$-boundary in $G^b$. For a middle $z$-cycle $x$, its projection to $R$ belongs to $\beta_0P$. The projection of $wx$ to $S$ is therefore zero by the same cubic annihilation. Thus $wx$ belongs to $z(R/\beta_0P)$, which is exactly the image of $z:G^b\to G^{b+1}$. The top class has zero vector product by the support of $G$, and $z$ acts trivially on its own homology. This proves (4).

Equations (2)–(4) are an exact recursive description of what remains after moving the independent body quadratic into the smaller even predecessor. They retain the actual older endpoint $P$ and show where the primitive middle terms in the external closure can reside. Their exterior action is trivial only after taking $z$-homology; the nonzero groups in (3), and the higher transferred maps involving them, cannot be discarded. No injection on the symmetric curl kernel is inferred from this change of base alone.

## The retained obstruction

The body injection $\beta_0:P\hookrightarrow R$ is a genuine smaller-even concentration input. It does not make the incoming image in the external closure vanish. The principal identity (1) demonstrates how an injective one-copy body map can have its leading contribution canceled by the actual principal boundary. The exact sequences (2)–(4) identify what remains after changing the body coefficient to the smaller even predecessor $Y$.

The nonzero groups in (3) are controlled by the older allowed endpoint $P$. Their trivial induced exterior action does not imply that the higher transferred operators are zero. In particular, the correction terms in (5), (17), and (18) of the specialization note remain necessary. No vanishing of the symmetric six-copy kernel, no injective generic body action on its realized rows, and no RC conclusion is claimed.
