# A positive secondary stratum in an actual weighted block

Date: 2026-10-06. Author: Lacia (`conormal_counterexample`). Status: frozen analytic contributor source for fresh complete review. The parent requested an actual good weighted block with a secondary value surviving the quotient by every direct odd-coefficient action. The author, parent `generic_obstruction`, and contributor `conormal_factor` independently found the example and the value $\eta=4$ below. These participants are contributors, not uninvolved reviewers. No numerical rank trial, coefficient search, determinant calculation, or certificate replay was performed.

The result is an actual quintic block with

\[
q=5,\quad r=2,\quad s=6,\quad\ell=2,
\qquad u=10,\quad\rho(a)=9,\quad\epsilon(a)=19,
\quad\eta(a)=4,\quad\mathcal C_a=0.
\tag{1}
\]

The secondary contribution is genuine after both primary conditions and all direct $E$ actions are imposed. It is not needed for the coarse sufficient incidence inequality at this class, because $2\rho+\epsilon=37>u=10$. No concentration advance or injectivity of a whole bottom stack is claimed.

## Good old block

Let $X=V\oplus W$, with bases $v_1,v_2,v_3$ and $w_1,w_2,w_3$. Put

\[
A=\mathbf C[t]/(t^2)\otimes\Lambda X,\qquad |t|=2,
\qquad \sigma=v_1v_2v_3+w_1w_2w_3,
\qquad \delta=t\sigma.
\tag{2}
\]

This is an actual allowed quintic polynomial: its quintic coefficient is zero and its cubic coefficient is $\sigma$. The Frobenius top degree is $\nu=8=2\ell+q-1$.

The map $1\mapsto t\sigma$ is nonzero. Multiplication by $\sigma$ is injective on $X$: its images from $V$ and $W$ have distinct bidegrees $(1,3)$ and $(3,1)$, and each summand is an exterior-volume isomorphism onto its image. Hence $H^0(A,\delta)=H^1(A,\delta)=0$. Frobenius duality gives

\[
\operatorname{supp}H(A,\delta)\subseteq[2,6].
\tag{3}
\]

Thus the old block is good at the required parameters. In degree two, the cross space $V\wedge W$ is annihilated by $\sigma$, while the pure spaces $\Lambda^2V$ and $\Lambda^2W$ have independent nonzero images. Also $\delta t=0$. There is no incoming map in this degree, so

\[
U:=H^2(A,\delta)=(V\wedge W)\oplus\mathbf Ct,
\qquad u=\dim U=10.
\tag{4}
\]

Fix the nonzero bottom class

\[
a=[t].
\tag{5}
\]

The exact coefficient spaces are

\[
P=A^4=\Lambda^4X\oplus t\Lambda^2X,
\qquad Q=A^3=\Lambda^3X\oplus tX.
\tag{6}
\]

Every summand in (6) is retained.

## Complete primary kernel

In degree six, every chain element is closed, and the full incoming image is $t\sigma X$. Consequently

\[
H^6(A,\delta)
=\frac{\Lambda^6X\oplus t\Lambda^4X}{t\sigma X}.
\tag{7}
\]

For $B=\beta+tQ_2\in P$, multiplication on $a$ gives $Ba=t\beta$. Thus

\[
[Ba]=0\quad\Longleftrightarrow\quad \beta\in\sigma X.
\]

Since $\sigma:X\to\Lambda^4X$ is injective, the complete primary kernel and its unique degree-one primitive are

\[
\boxed{P_a=\{\sigma b+tQ_2:b\in X,\ Q_2\in\Lambda^2X\},
\qquad \delta b=(\sigma b+tQ_2)t.}
\tag{8}
\]

This is a direct sum of dimensions six and fifteen. Hence $\dim P_a=21$ inside $\dim P=30$, giving

\[
\rho(a)=9.
\tag{9}
\]

Equivalently, the literal product $tU=t(V\wedge W)$ has dimension nine, in agreement with the accepted evaluation-rank formula.

## Quotient by every odd action

The secondary target is $G=H^5(A,\delta)$. Its outgoing map is zero by degree, and its entire incoming image is the line $\mathbf Ct\sigma$. Therefore

\[
G=\frac{\Lambda^5X\oplus t\Lambda^3X}{\mathbf Ct\sigma}.
\tag{10}
\]

For arbitrary $E=\eta+t z\in Q$, one has $Ea=t\eta$. It follows that

\[
L_a:=\operatorname{im}(Q\xrightarrow{E\mapsto[Ea]}G)
=\frac{t\Lambda^3X}{\mathbf Ct\sigma},
\qquad \epsilon(a)=20-1=19,
\tag{11}
\]

and, canonically,

\[
\boxed{G/L_a\simeq\Lambda^5X.}
\tag{12}
\]

The kernel of the odd evaluation is also explicit:

\[
Q_a=\mathbf C\sigma\oplus tX.
\tag{13}
\]

In particular, (12) is the quotient by all allowed polynomial odd coefficients and by the actual incoming boundary, not just by a selected family of linear actions.

## Secondary value and exact codimension

Take arbitrary elements of the complete primary kernel:

\[
B=\sigma b+tQ_2,\qquad C=\sigma c+tR_2.
\]

Their primitives from (8) are $b,c$. The accepted secondary convention gives

\[
\begin{aligned}
\kappa_a(B,C)
&=[Bc-Cb]\\
&=[2\sigma bc+t(Q_2c-R_2b)].
\end{aligned}
\tag{14}
\]

The factor two follows from $cb=-bc$. Modulo the complete space (11), this is exactly

\[
\boxed{\overline\kappa_a(B,C)=2\sigma bc\in\Lambda^5X.}
\tag{15}
\]

Write $b=b_V+b_W$ and $c=c_V+c_W$. Since cross products with either three-dimensional volume vanish,

\[
\sigma bc
=(v_1v_2v_3)b_Wc_W+(w_1w_2w_3)b_Vc_V.
\]

The two terms have distinct bidegrees. Thus the exact solvability locus is

\[
Y_a=\{(B,C)\in P_a^2:b_V\wedge c_V=0,\ b_W\wedge c_W=0\}.
\tag{16}
\]

Pairs of dependent vectors in a three-dimensional space form the cone of $3\times2$ matrices of rank at most one. Its dimension is four: the nonzero part is parameterized by a vector and a pair of scalars, with one scaling redundancy, while the remaining zero cases have smaller dimension. Hence the two independent conditions in (16) leave dimension $4+4=8$ in the twelve-dimensional $(b,c)$ space. The two free quadratic coefficients add thirty dimensions. Therefore

\[
\dim Y_a=38,\qquad \dim P_a^2=42,
\qquad \boxed{\eta(a)=4.}
\tag{17}
\]

This is the codimension of the actual secondary solvability locus. Although the values in (15) span the six-dimensional quotient (12), its zero locus has codimension four; the target dimension cannot be substituted for $\eta$.

For a concrete pair, choose

\[
B=\sigma v_1,\qquad C=\sigma v_2.
\tag{18}
\]

Both primary actions kill $a$, but their secondary value projects to

\[
2\sigma v_1v_2=2v_1v_2w_1w_2w_3\ne0.
\tag{19}
\]

Taking $E=0$, both primary entries and the direct odd entry vanish at $a$, while the actual secondary entry does not. Moreover no choice of $E\in Q$ can cancel (19), by (12). With new generators $x,y$ placed on the left, the literal identity fixing this sign is

\[
(\delta+x\sigma v_1+y\sigma v_2)
(t+xv_1+yv_2)
=2xy\sigma v_1v_2.
\tag{20}
\]

Here the two adjacent parenthesized expressions in (20) are multiplied. This exhibits the secondary exclusion of this particular bottom class; it is not a claim that the chosen full stack is injective on every bottom class.

## Relative-product term and scope

Use the accepted definitions $F_a=\ker f_a^*$ and $J_a=\ker g_a^*$. Literal multiplication by $t$ on (4) gives

\[
F_a=\mathbf Ct.
\]

In degree three,

\[
H^3(A,\delta)
=\ker(\sigma:\Lambda^3X\to\Lambda^6X)\oplus tX,
\]

with no incoming image. Its literal product with $t$ vanishes exactly on $tX$, so $J_a=tX$. For $B\in P_a$, the product with $F_a$ is already a boundary by definition. For $E=\lambda\sigma+t z\in Q_a$ and $tw\in J_a$,

\[
E(tw)=\lambda t\sigma w=\delta(\lambda w),
\]

which is a boundary in (7). Both terms of the accepted relative-product space therefore vanish:

\[
\boxed{\mathcal C_a=0.}
\tag{21}
\]

Thus $2\rho+\epsilon=37>u=10$ already exceeds the coarse threshold at this class, even without $\eta$. The example proves that the secondary contribution can survive every direct odd action in an actual good weighted block; it does not show that this contribution is necessary for the sufficient incidence inequality on this stratum. It proves neither an inequality over all projective bottom classes nor a new concentrating extension.

## Archive comparison

The complete reviewed [two-operator model](two-operator-model-progress.md), [cubic companion](two-operator-cubic-counterexample.md), and [whole-source review](two-operator-model-review.md) establish an intrinsic two-operator obstruction, but their smallest example does not itself give (17). For $D=abc$, $L_1=ab$, $L_2=ac$, its secondary operator on $H_D^1$ sends $b$ to $-ab$, $c$ to $-ac$, and $a$ to zero. On that source it is exactly multiplication by the ordinary linear coefficient $-a$. Appending a free exterior variable makes that old block even-dimensional and good, but leaves these secondary values in the direct $E$ image.

The quotient defining joint two-operator nonformality is therefore different from the quotient by all direct $E$ actions used here. The present weighted example proves the stronger survival statement at a bottom class, using $t^2=0$: direct odd actions on $[t]$ retain a factor of $t$, whereas (19) has none. No broader nearby classification is asserted.

## Source binding

All sources below were read completely at the displayed hashes. The two-variable criterion and its review were also read in the preceding common-kernel task, at unchanged hashes `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` and `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1`.

| Source or review in `msg/` | SHA-256 |
| --- | --- |
| `two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `two-variable-mixed-incidence-review.md` | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| `two-operator-model-progress.md` | `6f0b45c937f5792eb91ee9f09476db438c5f2cfbf61396b7f13dd31490498d4e` |
| `two-operator-cubic-counterexample.md` | `3696b0a42fda332d5694a8cb0fa03df977d52a0d946841ecc776b9a733281418` |
| `two-operator-model-review.md` | `4dd9f5ddf90950fe24eb3bc816717362a7375dc4ca9762e0038bfc7ab19ca1ae` |

The source requires an uninvolved complete review before its new example is promoted as accepted. No existing frozen source, review, certificate, or aggregate was changed.
