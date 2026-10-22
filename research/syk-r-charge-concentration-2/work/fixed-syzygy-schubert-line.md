# Fixed syzygy bundle on a Schubert line

Date: 2026-10-23. Author: Lacia research team. Status: exact global identification and line restriction; no bound on the remaining matrix-pencil nullity is proved. The unit entry was reread in full. No finite instance, numerical rank calculation, or enumeration was performed.

This note keeps one actual three-space $W=\langle\beta,h,u\rangle$ fixed on $T$, rather than choosing a different three-space after each quotient. Its result is an explicit pencil governing the generic quotient syzygies along a Schubert line. It also explains why intersecting all fixed stars, or using absence of untwisted global sections, does not establish the desired generic fiber bound.

## Global star identity

Let $\dim T=n=3q+1$, let $X=\operatorname{Gr}(2,T)$, and write $\mathcal S$ and $\mathcal Q$ for the tautological subbundle and quotient bundle. Assume the established hypotheses
\[
WW=0,\qquad \beta\in W,\qquad \dim W=3,
\]
and degree-$(q-1)$ injectivity of $\beta\bmod L$ for every two-plane $L$. In particular, $W\cap(L)=0$ for every such $L$. Put $r=q-2$ and
\[
\mathcal F_r
=\ker\left(W\otimes\Lambda^r\mathcal Q
\longrightarrow\Lambda^{q+r}\mathcal Q\right).
\]
The kernel is a coherent sheaf; generic fiber statements below are made on its constant-rank open set.

Multiplication by the top wedge of the tautological two-plane gives the intrinsic injection
\[
\boxed{\quad
\det\mathcal S\otimes\mathcal F_r
\hookrightarrow S_{r+2}(T,W)\otimes\mathcal O_X.
\quad}
\tag{1}
\]
Here $S_j(T,W)=\ker(W\otimes\Lambda^jT\to\Lambda^{q+j}T)$, and $r+2=q$. On a fiber $L=\langle x,y\rangle$, the actual quotient kernel is identified with
\[
S_{r+2}(T,W)\cap
\left[W\otimes xy\Lambda^rT\right].
\tag{2}
\]
Indeed, $xy\sum_i w_i a_i=0$ holds exactly when $\sum_i(w_i\bmod L)(a_i\bmod L)=0$. Multiplication by $xy$ identifies $\Lambda^r(T/L)$ with $xy\Lambda^rT$, so no representatives or boundary terms are lost. This proves both (1) and (2).

Since $\det\mathcal S=\mathcal O_X(-1)$, (1) has an elementary consequence that is independent of any desired rank bound:
\[
\boxed{H^0(X,\mathcal F_r(-1))=0.}
\tag{3}
\]
A section would map to one constant tensor in $S_{r+2}(T,W)$ belonging to every two-star in (2). The intersection of all these stars is zero when $r+2<n$: a nonzero coefficient monomial omits some coordinate, and a star containing that coordinate cannot contain the tensor. Thus the intersection test vanishes automatically. It does not measure the individual or generic dimensions in (2).

The canonical subspace $W\otimes W\subset S_q(T,W)$ also has zero intersection with each star in (2), since $W\cap(L)=0$. This removes that specified subspace from the star intersection; it does not control all of $S_q(T,W)$.

## Schubert line

Fix a flag $A_1\subset A_3\subset T$, with dimensions one and three, and let
\[
\ell=\{L:A_1\subset L\subset A_3\}\cong\mathbb P^1,
\qquad R=T/A_3.
\]
Choose a splitting. The restricted quotient bundle is
\[
\mathcal Q|_\ell\cong R\otimes\mathcal O_\ell\oplus\mathcal O_\ell(1).
\tag{4}
\]
Write $z$ for the last line factor. After homogeneous coordinates $[s:t]$ are chosen on $\ell$, every fixed generator has the form
\[
w_i|_\ell=w_{i,0}+z\eta_i(s,t),\qquad
\eta_i(s,t)=s\eta_{i,0}+t\eta_{i,1},
\tag{5}
\]
with $w_{i,0}\in\Lambda^qR$ and $\eta_{i,j}\in\Lambda^{q-1}R$. Terms involving both directions of $A_3/A_1$ disappear in its rank-one quotient. Thus the coefficients in (5) come from the same fixed $w_i$.

For a general flag, the $w_{i,0}$ are independent. First quotient by two vectors; the hypotheses retain $\dim W=3$. In that quotient, the family of lines dividing some nonzero element of $\mathbb P(W)$ has dimension at most $2+(q-1)=q+1$: for any nonzero $q$-form its linear-factor space has dimension at most $q$. Since $q+1<3q-2$, a general third quotient line avoids this family. Also $\beta_R$ injects in degree $q-2$, by lifting a putative annihilator through the remaining line to degree $q-1$ on a two-plane quotient.

Use the same three generator labels to define constant maps
\[
M_j:W\otimes\Lambda^jR\longrightarrow\Lambda^{q+j}R,
\qquad M_j((a_i))=\sum_iw_{i,0}a_i,
\]
and write $Z_j=\ker M_j$, $C_j=\operatorname{coker}M_j$. Under (4), the degree-$r$ multiplication map restricted to $\ell$ is exactly
\[
\boxed{\qquad
\begin{pmatrix}
M_r&0\\
N_r(s,t)&-M_{r-1}
\end{pmatrix},
\qquad
N_r(s,t)((a_i))=\sum_i\eta_i(s,t)a_i.
\qquad}
\tag{6}
\]
The columns have twists $\mathcal O$ and $\mathcal O(1)$, respectively. The minus sign follows from moving the degree-$q$ odd form $w_{i,0}$ past $z$.

Let
\[
P(s,t):Z_r\longrightarrow C_{r-1},
\qquad P(s,t)=\left.N_r(s,t)\right|_{Z_r}\bmod\operatorname{im}M_{r-1}.
\tag{7}
\]
This is an actual linear matrix pencil, with all three generators and their first transverse coefficients retained. If $\mathcal K_{r,\ell}$ denotes the kernel sheaf of the restricted bundle map in (6), then
\[
0\longrightarrow Z_{r-1}\otimes\mathcal O_\ell(1)
\longrightarrow\mathcal K_{r,\ell}
\longrightarrow\ker\left(P:Z_r\otimes\mathcal O_\ell
\to C_{r-1}\otimes\mathcal O_\ell(1)\right)
\longrightarrow0
\tag{8}
\]
is exact and splits noncanonically. To see the splitting, choose a constant complement to $\ker M_{r-1}$ and invert $M_{r-1}$ on its constant image. For a section $a$ of the last kernel, this inverse gives the unique complementary coefficient $b$ solving $M_{r-1}b=N_r(s,t)a$.

The kernel sheaf after restriction need not equal the pullback of $\mathcal F_r$ at rank-jump points. On a general line and its constant-rank open set they agree, which is all that is required for the following generic-fiber identity:
\[
\boxed{\quad
\operatorname{rank}_{\mathrm{gen}}\mathcal F_r
=s_{r-1}(R,W_R)+\operatorname{nullity}_{\mathbb C(s/t)}P(s,t).
\quad}
\tag{9}
\]

In particular, it would suffice to find one flag for which
\[
s_{r-1}(R,W_R)=0
\quad\text{and}\quad P(s,t)\text{ is generically injective}.
\tag{10}
\]
Then one point on that Schubert line has zero quotient syzygy space, hence the generic fiber on $X$ is zero. For the quantitative version, use the new [conormal cross-product cap](conormal-cross-product-cap.md) as an additional input: every moving quotient has $\dim\operatorname{Ann}(\beta)^q<M/5$, where $M=\binom{3q+1}q$. Combining that cap with the [two-plane filtration](two-plane-syzygy-filtration.md#required-adjacent-degree-bound) gives the sufficient one-line criterion
\[
\boxed{\quad
\lambda\bigl(s_{r-1}(R,W_R)+\nu_\ell\bigr)<\Delta_{\mathrm{new}},
\quad
\lambda=2+\frac{q-2}{2q+2},\quad
\nu_\ell=\operatorname{nullity}_{\mathbb C(s/t)}P(s,t),
\quad}
\tag{10a}
\]
where
\[
\Delta_{\mathrm{new}}
=2e-2K_q-\frac{2M}{5}-5n+4,
\qquad
e=\binom{3q+1}{q-1},\quad K_q=\binom{3q-1}{q-1}.
\]
The new margin is asymptotic to $7M/45$. Finding even one flag satisfying (10a) is sufficient, since generic kernel dimension on $X$ is no larger than the generic dimension along that line. Neither the cap nor (9) is asserted to prove this pencil-rank inequality.

The subsequent [shadow cap](conormal-shadow-cap.md) strengthens (10a) for odd $q\ge51$ by replacing $M/5$ with $T_q=M-\binom{3q-1}{q+1}$. Under the same strong quotient hypotheses, for odd $q\ge53$ it is sufficient to find one flag with
\[
s_{r-1}(R,W_R)+\nu_\ell
\le\binom{3q-1}{q-2}.
\tag{10b}
\]
This requires only two-thirds of the full three-generator source rank on one quotient. The exact threshold and the retained linear costs are proved in the shadow note. The pencil bound (10b) remains unproved.

## Global section barrier

The last kernel in (8) is a vector bundle on $\mathbb P^1$ contained in a trivial bundle. By the [splitting theorem for bundles on the projective line](https://math.berkeley.edu/~nadler/grothendieck.classification.pdf), it has the form
\[
\ker P\cong\bigoplus_j\mathcal O_\ell(-a_j),\qquad a_j\ge0.
\tag{11}
\]
Its constant sections are exactly $\ker P(1,0)\cap\ker P(0,1)$. These sections see the summands with $a_j=0$; summands with $a_j>0$ contribute to the generic fiber and have no global sections. Thus neither a zero intersection of fixed kernels nor absence of global sections proves zero generic nullity for the actual pencil (7).

The constant-star intersection along this same line is also exact:
\[
\bigcap_{L\in\ell}
\left(S_q(T,W)\cap[W\otimes(\det L)\Lambda^{q-2}T]\right)
\cong (\det A_3)\otimes Z_{q-3}.
\tag{12}
\]
The intersection of the stars for $L=\langle x,y\rangle$ and $L'=\langle x,z\rangle$ is the three-star $xyz\Lambda^{q-3}T$. Its syzygy condition is precisely the quotient relation on $R$. Equation (12) corresponds to the $Z_{r-1}\otimes\mathcal O(1)$ term in (8) after twisting by $\mathcal O(-1)$. It misses all the moving negative-degree summands from (11).

The established $S_1(T,W)=0$ and ideal-power staircase do not presently bound the generic nullity or the integers $a_j$ of (7). They constrain the fixed generators and specified cycle supports, while (7) couples their actual transverse coefficients to the higher syzygy spaces $Z_r,Z_{r-1}$. Dropping those transverse coefficients would lose the fixed-$W$ compatibility under investigation. Equations (7)–(10) give a concrete one-line rank target; no proof of that target is supplied here.

The subsequent [conormal shadow cap](conormal-shadow-cap.md) weakens the required target, for $q\ge53$, to $s_{q-2}(T/L,W_L)\le D$, where $D=\binom{3q-1}{q-2}$. In (9), the distinguished coefficient $\beta_R$ already injects in degree $q-3$, so $s_{q-3}(R,W_R)\le2\binom{3q-2}{q-3}=\frac{2(q-2)}{3q-1}D$. Consequently it now suffices to find one Schubert line with $\nu_\ell\le\frac{q+3}{3q-1}D$; full pencil injectivity is unnecessary. The positive $\mathcal O(1)$ contribution in (8) is therefore below two thirds of the new allowance, leaving more than one third for the actual moving pencil kernel. Neither the six-plane gap nor the absence of linear syzygies bounds that remaining nullity in this argument. The criterion is still for the same fixed generators and does not follow from excluding the pointwise two-factor construction.

## Constant-relation lifting obstruction

There is an exact exterior interpretation already for a degree-zero pencil relation, but it involves an additional high-degree obstruction. Write
\[
T/A_1=R\oplus\langle x,y\rangle,\qquad
w_i=b_i+xc_i+yd_i+xye_i,
\]
where the exterior degrees of $b_i,c_i,d_i,e_i$ are $q,q-1,q-1,q-2$. Put $N_0(a)=\sum_i c_i a_i$ and $N_1(a)=\sum_i d_i a_i$. For $a\in H^0(\ker P)=\ker P(1,0)\cap\ker P(0,1)$, choose actual primitives
\[
M_{r-1}p=N_0(a),\qquad M_{r-1}t=N_1(a).
\]
The remaining coefficient in $\sum_iw_i(a_i+xp_i+yt_i)$ is $xy\Omega$, where
\[
\Omega=\sum_i(e_i a_i+c_i t_i-d_i p_i)
\in\Lambda^{q+r-2}R.
\]
The coefficient identities in $W^2=0$ give $b_k\Omega=0$ for every $k$. Indeed, they give $b_kc_i=b_ic_k$, $b_kd_i=b_id_k$, and $b_ke_i=b_ie_k-c_kd_i+d_kc_i$; substitution cancels the two primitive equations. Changing the primitives changes $\Omega$ by $N_0Z_{r-1}+N_1Z_{r-1}$. Consequently there is a canonical linear obstruction map
\[
H^0(\ker P)\longrightarrow
\frac{\operatorname{Ann}(W_R)^{q+r-2}}
{W_R\Lambda^{r-2}R+N_0Z_{r-1}+N_1Z_{r-1}}.
\]
Its kernel consists exactly of the constant relations that lift to actual degree-$r$ coefficient syzygies on $T/A_1$: the final correction is $xyv_i$ with $M_{r-2}v=-\Omega$, after adjusting primitives. All denominator terms lie in the displayed common annihilator, again by $W_R^2=0$ and the first transverse identities.

For $r=q-2$, this obstruction has exterior degree $2q-4$. Top duality on $\dim R=3q-2$ identifies its ambient common-annihilator space with $(\operatorname{coker}M_2)^*$, where $M_2:W_R\otimes\Lambda^2R\to\Lambda^{q+2}R$. It is a **cokernel**, so an exclusion of quadratic coefficient syzygies or of quadratic annihilator columns does not make it vanish. Neither this obstruction space nor the actual liftable syzygies are bounded here. This gives no bound on the short-index count below, but retains the exact fixed-$W$ compatibility that such a bound must use.

## Short polynomial relation

There is a further exact reduction: only the short polynomial kernel relations of the pencil need an additional bound. Write its splitting (11) as

$$
\ker P=\bigoplus_{i=1}^{\nu_\ell}\mathcal O(-a_i),\qquad
j_d=\#\{i:a_i=d\}\quad(d=0,1,2),\qquad
J_\ell=3j_0+2j_1+j_2.
$$

The integer $a_i$ is the degree of the corresponding minimal homogeneous polynomial kernel generator. Let $\mathcal I$ be the image sheaf of $P$. It is a vector bundle on the projective line, and the exact sequence

$$
0\longrightarrow\ker P\longrightarrow Z_r\otimes\mathcal O
\longrightarrow\mathcal I\longrightarrow0
$$

gives $\deg\mathcal I=\sum_i a_i$ and $\operatorname{rank}\mathcal I=\dim Z_r-\nu_\ell$. Since $\mathcal I\hookrightarrow C_{r-1}\otimes\mathcal O(1)$, every line summand of $\mathcal I$ has degree at most one. Consequently

$$
\sum_i(a_i+1)\le\dim Z_r,
\qquad
4\nu_\ell\le\dim Z_r+J_\ell.
\tag{13}
$$

The second inequality charges three extra units for $a_i=0$, two for $a_i=1$, one for $a_i=2$, and none for larger indices. It does not assume that the pointwise pencil rank is constant.

The injectivity of $\beta_R$ through degree $r=q-2$ already proved above gives

$$
\dim Z_r\le2\binom{3q-2}{q-2}
=\frac{2(2q+1)}{3q-1}D,
\qquad
\dim Z_{r-1}\le\frac{2(q-2)}{3q-1}D.
$$

Combining these inequalities with (9) and (13) proves

$$
\boxed{\qquad
s_{q-2}(T/L,W_L)_{\mathrm{gen},\ell}
\le D-\frac{5D}{2(3q-1)}+\frac{J_\ell}{4}.
\qquad}
\tag{14}
$$

In particular, under the shadow-cap and strong-gap hypotheses, for odd $q\ge53$ it is sufficient to find one flag with

$$
\boxed{\qquad
3j_0+2j_1+j_2\le\frac{10}{3q-1}\binom{3q-1}{q-2}.
\qquad}
\tag{15}
$$

If all minimal kernel degrees are at least three, (15) holds automatically. More generally it permits the indicated number of short relations; their complete absence is unnecessary. Thus higher-degree moving kernel generators cannot alone defeat the new sufficient rank bound.

The weighted count is one concrete section dimension:

$$
J_\ell=h^0\bigl(\ell,(\ker P)(2)\bigr)=\dim\ker\Theta_2,
\tag{16}
$$

where, writing $P(s,t)=sP_0+tP_1$,

$$
\Theta_2:Z_r^3\longrightarrow C_{r-1}^4,
\qquad
\begin{pmatrix}a_0\\a_1\\a_2\end{pmatrix}
\longmapsto
\begin{pmatrix}
P_0a_0\\
P_1a_0+P_0a_1\\
P_1a_1+P_0a_2\\
P_1a_2
\end{pmatrix}.
\tag{17}
$$

Indeed, these are precisely the coefficients of $P(s,t)(s^2a_0+st a_1+t^2a_2)$. Equations (15)–(17) reduce the sufficient condition to a rank bound for this single map, with every repeated occurrence of $P_0,P_1$ retained. Its nullity is upper semicontinuous on each flag open where the preceding spaces have constant dimensions. No independent replacement of the repeated blocks is permitted or used.

No estimate proving (15) for the actual fixed-generator pencil is established here. Its degree-zero, degree-one, and degree-two polynomial relations must still be controlled with their original transverse coefficients. These degrees refer to the Schubert-line coordinates, and cannot be identified with degrees of exterior coefficient forms without an additional argument.
