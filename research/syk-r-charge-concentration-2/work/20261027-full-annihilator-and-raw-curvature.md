# Full annihilator and raw curvature

Date: 2026-10-27. Author: Lacia research team. Status: an exact identification of the full-annihilator curvature with the actual quadratic generator dual, and a nonvanishing consequence in principal cohomology, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

Using the full cohomological annihilator compresses every nonzero primitive curvature to one generating degree. That degree-$q$ image is exactly the space dual to the raw quadratic factors of the actual column. A nonzero column class forces this image to have nonzero projection to $H_\gamma^q$. This does not prove that the image has large dimension or that it survives the mixed kernel in the moving-column tangent equation.

## Full annihilator

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, put $E=\Lambda R$ and $t=q-3$, and let $\gamma\in E_q$ be balanced. Write

$$
H_\gamma=\operatorname{Ann}(\gamma)/(\gamma),
\qquad
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1}.
$$

Let $0\ne[b]\in H_\gamma^{q+1}$, with an actual cycle representative $b$, and put

$$
\mathfrak a_b=\operatorname{Ann}_E([b]),
\qquad Q_b=E/\mathfrak a_b,
\qquad J=(\mathfrak a_b)_t,
\qquad r=\dim(Q_b)_t.
\tag{1}
$$

The quotient $Q_b$ is the actual cyclic cohomology module $E[b]$, with its grading shifted so that $[b]$ has degree zero. Its degree-$t$ dimension is exactly the multiplier rank $r$. Balanced cohomology vanishes above degree $2q-2$. Moreover $E_t[b]\ne0$: perfect pairing detects $[b]\ne0$ against $H_\gamma^{2q-3}=E_tH_\gamma^q$. Therefore

$$
(\mathfrak a_b)_d=E_d\quad(d>t),
\qquad \operatorname{topdeg}Q_b=t.
\tag{2}
$$

The full ideal is determined by $J$ through the prolongation formula in [principal module rigidity](20261027-principal-module-rigidity-and-cyclic-extension.md): for $d\le t$, its degree-$d$ part consists of those $F$ with $E_{t-d}F\subseteq J$.

Use **right** $E$-modules in this note. This keeps the primitive extension literal when generators have different degrees. For $F\in(\mathfrak a_b)_d$ with $d\le q-2$, there is a unique primitive

$$
Fb=\gamma p(F),\qquad p(F)\in E_{d+1}.
\tag{3}
$$

Existence is the definition of $\mathfrak a_b$, and uniqueness follows from balanced injectivity through degree $q-1$. Whenever the products remain in this range,

$$
p(Fa)=p(F)a.
\tag{4}
$$

Indeed, $b$ has even degree, so $(Fa)b=(Fb)a=\gamma p(F)a$. A left-module convention would require the corresponding parity twist; (4) is ordinary right-module linearity.

## One generating degree for curvature

Choose a minimal homogeneous free presentation

$$
0\longrightarrow K_b\longrightarrow F_1
\longrightarrow\mathfrak a_b\longrightarrow0.
\tag{5}
$$

All generators of $\mathfrak a_b$ have degree at most $t+1=q-2$, by (2). Define a degree-one right-module map $p:F_1\to E$ by their unique primitives in (3), and let

$$
\Theta_b^{\mathrm{full}}=p|_{K_b}.
\tag{6}
$$

For a homogeneous relation $\sum_i g_i a_i=0$,

$$
\gamma\Theta_b^{\mathrm{full}}\left(\sum_i g_i\otimes a_i\right)
=\sum_i g_i b a_i
=\left(\sum_i g_i a_i\right)b=0.
\tag{7}
$$

The Cartan resolution computes $\operatorname{Tor}^E_i(Q_b,\mathbb C)_d$ from a term involving $(Q_b)_{d-i}$. Equation (2) therefore gives

$$
\operatorname{Tor}^E_i(Q_b,\mathbb C)_d=0
\qquad(d>t+i).
\tag{8}
$$

In particular, minimal generators of $K_b$ have degree at most $t+2=q-1$. Their curvatures have degree at most $q$. Every curvature of degree at most $q-1$ is zero, by (7) and balanced injectivity. Consequently

$$
\boxed{
\operatorname{im}\Theta_b^{\mathrm{full}}=U_bE,
\qquad
U_b:=\Theta_b^{\mathrm{full}}((K_b)_{q-1})
\subseteq\operatorname{Ann}(\gamma)^q.
}
\tag{9}
$$

The curvature in (9) factors through the top internal-degree part of the second Tor group, because curvatures of all lower relation generators vanish. Thus

$$
\boxed{
\dim U_b
\le\dim\operatorname{Tor}^E_2(Q_b,\mathbb C)_{q-1}
\le r\binom{n+1}{2}.
}
\tag{10}
$$

The last bound uses the Cartan term $(Q_b)_{q-3}\otimes\operatorname{Sym}^2R$. Counting these generators does not bound the dimension of their ambient value space $E_q$ by a polynomial.

## Identification with the raw factor coefficient span

On the full space $(\mathfrak a_b)_{q-2}=E_{q-2}$, the primitive is

$$
T_b(F)=\Gamma^{-1}(Fb).
\tag{11}
$$

Consider the linear relation space

$$
\mathcal R=\ker\left[E_{q-2}\otimes R\xrightarrow{\wedge}E_{q-1}\right]
$$

and its curvature image

$$
\left\{\sum_iT_b(F_i)x_i:
\sum_iF_ix_i=0\right\}\subset E_q.
\tag{12}
$$

The image in (12) equals $U_b$.

For one inclusion, lift each $F_i$ through the minimal presentation (5). The resulting expression is a relation of degree $q-1$, and (3)–(4) identify its curvature with (12). Conversely, take any relation $\sum_i g_i a_i=0$ in $(K_b)_{q-1}$. Every coefficient $a_i$ has positive degree, since $\deg g_i\le q-2$. Factor it as a sum of terms $a_i'x_i$, and set $F_i=g_i a_i'\in E_{q-2}$. Equation (4) gives $T_b(F_i)=p(g_i)a_i'$, so the rewritten linear relation has exactly the original curvature. This proves both inclusions and also makes $U_b$ independent of the chosen minimal presentation.

The kernel $\mathcal R$ is spanned by the polarized square relations

$$
(Gx)\otimes x,
\qquad G\in E_{q-3},\quad x\in R.
\tag{13}
$$

This is the degree-two Cartan relation: the image of $E_{q-3}\otimes\operatorname{Sym}^2R$ in $E_{q-2}\otimes R$ is the kernel of exterior multiplication. Since $\Gamma^{-1}(xGb)$ has even degree $q-1$, the curvature of (13) is

$$
T_b(Gx)x
=x\Gamma^{-1}(xGb).
$$

Therefore

$$
\boxed{
U_b=V_b:=
\operatorname{span}\{x\Gamma^{-1}(xGb):
x\in R,\ G\in E_{q-3}\}.
}
\tag{14}
$$

For the actual polynomial factor module $\mathcal P_b=b\mathscr K_\gamma$, the [coefficient-span transpose identity](actual-projection-coefficient-syzygy-burden-20261027.md#actual-coefficient-span) identifies $V_b$ with $(\mathcal P_b)_2^*$. Combining it with (14) gives

$$
\boxed{
\Theta_b^{\mathrm{full}}((K_b)_{q-1})
=V_b\cong(\mathcal P_b)_2^*.
}
\tag{15}
$$

Thus the full-annihilator curvature and the raw quadratic generator dual are the same actual space. The polynomial estimate in (10) agrees with the direct containment $(\mathcal P_b)_2\subseteq\operatorname{Sym}^2R^*\otimes bH_\gamma^q$.

## A nonzero cohomology value is necessary

**Proposition.** For $[b]\ne0$,

$$
\boxed{V_b\not\subseteq\mathbb C\gamma.}
\tag{16}
$$

Equivalently, the projection of the full degree-$q$ curvature to $H_\gamma^q$ is nonzero. This is not a claim that $V_b\cap\mathbb C\gamma=0$.

Suppose instead that $U_b\subseteq\mathbb C\gamma$. Choose the next part of a minimal free resolution,

$$
F_3\longrightarrow F_2\xrightarrow{\pi}K_b\longrightarrow0.
$$

By (8), generators of $F_2$ have degree at most $q-1$ and generators of $F_3$ have degree at most $q$. Define a right-module map

$$
\lambda:F_2\longrightarrow E
\quad\text{of degree }1-q
$$

by taking the scalar coefficient of $\gamma$ on degree-$(q-1)$ generators, and zero on all lower generators. Then

$$
\Theta_b^{\mathrm{full}}\pi=\gamma\lambda.
\tag{17}
$$

For a minimal relation of $F_2$ coming from $F_3$, equation (17) makes its $\lambda$-image annihilated by $\gamma$. That image has degree at most one. Balanced injectivity in degrees zero and one makes it zero. Hence $\lambda$ descends to a degree-$(1-q)$ right-module map $K_b\to E$.

The exterior algebra is injective as a right module over itself, by its perfect top pairing. Extend this map to $F_1$. Every generator of $F_1$ has degree at most $q-2$, so a degree-$(1-q)$ map would send every generator to a negative-degree piece of $E$. The extension, and therefore $\lambda$, is zero. Equation (17) gives $\Theta_b^{\mathrm{full}}=0$.

The primitive $p$ now descends to a degree-one right-module map $\mathfrak a_b\to E$. Extend it to $E$; it is left multiplication by a vector $a\in R$. Equations (3) then give

$$
F(b-\gamma a)=0\qquad(F\in\mathfrak a_b).
$$

Since $E_{q-2}\subset\mathfrak a_b$, this forces $b-\gamma a=0$. Indeed, every nonzero $(q+1)$-form has a nonzero product with some $(q-2)$-form, as $q-2\le n-(q+1)$. This contradicts $[b]\ne0$ and proves (16).

The proposition is a compatibility result: it uses the degree bound on the relations among relation generators, not merely the existence of a list of degree-$q$ cycle values.

## Relation to the truncated curvature

Let $L_b$ be the degree-$q$ curvature image obtained from the smaller ideal $EJ$, and retain the actual common contraction module $M_J$ and polynomial ring $S=\operatorname{Sym}(R^*)$. The [raw generator quotient theorem](20261027-quadratic-curvature-and-raw-generator-quotient.md) gives

$$
0\longrightarrow L_b\longrightarrow V_b
\longrightarrow
\bigl((\mathcal P_b)_2\cap S_1(M_J)_1\bigr)^*
\longrightarrow0.
\tag{18}
$$

Equation (15) identifies the middle term with full-annihilator curvature. The last term measures precisely what is gained when the lower annihilator degrees and the full degree-$(q-2)$ layer are included. In the established range $q\ge19$ and $r\le q^2-9$, its dimension is at most $(3q-2)(2q+1)$, by the existing bound on $(M_J)_1$.

Neither (16) nor (18) proves that a nonzero class in $V_b$ remains nonzero in $L_b$, or that the truncated curvature is nonzero on the mixed relation kernel

$$
K_{2q-3}\cap
\bigl(\operatorname{Ann}(\gamma)^q\cap\operatorname{Ann}(b)^q\bigr)\otimes J.
$$

That projected restriction remains the moving-family target. The new conclusion is the exact actual identification (15), together with the necessity of at least one nonzero principal cohomology value in that full curvature space.
