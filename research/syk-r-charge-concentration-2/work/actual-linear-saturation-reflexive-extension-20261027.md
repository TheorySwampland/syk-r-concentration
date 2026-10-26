# Linear saturation and a nonsplit reflexive extension

Date: 2026-10-27. Author: Lacia research team.

Status: an actual principal-module constraint on degree-one vectors in the fraction-field saturation, awaiting independent review. A small nonzero space of such vectors gives a saturated free linear submodule, but it cannot be a direct summand: its quotient is reflexive of rank at least two, and every nonzero linear functional on the free submodule gives a nontrivial extension class. These classes form an injective space of dimension equal to the number of linear saturation vectors. A larger linear space already forces a quadratic multiplier-rank lower bound. Neither alternative excludes degree-one saturation in general.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual principal image

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, and write

$$
E=\Lambda R,\qquad S=\operatorname{Sym}(R^*),\qquad K=\operatorname{Frac}(S).
$$

Fix a balanced coefficient $\gamma\in E_q$, so

$$
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1}.
$$

For one nonzero actual class $b\in H_\gamma^{q+1}$, put

$$
\begin{gathered}
J=\ker(E_{q-3}\xrightarrow{b}H_\gamma^{2q-2}),\qquad
\widehat B=J^\perp=bH_\gamma^q\subset E_{2q+1},\qquad r=\dim\widehat B,\\
M=\ker\bigl[S\otimes\widehat B\xrightarrow{x\wedge}S(1)\otimes E_{2q+2}\bigr],\\
P=b\mathscr K_\gamma,\qquad
N=P_K\cap(S\otimes\widehat B)\subset M,\qquad
h=\operatorname{rank}_K N_K.
\end{gathered}
\tag{1}
$$

Here $N$ is the full fraction-field saturation in the specified ambient free module. It is not merely irrelevant-ideal saturation. It is reflexive: choose rational equations for $P_K$, clear their denominators, and express $N$ as a kernel between finite free $S$-modules. The degree-zero piece of $M$, and hence of $N$, is zero.

Using the [first-colon identification](actual-first-strand-and-principal-gamma-kernel-20261027.md#entire-first-linear-strand), define

$$
U=\{c\in E_{2q}:x\mapsto xc\text{ belongs to }N_1\},
\qquad u=\dim U=\dim N_1.
\tag{2}
$$

Thus $U$ lies in $G=\{c\in E_{2q}:Jc=0\}$, and $RU\subseteq\widehat B$. The construction is unchanged by replacing the representative of $b$ by an incoming principal boundary.

## The principal source forbids a negative functional

The actual image has

$$
\boxed{\operatorname{Hom}^0_S(N,S(-1))=0.}
\tag{3}
$$

Indeed, the [full principal self-duality](actual-first-strand-and-principal-gamma-kernel-20261027.md#actual-column-parameter), retaining its scalar quadratic extension, gives

$$
\mathscr K_\gamma^*\cong\mathscr K_\gamma(2),
\qquad
\operatorname{Hom}^0_S(\mathscr K_\gamma,S(-1))
\cong(\mathscr K_\gamma)_1=0.
$$

A map $N\to S(-1)$ composed with the actual projection $\mathscr K_\gamma\to P\subset N$ is therefore zero. Since $P_K=N_K$, it vanishes generically on $N$, and the target is torsion-free. The original map is zero, proving (3).

In particular, a linear vector in $N$ cannot have a graded retraction to its free module $S(-1)$. This uses the actual principal source, not only the fact that $N$ is a reflexive submodule of a free module.

## A small linear space is free and saturated

Assume

$$
1\le u\le q-4.
\tag{4}
$$

Consider the evaluation map

$$
\varepsilon:S(-1)\otimes U\longrightarrow S\otimes\widehat B,
\qquad c\longmapsto(x\longmapsto xc),
$$

and write $F=\operatorname{im}\varepsilon\subset N$.

**Proposition.** The map $\varepsilon$ is injective. Its rank-drop locus in $R$ has codimension at least $q-u-1\ge3$. The quotient $(S\otimes\widehat B)/F$ is torsion-free, and

$$
\boxed{F\cong S(-1)\otimes U,\qquad \mathcal Q:=N/F\text{ is reflexive}.}
\tag{5}
$$

For a nonzero $c\in U\subset E_{2q}$, the literal multiplication minor gives

$$
\dim(Rc)\ge n-2q=q-2.
$$

Hence its vector annihilator has dimension at most $2q$. The incidence

$$
\{([c],x)\in\mathbb P(U)\times R:xc=0\}
$$

has dimension at most $(u-1)+2q$. Its projection is exactly the locus where $\varepsilon(x)$ has a nonzero kernel. This proves the asserted codimension $n-(2q+u-1)=q-u-1$, and in particular generic injectivity. The free source then injects as an $S$-module.

The quotient of the ambient free module by $F$ is locally free at every height-one prime. At a prime of height at least two, its depth is at least one by the depth lemma applied to the free presentation. It has no positive-height associated prime and is therefore torsion-free. Consequently $\mathcal Q$, which injects into this quotient, is torsion-free as well.

Outside the rank-drop locus, $F$ is locally a direct summand of the ambient free module. Since $F\subset N$, the same local projection splits it off inside $N$. The quotient $\mathcal Q$ is thus locally a direct summand of a reflexive module there. At every remaining prime, whose height is at least three, the sequence

$$
0\longrightarrow F\longrightarrow N\longrightarrow\mathcal Q\longrightarrow0
\tag{6}
$$

and reflexivity of $N$ give depth at least two for $\mathcal Q$. It is torsion-free and satisfies $S_2$, proving reflexivity over the polynomial ring. This establishes (5).

## Nonsplitting and the rank consequence

Under (4), the extension (6) satisfies

$$
\boxed{\operatorname{rank}\mathcal Q\ge2,\qquad h\ge u+2.}
\tag{7}
$$

If $\mathcal Q$ had rank zero, torsion-freeness would make it zero and $N=F$ would contradict (3). If it had rank one, reflexivity over the polynomial ring would make it a graded free module $S(d)$. Sequence (6) would then split. Composing its retraction $N\to F$ with any nonzero element of $U^*$ would give a nonzero degree-zero map $N\to S(-1)$, again contradicting (3). This proves (7).

More generally, every nonzero functional on the free linear part fails to extend to $N$. Applying graded $\operatorname{Hom}_S(-,S(-1))$ to (6), and using (3), gives

$$
\boxed{
U^*\hookrightarrow\operatorname{Ext}^1_S(\mathcal Q,S(-1))_0,
}
\tag{8}
$$

with exact image

$$
\boxed{
U^*\cong
\ker\left[
\operatorname{Ext}^1_S(\mathcal Q,S(-1))_0
\longrightarrow\operatorname{Ext}^1_S(N,S(-1))_0
\right].
}
\tag{9}
$$

For $\lambda\in U^*$, the corresponding class is the pushout of (6) by $1\otimes\lambda:F\to S(-1)$. Equation (8) says that all nonzero such pushouts are nonsplit and that these classes are linearly independent as $\lambda$ varies. In particular,

$$
\dim\operatorname{Ext}^1_S(\mathcal Q,S(-1))_0\ge u.
\tag{10}
$$

Their pullback along the actual map $\mathscr K_\gamma\to N\to\mathcal Q$ splits, because the map to $N$ supplies a lift. Thus these are genuine relative extension obstructions compatible with the original principal projection.

## The larger linear-space alternative

If instead

$$
u\ge q-3,
$$

the exterior shadow already forces

$$
\boxed{r\ge\frac{q(q-3)}2.}
\tag{11}
$$

Indeed, volume duality realizes $U$ as a space of $(q-2)$-forms whose contraction shadow lies in the volume dual of $\widehat B$. The [exterior Kruskal--Katona inequality](fixed-column-contraction-shadow-amplification-20261025.md#generic-contraction-kernel) gives

$$
r\ge\operatorname{sh}_{q-2}(u)
\ge\operatorname{sh}_{q-2}(q-3)
=(q-3)(q-2)-\binom{q-3}{2}
=\frac{q(q-3)}2.
$$

Consequently, in the interval $r<q(q-3)/2$, every nonzero $N_1$ falls under (4) and satisfies the exact restriction

$$
\boxed{1\le\dim N_1\le h-2,}
\tag{12}
$$

together with the nonsplit reflexive extension and the independent classes (8)--(9). No stronger rank bound is inferred merely from the absence of a divisorial rank drop.

## Scope

The actual source rules out a free summand carrying the linear saturation vectors. When their dimension is at most $q-4$, the codimension estimate also rules out hiding them in a quotient of rank zero or one: a reflexive quotient of rank at least two and the nonzero extension space (8) must remain. A larger space already has the multiplier cost (11).

These facts do not show that the required reflexive extension is impossible. They also do not identify its classes with a cohomology cycle having a forbidden linear annihilator, prove that the relevant socle class survives every general vector quotient, or establish a projected $9\rho$ bound. The theorem supplies an actual principal compatibility condition for the unresolved degree-one saturation alternative, while preserving that alternative explicitly.
