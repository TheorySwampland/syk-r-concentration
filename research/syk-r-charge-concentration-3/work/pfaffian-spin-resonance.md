# An infinite resonance obstruction for the isotropic spin candidate

Date: 2026-10-28. Status: the explicit compound resonance, its promotion to nonzero first-wall cohomology for every body form, and the infinite parameter family below are proved. The conclusion concerns the fixed isotropic spin/body identification in [the three-span candidate](pfaffian-three-span.md). It does not cover arbitrary identifications of those two three-spaces, anisotropic coefficient rescalings, or independent two-form entries, and it is not a counterexample to generic R-charge concentration.

The unit [entry](../ENTRY.md) was reread in full. This note continues the actual operator analysis in [the spin compound note](pfaffian-spin-compound.md). It uses the exact [Gaussian chain comparison](pfaffian-third-residual.md); all higher Pfaffian normals and all incoming boundaries remain present. The separate [compound cokernel note](spin-compound-cokernel.md) identifies the corresponding new scalar-specialization Tor class. No finite parameter rank calculation is used.

## The fixed candidate

Put

$$
q=2h+1=2r-1,
\qquad U=\operatorname{Sym}^{2h}H,
\qquad Z=E\otimes H,
\qquad W=Z\oplus\mathbb Cz,
$$

where $H=\mathbb C^2$ and $E$ is symplectic of dimension $2r$. Thus $\dim U=q$ and $\dim W=4r+1=2q+3$. Write $a,b$ for a basis of $H$ and $e_i,f_i$ for a symplectic basis of $E$. Use the actual even forms

$$
\begin{aligned}
B_+&=\sum_i(e_i a)\wedge(f_i a),\\
B_-&=\sum_i(e_i b)\wedge(f_i b),\\
B_0&=\frac12\sum_i\bigl((e_i a)\wedge(f_i b)+(e_i b)\wedge(f_i a)\bigr).
\end{aligned}
\tag{1}
$$

For the standard generators $H_0,E_+,E_-$ of $\mathfrak{sl}_2$, with $[H_0,E_\pm]=\pm2E_\pm$ and $[E_+,E_-]=H_0$, let

$$
\Omega=\rho_h(B_0H_0+B_+E_+-B_-E_-).
\tag{2}
$$

An invariant symmetric form identifies $\rho_h(\mathfrak{sl}_2)$ with alternating matrices. If $\omega_U$ is the volume form and

$$
\mathcal B=\sum_{i<j}\Omega_{ij}\iota_j\iota_i,
\qquad
\Psi=\exp(\mathcal B)\omega_U,
\qquad
C=\eta+\Psi,
\tag{3}
$$

then $C\in\Lambda^q(U\oplus W)$ for every $\eta\in\Lambda^qW$. The identification (2), including the relative coefficients and signs, is fixed throughout. In particular, the theorem below is not asserted for $\sum_\epsilon t_\epsilon\rho_h(A_\epsilon)B_\epsilon$ with arbitrary independent $t_\epsilon$.

## A body channel with an exact quadratic relation

Let

$$
t_0=\bigwedge_{i=1}^{r-1}(e_i a)\wedge(e_i b)
\in\Lambda^{2r-2}Z,
\qquad
T_r=\langle\operatorname{Sp}(E)t_0\rangle.
\tag{4}
$$

The vector $t_0$ is an $\operatorname{Sp}(E)$ highest vector of weight $(2^{r-1},0)$ and is $\operatorname{SL}_2(H)$ invariant. Consequently $T_r$ is the irreducible module $V_{\operatorname{Sp}(E)}(2^{r-1},0)$, with trivial $\operatorname{SL}_2(H)$ action. This is the $(a,b,s)=(r-1,0,1)$ body channel, but its required multiplication identities follow directly from (4).

Every summand of a form $B_\epsilon$ involving an index $i<r$ vanishes when wedged with $t_0$. For the remaining index write

$$
x=e_ra,\quad y=f_ra,\quad z'=e_rb,\quad t=f_rb.
$$

The surviving forms are $B_+=xy$, $B_-=z't$, and $B_0=(xt-yz')/2$. Therefore

$$
B_+^2t_0=B_-^2t_0=B_0B_+t_0=B_0B_-t_0=0,
\qquad
B_+B_-t_0=-2B_0^2t_0,
\tag{5}
$$

and $B_0^2t_0=-xy z't\,t_0/2\ne0$. The forms (1) are $\operatorname{Sp}(E)$ invariant, so (5) holds on all of $T_r$. Irreducibility further shows that

$$
B_0^2:T_r\longrightarrow\Lambda^{2r+2}Z
\quad\text{is injective}.
\tag{6}
$$

## The second compound is a Casimir operator

For $v\wedge w\in\Lambda^2U$ and $t\in T_r$, equations (2) and (5) give the literal actual-form identity

$$
\begin{aligned}
(\Lambda^2\Omega)(v\wedge w\otimes t)
={}&\bigl(H_0v\wedge H_0w
+2E_+v\wedge E_-w
+2E_-v\wedge E_+w\bigr)\otimes B_0^2t.
\end{aligned}
\tag{7}
$$

For the normalization

$$
\mathcal C=\tfrac12H_0^2+E_+E_-+E_-E_+,
$$

the Casimir eigenvalue on spin $s$ is $2s(s+1)$. The bracket in (7) is the restriction to $\Lambda^2U$ of

$$
\mathcal C_{\mathrm{diag}}-\mathcal C\otimes1-1\otimes\mathcal C.
$$

The alternating Clebsch--Gordan decomposition is

$$
\Lambda^2(\operatorname{Sym}^{2h}H)
=\bigoplus_{\substack{1\le J\le2h-1\\J\ \mathrm{odd}}}
\operatorname{Sym}^{2J}H.
\tag{8}
$$

Thus the eigenvalue of the first factor of (7) on its spin-$J$ summand is

$$
2\bigl(J(J+1)-2h(h+1)\bigr).
\tag{9}
$$

Whenever $J$ is odd and

$$
J(J+1)=2h(h+1),
\tag{10}
$$

we obtain an actual ambient compound kernel

$$
\operatorname{Sym}^{2J}H\otimes T_r
\subseteq
\ker\bigl(\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}W
\longrightarrow
\Lambda^2U\otimes\Lambda^{q+3}W\bigr).
\tag{11}
$$

Fixed invariant duality and volume twists in the Gaussian matrix do not change this kernel. The scalar Pfaffian kernel does not explain (11): the nontrivial $\operatorname{Sp}(E)$ factor is a new specialization kernel, as recorded independently in [the compound cokernel note](spin-compound-cokernel.md).

## An infinite resonant sequence

Define integers $J_m,q_m$ by

$$
(2J_m+1)+q_m\sqrt2=(1+\sqrt2)^{4m+3},
\qquad m\ge1,
\tag{12}
$$

and put $h_m=(q_m-1)/2$, $r_m=h_m+1$. The norm is $-1$, so

$$
(2J_m+1)^2-2q_m^2=-1,
$$

which is exactly (10). The real coefficients of these powers are $3$ modulo $4$, and the $\sqrt2$ coefficients are odd. Hence $J_m$ is odd and $h_m$ is integral. The sequence starts at $q_1=169$, $h_1=84$, and is strictly increasing. For $h\ge2$ equation (10) implies $J\le2h-1$, because

$$
(2h-1)(2h)-2h(h+1)=2h(h-2)\ge0.
$$

Every pair (12) therefore supplies a summand allowed by (8). This is a uniform Pell family, not an enumeration of physical matrix ranks. The earlier Pell solution $q=5$ is not included in the cohomology conclusion below.

## The body channel is larger than the possible eta image

Let $D_r=\dim V_{\operatorname{Sp}_{2r}}(2^r)$, the primitive dimension already used in [the spin compound note](pfaffian-spin-compound.md). The Weyl product gives

$$
D_r=\frac{(r+1)(r+2)}2
\prod_{1\le v<u\le r}\frac{u+v+4}{u+v},
\qquad
\frac{D_{r+1}}{D_r}
=\frac{4(2r+3)(2r+5)}{(r+4)(r+5)}.
\tag{13}
$$

Changing the last highest-weight coordinate from $2$ to $0$ changes only its individual Weyl factor and the factors involving that coordinate. Consequently

$$
\begin{aligned}
\frac{\dim T_r}{D_r}
&=\frac13\prod_{t=2}^r
\frac{(t+1)(t+3)}{(t-1)(t+5)}\\
&=\frac{5r(r+1)}{(r+4)(r+5)}.
\end{aligned}
\tag{14}
$$

In particular,

$$
\frac{\dim T_{r+1}}{\dim T_r}
=\frac{4(r+2)(2r+3)(2r+5)}{r(r+5)(r+6)}>3.
\tag{15}
$$

For the final inequality, the numerator minus three times the denominator is $13r^3+63r^2+98r+120>0$. At $r=5$, formulas (13)--(14) give $\dim T_5=7865>\binom{21}{4}=5985$. Moreover, for every $r\ge5$,

$$
\frac{\binom{4r+5}{4}}{\binom{4r+1}{4}}
\le\left(\frac{4r+2}{4r-2}\right)^4
\le\left(\frac{11}{9}\right)^4<3.
$$

Together with (15), this proves the symbolic dimension inequality

$$
\boxed{\dim T_r>\binom{4r+1}{4}\qquad(r\ge5).}
\tag{16}
$$

For an arbitrary $\eta\in\Lambda^qW$, its action on $T_r\subset\Lambda^{q-1}W$ has target $\Lambda^{2q-1}W$. Since $\dim W=2q+3$, that target has dimension $\binom{4r+1}{4}$. Therefore

$$
\dim\ker(\eta\wedge-\,|_{T_r})
\ge\dim T_r-\binom{4r+1}{4}>0
\qquad(r\ge5).
\tag{17}
$$

No genericity assumption on $\eta$ is used here.

## Promotion to actual first-wall cohomology

The [Gaussian comparison](pfaffian-third-residual.md) identifies the full multiplication complex with a contractible pair and the interior complex

$$
\left(\bigoplus_{k=1}^{q-1}\Lambda^kU\otimes\Lambda W,
\ D_\eta+\mathcal N_\Omega\right).
\tag{18}
$$

This is an actual polynomial chain isomorphism after splitting the unit pair. On input of $U$ degree two, the compound formula has only its second-compound term. Hence every vector

$$
x\in\operatorname{Sym}^{2J}H\otimes
\ker(\eta\wedge-\,|_{T_r})
\tag{19}
$$

is a cycle of the entire interior differential: its $\eta$ term vanishes by construction, and its only Pfaffian term vanishes by (11). In particular, no omitted higher-normal row is needed to extend this cycle.

The physical degree of (19) is $2+(q-1)=q+1$. Its only incoming physical degree is one. In (18), the degree-one space is $U\otimes\Lambda^0W$. Its $\eta$ image has $U$ degree one, and its compound image has $U$ degree $q-1$. For $q\ge5$ neither image has $U$ degree two. Thus no nonzero vector in (19) is a boundary.

For completeness, the explicit original-complex representative is

$$
\widetilde x=x-\mathcal Bx.
\tag{20}
$$

Indeed, the unit-splitting functional on a $U$-degree-two vector is $\lambda(x)=[e^{2\mathcal B}x]_{U\text{-degree }0}=2\mathcal Bx$. Applying the original Gaussian chain map to $x-\lambda(x)1$ gives $e^{\mathcal B}(x-2\mathcal Bx)=x-\mathcal Bx$. This lift preserves physical degree and the cohomology injection proved above.

Combining (12), (17), and (19) proves the theorem:

> For every $m\ge1$, take the odd integer $q=q_m$ in (12), set $N=3q+3$, and use the fixed isotropic spin/body identification (1)--(3). For every $\eta\in\Lambda^qW$,
>
> $$
> \boxed{
> h_C^{q+1}\ \ge\
> (2J_m+1)\left(\dim T_{r_m}-\binom{4r_m+1}{4}\right)>0.}
> \tag{21}
> $$
>
> Thus this particular spin-body family cannot provide a first-wall vanishing witness for all odd $q$.

The first-wall point satisfies $N=3q+3>2(q+1)+q$. This is nevertheless only a restricted-family obstruction. It neither proves a defect for generic $C\in\Lambda^q\mathbb C^N$ nor excludes a different identification of the same body three-space with the spin matrices. It is compatible with the completed first-compound injection for generic $\eta$ when $q\ge7$: the obstruction lies in the second compound and survives every choice of $\eta$ at the resonant parameters.
