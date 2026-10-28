# The actual last-coefficient boundary pencil

Date: 2026-10-28. Status: frozen. The exact pencil presentation, torsion criteria, first-Tate generation theorem, curvature, and partial-descent maps below are proved. They retain the smaller ordinary second homology. They do not prove saturation of the pencil image or remove the last parameter. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. The ordinary dual-number reduction and current generators in [koszul-critical-relation.md](koszul-critical-relation.md), equations (13)--(32), are accepted input. The pencil reduction does not require a full current presentation. The final first-Tate proposition uses the subsequently proved actual lift induction. No finite n enumeration or numerical rank calculation is used.

## Parameter and contraction

Put $x=a_1$, $t=a_n$, and $R'=\mathbb C[a_1,\ldots,a_{n-1}]$. Let

$$
\mathcal C=K(c_2,\ldots,c_n;R'),\qquad
c_r=\sum_{\substack{i+j=r\\i,j\ge1}}a_i a_j,
\qquad H=H(\mathcal C).
$$

The accepted secondary complex is

$$
\mathcal B=\mathcal B^\circ[t],\qquad
\mathcal B^\circ=\Lambda(e_1)\otimes H,
\qquad\delta=d+2tP,
\qquad P=H(\partial_{e_n}).
\tag{1}
$$

Here d is the induced differential at $t=0$, and P is extended as an odd operator across $e_1$. These are actual induced maps, satisfying

$$
d^2=P^2=0,\qquad dP+Pd=0.
\tag{2}
$$

With $\deg a_i=1$ and $\deg e_i=2$, d lowers homological and internal degree by one. P lowers homological degree by one and internal degree by two. The module to control is $M=H_1(\mathcal B,\delta)$, in internal degree $n+1$. The exact identification $a_0H_1(K)\simeq M$ adds one to that degree on return to ordinary homology.

## Kernel and image of the contraction

Define

$$
X_i=\ker(P:\mathcal B_i^\circ\to\mathcal B_{i-1}^\circ),\qquad
Y_i=\operatorname{im}(P:\mathcal B_{i+1}^\circ\to\mathcal B_i^\circ).
\tag{3}
$$

Both are d-complexes and $Y\subseteq X$. On them $d+2tP$ equals d. The quotient of $\mathcal B_i^\circ$ by $X_i$ identifies through P with $Y_{i-1}$, with differential $-d$. Hence

$$
0\longrightarrow X[t]\longrightarrow(\mathcal B^\circ[t],d+2tP)
\longrightarrow Y[1]\{2\}[t]\longrightarrow0.
\tag{4}
$$

The component of $Y[1]\{2\}$ in homological degree i and internal degree d is $Y_{i-1,d-2}$. This retains the internal shift of the contraction.

Put $F_i=H_i(Y,d)$ and $G_i=H_i(X,d)$. Let $j_i:F_i\to G_i$ be induced by inclusion. There is another actual map $\theta_i:F_i\to G_i$: for $dz=0$ in $Y_i$, choose $w\in\mathcal B_{i+1}^\circ$ with $Pw=z$ and set

$$
\theta_i[z]=[dw].
\tag{5}
$$

The expression belongs to X because $Pdw=-dPw=0$. Changes of lift or representative give d-boundaries in X. Thus it is the well-defined connecting map at $t=0$. The connecting map of (4) is exactly

$$
\boxed{\theta_i+2t j_i,}
\tag{6}
$$

since the full boundary of w is $dw+2tz$. The map $\theta_i$ raises internal degree by one, and $j_i$ preserves it.

## Exact presentation of the secondary first homology

The accepted representatives

$$
\eta_j=\sum_{r=1}^{j-1}(3r-2j)a_{j-r}e_r,
\qquad2\le j\le n,
$$

contain neither $e_n$ nor t. They belong to X and are d-cycles as classes in $\mathcal B^\circ$. Their images $\gamma_j$ generate M by the accepted finite BGK consequence. Therefore $G_1[t]\to M$ is onto. The long exact sequence of (4) gives the following complete reduction.

**Theorem.** For $F=F_1$ and $G=G_1$,

$$
\boxed{M\cong\operatorname{coker}
\bigl(\theta+2t j:F[t]\to G[t]\bigr).}
\tag{7}
$$

The displayed map has internal degree one: at degree d its source is $F[t]_{d-1}$ and its target is $G[t]_d$. All extra ordinary boundaries remain in F and $\theta$; (7) is not a declaration that the visible current relations are complete.

In particular,

$$
Y_1=P(\mathcal B_2^\circ)
=P(H_2(\mathcal C))+P(e_1H_1(\mathcal C)).
\tag{8}
$$

The known formulas $P\mu'_k=0$ for $k<n-2$ and $P\mu'_{n-2}=(n-2)x$ control only the second summand. They do not determine the smaller ordinary $H_2$ contribution.

The relation $\delta e_1=2x$ does imply $j_0=0$: $Y_0=P(H_1(\mathcal C))\subseteq xH_0(\mathcal C)$, and every such element is the d-boundary of an $e_1$ multiple in X. It supplies no analogous vanishing of $j=j_1$.

## Sufficient cancellation and its actual obstruction

If $j=0$, equation (7) is a polynomial extension and t is regular. More generally, suppose a degree-$-1$ operator $N:G\to G$, independent of t, satisfies

$$
\boxed{2j=N\theta.}
\tag{9}
$$

Then $\theta+2tj=(1+tN)\theta$. The internally graded vector spaces are bounded below, so N is locally nilpotent. The series $\sum_{r\ge0}(-tN)^r$ terminates on each homogeneous element and inverts $1+tN$. Hence M is isomorphic as a $\mathbb C[t]$-module to $(\operatorname{coker}\theta)[t]$ and is t-torsion-free.

An actual $R'$-linear N would preserve more structure, but a graded $\mathbb C$-linear N already gives a $\mathbb C[t]$-linear gauge. One sufficient condition to construct such an operator is

$$
\boxed{\ker\theta\subseteq\ker j.}
\tag{10}
$$

Then $N(\theta f)=2jf$ is well defined on $\operatorname{im}\theta$, and a graded vector-space complement extends N to G. Its degree makes it locally nilpotent. The exact sequence at $t=0$ identifies the missing compatibility as

$$
\boxed{\ker\theta=
\operatorname{im}\bigl(H_2(\mathcal B^\circ,d)
\xrightarrow{\ P\ }H_1(Y,d)\bigr).}
\tag{11}
$$

Thus (10) requires that the P-image of each actual degree-two d-homology class become a d-boundary inside X. Becoming a boundary on a later spectral-sequence page would not establish that condition.

## Exact torsion zigzag

Write $A(t)=\theta+2tj$. Since t is injective on the polynomial extensions of F and G, equation (7) gives

$$
\boxed{(0:_M t)=\{[2jf]:f\in\ker\theta\}.}
\tag{12}
$$

Indeed, if $tg(t)=A(t)f(t)$ and $f(t)=f_0+t f_1(t)$, the constant coefficient gives $\theta f_0=0$, and division by t in G[t] gives $g(t)=2jf_0+A(t)f_1(t)$. Conversely $t(2jf_0)=A(t)f_0$ for $f_0\in\ker\theta$.

The class $[2jf]$ is zero exactly when a finite sequence $h_0,\ldots,h_s\in F$ satisfies

$$
\boxed{
\theta h_0=2jf,\qquad
\theta h_i=-2jh_{i-1}\ (1\le i\le s),\qquad
jh_s=0.}
\tag{13}
$$

These are the coefficients of $A(t)\sum t^ih_i=2jf$. For f of internal degree d, $h_i$ has degree $d-1-i$. Boundedness below makes this a finite test in each degree. It does not by itself bound the torsion exponent of a class in M.

For the full power-torsion criterion, let $g(t)=\sum_\ell t^\ell g_\ell$ be homogeneous of degree d, with $g_\ell\in G_{d-\ell}$. Its class is killed by $t^k$ exactly when a finite sequence $f_i\in F_{d+k-1-i}$ satisfies

$$
\boxed{\theta f_i+2j f_{i-1}=g_{i-k}\qquad(i\ge0),}
\tag{14}
$$

where $f_{-1}=0$ and all coefficients outside their finite ranges are zero. The terminal equations include $jf_s=0$. The class is already zero exactly when the same system is solvable with $k=0$.

The critical ordinary torsion question takes $d=n+1$. Its exact remaining assertion is that every actual zigzag (14) with $k>0$ can be replaced by one with $k=0$ in that degree. This retains both the possible kernel of $\theta$ and the smaller $H_2$ in (8); it is not a test of fiber ranks.

## The first Tate extension and the descent obstruction

The subsequently proved [full current presentation](koszul-current-presentation.md) contains a stronger input than the presentation of ordinary $H_1$: its induction generates the actual relation module of the minimal first-syzygy map by the displayed $b_i\mu_j$ lifts and ordinary Koszul triples. This has the following consequence.

Adjoin even divided-power generators $s_1,\ldots,s_n$ to the original ordinary Koszul algebra K, with homological degree two, internal degree three, and $d_Ks_j=\mu_j$. In characteristic zero they may equivalently be treated as polynomial generators. Write this first Tate extension as $\mathcal T$.

For each current vector $P_w$ or $Q_w$, choose its saved constant-coefficient ordinary Koszul primitive $p_w$ or $q_w$ in $K_2$. The signs are fixed by $d_Kp_w=P_w(\mu)$ and $d_Kq_w=Q_w(\mu)$. Then

$$
\widehat P_w=P_w(s)-p_w,\qquad
\widehat Q_w=Q_w(s)-q_w
\tag{15}
$$

are actual cycles of $\mathcal T_2$, all of internal degree four.

**Proposition.** The classes in (15) generate $H_2(\mathcal T)$ over R.

**Proof.** In homological degrees two and three,

$$
\mathcal T_2=K_2\oplus\bigoplus_jR s_j,
\qquad
\mathcal T_3=K_3\oplus\bigoplus_jK_1s_j.
$$

The $2n-1$ current primitives give a constant complement in $K_2$ to the retained Koszul generators indexed by $2\le i<j\le n$. Indeed their projections to the redundant generators are independent: a dependence would express a nonzero constant combination of retained minimal quadratic syzygies through the linear syzygies, contradicting minimality of the accepted BGK first-syzygy module. Their number is the dimension of that complement. Replacing these primitive basis vectors by the cycles (15) splits the degree-two differential into the accepted minimal first-syzygy map and a zero map on the current cycles.

The full lift induction says that the kernel of the first summand is generated by projections of the actual $b_i\mu_j$ identities and ordinary triples. These are precisely projections of

$$
d_K(e_i s_j)=b_i s_j-e_i\mu_j,
\qquad d_K(K_3).
$$

Thus every degree-two cycle differs by a degree-three boundary from a combination of (15). This proves the proposition. It uses the actual lift induction, not the abstract fact that the ordinary $H_1$ presentation has linear current relations. $\square$

In particular $H_1(\mathcal T)=0$. Since $\mathcal T$ is degreewise free over R, the multiplication-$a_0$ homology sequence gives

$$
H_2(\mathcal T/a_0\mathcal T)
\cong H_2(\mathcal T)/a_0H_2(\mathcal T).
\tag{16}
$$

The reduced second homology is therefore still generated by the reduced current cycles. This does not yet say that $H_2(\mathcal B^\circ,d)$ in (11) is product-generated.

There is a concrete reason that the earlier two-layer homology argument cannot simply be applied to $\mathcal T$. Eliminating the regular Koszul pair for $a_0^2$, and writing $u=a_0$, gives a quasi-isomorphic algebra over $S[u]/(u^2)$ with differential

$$
D_0+uD_1,
\qquad
D_0e_r=c_r,\quad D_1e_r=2a_r,
\qquad
D_0s_j=\eta_j,\quad D_1s_j=j e_j.
\tag{17}
$$

Here $D_0$ has internal degree zero and $D_1$ has internal degree minus one. Although $D_0^2=0$ and $D_0D_1+D_1D_0=0$, the exact curvature is

$$
\boxed{D_1^2=\sum_{j=1}^n2j a_j\,\partial_{s_j}.}
\tag{18}
$$

The right side has homological degree minus two and internal degree minus two. It is compatible with $(D_0+uD_1)^2=0$ because $u^2=0$. It need not vanish after passage to $D_0$ homology: $D_0s_1=0$, whereas $D_1^2[s_1]=2[a_1]\ne0$ in $H_0(D_0)=S/(c_2,\ldots,c_n)$. Thus the induced $D_1$ on this first-Tate $D_0$ homology is not a differential. In particular the valid formula $a_0H_i(K)\cong H_i(\mathcal B,\delta)$ does not extend unchanged to $\mathcal T$.

Equations (15)--(18) locate the remaining descent requirement. The ordinary first-Tate relation source is generated in internal degree four, but passing to the secondary complex must retain the curvature (18), whose coefficients are the same weighted Euler terms appearing in $d_2\gamma_j=2j a_j$. Dropping that correction would erase precisely the product-transgression part in which last-variable torsion is still allowed. No generation or vanishing assertion for the actual source of (11) follows from (15) alone.

## The partial Tate bridge

The curvature in (18) can be avoided by adjoining generators for the actual first-coefficient image instead. Let

$$
\mathcal P=K\langle v_1,\ldots,v_n\rangle,
\qquad d_Kv_j=a_0\mu_j,
\qquad |v_j|=2,\quad\deg v_j=4.
\tag{19}
$$

Including $v_1$ adds a harmless closed secondary generator, since $a_0\mu_1$ is already an ordinary boundary. After eliminating $e_0$ over $S[u]/(u^2)$, the new generators satisfy $D_0v_j=0$ and $D_1v_j=\eta_j$. Although $D_1^2v_j=-j c_j$ at chain level, this is a $D_0$-boundary. Hence on $H(D_0)=\mathcal B\langle v_j\rangle$ the induced operator is a genuine differential with $\delta v_j=[\eta_j]_{d_0}$. This cycle represents $\gamma_j$ in the old secondary homology, and $\eta_1=0$. The same two-layer argument as for K now applies and gives

$$
\boxed{a_0H_2(\mathcal P)
\cong H_2(\mathcal B\langle v_j\rangle,\delta),}
\tag{20}
$$

with the usual internal-degree increase of one on the left. Thus the secondary first-Tate source has an actual ordinary realization; it is not obtained by dropping (18) from the full first Tate extension.

There are two compatible maps through homological degree three:

$$
\phi:\mathcal P\longrightarrow\mathcal T,
\quad\phi|_K=1,\quad\phi(v_j)=a_0s_j,
$$

$$
\psi:\mathcal T_{\le3}\longrightarrow\mathcal P_{\le3},
\quad\psi|_K=a_0,\quad
\psi(s_j)=v_j,\quad\psi(e_i s_j)=e_i v_j.
\tag{21}
$$

The first is a differential graded algebra map. The second is an R-linear chain map in the indicated range; its degree-three identity is $d(e_i v_j)=b_i v_j-a_0e_i\mu_j$. The maps have internal degrees zero and one respectively and satisfy

$$
\psi\phi=a_0\operatorname{id},\qquad
\phi\psi=a_0\operatorname{id}
\tag{22}
$$

through degree three. In particular the kernel of $H_2(\mathcal P)\to H_2(\mathcal T)$ is killed by $a_0$, and

$$
a_0H_2(\mathcal P)
=\psi\bigl(\operatorname{im}H_2(\phi)\bigr)
\subseteq\psi H_2(\mathcal T).
\tag{23}
$$

The containing module is generated by the explicit cycles $P_w(v)-a_0p_w$ and $Q_w(v)-a_0q_w$.

The image in (23) is also exact to describe. Put $A=R/I$, and let $\pi:H_2(\mathcal T)\to A^n$ record the $s_j$ coefficients modulo I. Then

$$
\boxed{\operatorname{im}H_2(\phi)=\pi^{-1}(a_0A^n).}
\tag{24}
$$

One inclusion follows from (21). Conversely, if the coefficient vector of a degree-two cycle is in $a_0A^n$, subtraction of boundaries $d(e_i s_j)$ makes that vector literally divisible by $a_0$ in $R^n$. The resulting cycle $w+\sum a_0f_js_j$ is the image of the actual cycle $w+\sum f_jv_j$ in $\mathcal P$. This proves (24).

Consequently replacing the inclusion (23) by generation by the $a_0$-multiples of the displayed current lifts would require a further divisibility statement. Equation (24) shows precisely where the first-coefficient colon remains: generation of $H_2(\mathcal T)$ does not automatically generate the inverse image of $a_0A^n$ by divisible generators.

## A genuine contraction on the full first Tate extension

The current-generation branch supplied the following chain operator; the formulas below fix its primitive and sign conventions. On $\mathcal T$, define

$$
\mathscr P=a_0\iota_{e_n}-n e_0\partial_{s_n}.
\tag{25}
$$

It has homological degree minus one and internal degree minus one. The equality $\iota_{e_n}\mu_n=n a_0$ and $d_K e_0=a_0^2$ give $d_K\mathscr P+\mathscr P d_K=0$. It is also the exact coefficient derivative $\partial_{a_n}d_K=2\mathscr P$ on $\mathcal T$.

The current primitives may be taken as

$$
p_w=\sum_{i<j,\ i+j=w}(j-i)e_i e_j,
\qquad
q_w=\frac12\sum_{i<j,\ i+j=w}ij(j-i)e_i e_j.
\tag{26}
$$

These are the coefficients of the saved current identities; the $q_w$ formula follows by using $w=i+j$ in their combination. Direct contraction, with no instance enumeration, gives

$$
\mathscr P\widehat P_w=0,\qquad
\mathscr P\widehat Q_w=0\quad(w\le n),\qquad
\mathscr P\widehat Q_{n+1}
=\frac{n(n-1)}2\mu_1.
\tag{27}
$$

For the last equality, the only relevant primitive term is $\frac12n(n-1)e_1e_n$, and the $s_n$ term has coefficient $(n-1)a_1$. Their contributions combine to $\frac12n(n-1)(a_0e_1-2a_1e_0)$. Thus the induced contraction of every second-homology generator is zero in $H_1(\mathcal T)$ with an explicit primitive.

This is compatible with the first-Tate generation theorem but does not resolve (24). On a degree-three boundary $d(e_n s_j)$, the contraction produces an $a_0s_j$ term in the next primitive. Removing that term is a divisibility assertion in the partial-Tate bridge, rather than a consequence of (27) alone.

## Remaining boundary

The kernel/image construction confines all higher-boundary dependence on $a_n$ to the exact pencil (7). It avoids the invalid change of the last current generator and does not divide by $a_1$.

Neither (9), (10), nor a terminating-zigzag theorem has been proved. In concrete terms, the unresolved compatibility is whether the image of $P$ on $H_2(\mathcal B^\circ,d)$ becomes zero in $H_1(X,d)$, or at least yields only terminating zigzags (13)--(14). The first-Tate consequence of the full current-presentation theorem identifies a controlled ordinary relation source, while (18) records the correction its descent must retain. Equations (20)--(24) provide an actual partial-Tate bridge and isolate its remaining first-coefficient divisibility condition. No equality replacing that colon or proof of critical torsion vanishing is claimed.
