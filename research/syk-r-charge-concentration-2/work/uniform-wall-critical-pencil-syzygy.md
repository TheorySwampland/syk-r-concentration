# Critical pencil syzygy and extension rigidity

Date: 2026-10-20. Author: Lacia research team.

Status: new conditional exploratory deduction, not independently reviewed. This note assumes that the literal critical kernel has dimension two. It does not assert that a coefficient with this property exists at any specified interaction order. Under this assumption, it identifies the additional primary annihilator of a line class with an intrinsic syzygy quotient of the critical pencil. Its dimension cannot be reduced by varying the extension coefficient. A degeneration of the critical pencil gives an exact lower bound for that dimension.

The unit [entry](../ENTRY.md) was read in full. Only exterior-algebra arguments were used; no exterior matrix computation or new RC parameter is supplied. The result continues the [line-class construction](uniform-wall-line-class.md), with its hypotheses stated explicitly rather than inferred from a generic matrix model.

## Assumption

Work over \(\mathbb C\). Let \(q\ge3\) be odd, let \(\dim W=n=3q\), and choose

\[
\beta_0,\eta\in\Lambda^qW,\qquad
\beta_0\ne0,\qquad
\ker\!\left(\beta_0:\Lambda^qW\longrightarrow\Lambda^{2q}W\right)
=P:=\langle\beta_0,\eta\rangle,\qquad
\dim P=2.
\tag{1}
\]

Exterior products are written by juxtaposition. Cohomology means

\[
H_\alpha^j
=\ker(\alpha:\Lambda^jW\to\Lambda^{j+q}W)/
\alpha\Lambda^{j-q}W.
\]

Since \(q\) is odd, \(\beta_0^2=\eta^2=0\). Assumption (1) also gives \(\beta_0\eta=0\), so every product of two elements of \(P\) vanishes literally. Moreover,

\[
H_{\beta_0}^q=\mathbb C[\eta].
\tag{2}
\]

There is a parity restriction on (1). The pairing \(u,v\mapsto\operatorname{top}(\beta_0uv)\) on \(\Lambda^qW\) is alternating and has radical \(P\). Thus \(\binom{3q}{q}\) must be even. No existence conclusion is drawn from this necessary condition.

Put

\[
R=\Lambda^{q-1}W,\qquad
J_0=\{\iota_\xi\beta_0:\xi\in W^*\},\qquad
C=R/J_0,\qquad
D=H_{\beta_0}^{2q-1}.
\tag{3}
\]

The notation \(C\) denotes the coefficient quotient, not a cohomology group.

## Lower-degree injection

Assumption (1) forces multiplication by \(\beta_0\) to be injective in every degree \(0\le r<q\).

For completeness, if \(0\ne A\in\Lambda^rW\), multiplication by \(A\) satisfies the elementary bound

\[
\operatorname{rank}\!\left(
A:\Lambda^{q-r}W\longrightarrow\Lambda^qW
\right)\ge\binom{n-r}{q-r}.
\tag{4}
\]

Choose an \(r\)-dimensional coordinate subspace \(U\) for which the \(\Lambda^rU\) component of \(A\) is nonzero, and choose a complementary subspace \(Z\). The restriction of multiplication by \(A\) to \(\Lambda^{q-r}Z\), followed by projection to \(\Lambda^rU\otimes\Lambda^{q-r}Z\), is multiplication by that nonzero scalar component. Hence the restriction is injective, proving (4).

If \(\beta_0A=0\), the entire image in (4) lies in \(P\). For \(r<q\),

\[
\binom{3q-r}{q-r}\ge3q-r\ge2q+1>2,
\]

contradicting (1). In particular,

\[
\beta_0:R\longrightarrow\Lambda^{2q-1}W
\quad\text{is injective}.
\tag{5}
\]

Assumption (1) also forces \(\beta_0\) to be concise. If \(\iota_\xi\beta_0=0\) for some nonzero \(\xi\), then \(\beta_0\) is supported on \(U=\ker\xi\), of dimension \(3q-1\). The kernel of multiplication restricted to \(\Lambda^qU\) has dimension at least

\[
\begin{aligned}
\dim\Lambda^qU-\dim\Lambda^{2q}U
&=\binom{3q-1}{q}-\binom{3q-1}{q-1}\\
&=\binom{3q-1}{q-1}>2.
\end{aligned}
\]

This kernel lies in the kernel in (1), again a contradiction. Consequently

\[
\dim J_0=n,\qquad
c:=\dim C=\binom{3q}{q-1}-3q.
\tag{6}
\]

## Intrinsic syzygy quotient

Define

\[
S=\{(A,B)\in R^2:\eta A=\beta_0B\}.
\tag{7}
\]

The first projection \(S\to R\) is injective by (5). Its image consists precisely of the coefficients \(A\) for which \([A\eta]=0\) in \(D\); every such coefficient has a unique primitive \(B\).

The contraction sign is important. Since \(q\) is odd,

\[
0=\iota_\xi(\beta_0\eta)
=(\iota_\xi\beta_0)\eta-\beta_0(\iota_\xi\eta).
\tag{8}
\]

The form \(\iota_\xi\beta_0\) has even degree \(q-1\), so it commutes with \(\eta\). Thus

\[
C_{\mathrm{can}}
=\{(\iota_\xi\beta_0,\iota_\xi\eta):\xi\in W^*\}
\subset S.
\tag{9}
\]

Concision gives \(\dim C_{\mathrm{can}}=n\). Equation (8) also shows that multiplication by \(\eta\) induces a well-defined map

\[
T_\eta:C\longrightarrow D,\qquad
\bar A\longmapsto[A\eta].
\tag{10}
\]

Projection onto the first coordinate now induces the exact identification

\[
\boxed{\qquad
E(P):=S/C_{\mathrm{can}}\ \cong\ \ker T_\eta,
\qquad
e:=\dim E(P)=\dim S-n.
\qquad}
\tag{11}
\]

The quotient is intrinsic to the pencil. Indeed, \(S\) identifies with

\[
\mathcal S(P)
=\ker\!\left(P\otimes R\longrightarrow\Lambda^{2q-1}W\right)
\]

by \((A,B)\mapsto\eta\otimes A-\beta_0\otimes B\). The canonical subspace is the image of

\[
\Lambda^2P\otimes W^*\longrightarrow\mathcal S(P),\qquad
(u\wedge v)\otimes\xi
\longmapsto v\otimes\iota_\xi u-u\otimes\iota_\xi v.
\tag{12}
\]

This map takes values in the kernel because \(uv=0\) and \(q\) is odd, by the same calculation as (8). Changing the basis of \(P\) changes the coordinates of the syzygy pairs and the generator of \(\Lambda^2P\), but leaves the quotient of these two intrinsic subspaces unchanged. The concrete identification in (11) uses the chosen generators \(\beta_0,\eta\).

## Extension rigidity

Let \(\gamma\in R\) satisfy

\[
v_\gamma:=T_\eta(\bar\gamma)=[\gamma\eta]\ne0.
\tag{13}
\]

Equivalently, multiplication by \(\gamma\) is injective on the one-dimensional space \(H_{\beta_0}^q\). In particular, \(\gamma\notin J_0\).

Consider the additional annihilator quotient

\[
E_\gamma
=\{\bar A\in C:T_\eta(\bar A)\in\mathbb Cv_\gamma\}/\mathbb C\bar\gamma.
\tag{14}
\]

For each element of the numerator there is a unique scalar \(t\) with \(T_\eta(\bar A)=tv_\gamma\). Subtraction of \(t\bar\gamma\) gives a well-defined isomorphism

\[
\boxed{\qquad
E_\gamma\xrightarrow{\ \sim\ }\ker T_\eta,\qquad
[\bar A]\longmapsto\bar A-t\bar\gamma.
\qquad}
\tag{15}
\]

Surjectivity follows by taking \(t=0\); the kernel before quotienting is exactly \(\mathbb C\bar\gamma\). Equivalently, the numerator of (14) is the direct sum

\[
\ker T_\eta\oplus\mathbb C\bar\gamma.
\]

Therefore \(\dim E_\gamma=e\) for every allowed \(\gamma\). Varying \(\gamma\) cannot reduce this additional annihilator. The actual subspace in the moving quotient \(C/\mathbb C\bar\gamma\) can change, while its identification with \(\ker T_\eta\) and its dimension remain as above.

The existence of an allowed \(\gamma\) is itself conditional: it is equivalent to \(T_\eta\ne0\), or \(e<c\). This note proves neither that inequality nor the existence of a coefficient satisfying (1).

## Pencil degeneration

For a finite parameter \(t\in\mathbb C\), set

\[
\delta_t=\beta_0+t\eta,\qquad
a_t=\dim\ker(\delta_t:R\to\Lambda^{2q-1}W),\qquad
c_t=\dim\{\xi\in W^*:\iota_\xi\delta_t=0\}.
\tag{16}
\]

No regularity or concision of \(\delta_t\) is assumed. It is nonzero because \(\beta_0,\eta\) are independent. Since \(\delta_t\eta=0\), contraction as in (8) shows that the map

\[
T_{\eta,\delta_t}:R/J_{\delta_t}\longrightarrow H_{\delta_t}^{2q-1},
\qquad
\bar A\longmapsto[A\eta]
\tag{17}
\]

is well-defined, even at an exceptional member.

Use the fixed pair space \(S\) from (7) and define

\[
p_t:S\longrightarrow R,\qquad
p_t(A,B)=A+tB.
\tag{18}
\]

All of \(A,B,\gamma\) have even degree. Thus no interchange sign occurs in

\[
\eta(A+tB)=\beta_0B+t\eta B=\delta_tB.
\tag{19}
\]

Conversely, if \(\eta U=\delta_tV\), then

\[
\eta(U-tV)=\beta_0V,
\]

so \((U-tV,V)\in S\) maps to \(U\). Therefore

\[
\operatorname{im}p_t
=\{U\in R:[U\eta]=0\text{ in }H_{\delta_t}^{2q-1}\}.
\tag{20}
\]

Its kernel is

\[
\ker p_t=\{(-tB,B):\delta_tB=0\},
\qquad
\dim\ker p_t=a_t.
\tag{21}
\]

On the canonical subspace,

\[
p_t(\iota_\xi\beta_0,\iota_\xi\eta)=\iota_\xi\delta_t.
\]

Consequently \(p_t(C_{\mathrm{can}})=J_{\delta_t}\), and

\[
\dim(C_{\mathrm{can}}\cap\ker p_t)=c_t.
\tag{22}
\]

The parameterization of \(C_{\mathrm{can}}\) by \(W^*\) is injective because \(\beta_0\) is concise; this remains true even if \(\delta_t\) is not concise. Equations (20)–(22) prove

\[
\boxed{\qquad
\ker T_{\eta,\delta_t}
\cong S/(C_{\mathrm{can}}+\ker p_t),\qquad
\dim\ker T_{\eta,\delta_t}=e-a_t+c_t.
\qquad}
\tag{23}
\]

In particular,

\[
\boxed{\qquad e\ge a_t-c_t\qquad(t\in\mathbb C).\qquad}
\tag{24}
\]

At \(t=0\), both \(a_t\) and \(c_t\) vanish by (5) and concision. They also vanish on a nonempty open of the pencil, so the generic dimension in (23) is \(e\).

The member at infinity obeys the same dimension statement, with \(\delta_\infty=\eta\) and companion generator \(\beta_0\). Namely \(p_\infty(A,B)=B\) has image the coefficients killed by multiplication by \(\beta_0\) in \(H_\eta^{2q-1}\), kernel dimension \(a_\infty=\dim\ker(\eta:R\to\Lambda^{2q-1}W)\), and maps \(C_{\mathrm{can}}\) onto \(J_\eta\) with kernel dimension \(c_\infty\). Hence \(e\ge a_\infty-c_\infty\) as well.

A concise exceptional pencil member with an \(a_t\)-dimensional lower-degree annihilator forces at least \(a_t\) extra annihilator directions at the original coefficient. By (15), those directions persist in dimension for every allowed extension coefficient \(\gamma\). This is a conditional degeneration mechanism; no such exceptional member is constructed here.

## Seed primary rank

Take an allowed \(\gamma\), put

\[
V=W\oplus\mathbb Cx,\qquad
\beta=\beta_0+x\gamma,\qquad
a=[x\eta]\in H_\beta^{q+1}.
\tag{25}
\]

The lower gap of this seed follows directly from the present hypotheses. If \(j<q\), write a degree-\(j\) cycle as \(u+xv\). Its boundary equation has components

\[
\beta_0u=0,\qquad
\gamma u-\beta_0v=0,
\tag{26}
\]

where the minus sign comes from \(\beta_0x=-x\beta_0\). Lower-degree injection gives \(u=v=0\). At degree \(q\), the first equation gives \(u=s\beta_0+t\eta\). The cohomology class of the second equation in \(D\) is \(t[\gamma\eta]=0\), so \(t=0\) by (13). Equation (5) then gives \(v=s\gamma\). The original cycle is \(s\beta\), a boundary. Thus

\[
H_\beta^j=0\qquad(j\le q).
\tag{27}
\]

The class \(a\) is a cycle because \(\beta_0\eta=0\). It is nonzero: if \(x\eta=\beta(u+tx)\) for \(u\in W\), the component without \(x\) gives \(\beta_0u=0\), hence \(u=0\). The remaining equation would make \(\eta\) a multiple of \(\beta_0\).

Set

\[
T_x=x\Lambda^{q-2}W,\qquad
a_q=\dim T_x=\binom{3q}{q-2},\qquad
\mathcal A=\Lambda^{q-1}V/J_\beta.
\tag{28}
\]

The seed is concise and \(J_\beta\cap T_x=0\). Indeed, for \(\zeta\in W^*\), extended to kill \(x\), and a scalar \(b\),

\[
\iota_{\zeta+b x^*}\beta
=\iota_\zeta\beta_0+b\gamma-x\,\iota_\zeta\gamma.
\tag{29}
\]

If this contraction lies in \(T_x\), its component without \(x\) says \(\iota_\zeta\beta_0+b\gamma=0\). Since \(\gamma\notin J_0\), one has \(b=0\); concision of \(\beta_0\) then gives \(\zeta=0\). Projection onto \(R\) consequently gives an exact sequence

\[
0\longrightarrow T_x\longrightarrow\mathcal A
\longrightarrow C/\mathbb C\bar\gamma\longrightarrow0,
\qquad
\dim\mathcal A=a_q+c-1.
\tag{30}
\]

Universal contraction directions act trivially on cohomology, by contraction of a cycle equation, so primary evaluation is defined on \(\mathcal A\). A coefficient \(A_0+xA_1\) acts on \(a\) by

\[
(A_0+xA_1)(x\eta)=xA_0\eta.
\]

To test whether this is a boundary, write its possible primitive as \(b_0+xb_1\), with \(b_0\in\Lambda^qW\) and \(b_1\in R\). The equation

\[
xA_0\eta
=\beta(b_0+xb_1)
=\beta_0b_0+x(\gamma b_0-\beta_0b_1)
\tag{31}
\]

first forces \(b_0=s\beta_0+t\eta\), and then becomes

\[
A_0\eta=t\gamma\eta+\beta_0(s\gamma-b_1).
\tag{32}
\]

Conversely, any relation of the form \(A_0\eta=t\gamma\eta+\beta_0B\) yields (31) by taking \(b_0=t\eta\) and \(b_1=-B\). Thus (32) is an exact boundary criterion, with no replacement of the primitive space by a freely chosen quotient.

Let \(L_a\subset\mathcal A\) be the full primary annihilator of \(a\). Equations (14), (30), and (32) give

\[
0\longrightarrow T_x\longrightarrow L_a
\longrightarrow E_\gamma\longrightarrow0.
\tag{33}
\]

Combining this with (15) proves the exact formulas

\[
\boxed{\qquad
\dim L_a=a_q+e,\qquad
\sigma_1(a)=\dim\mathcal A-\dim L_a=c-1-e.
\qquad}
\tag{34}
\]

The first term \(a_q\) is the literal annihilator supplied by the factor \(x\). The additional term \(e\) is precisely the critical-pencil syzygy quotient. Formula (34) is independent of the allowed choice of \(\gamma\), even though the ambient primary quotient and its annihilator subspace move with that choice.

## Scope

The result separates two issues. The one-dimensional critical-cohomology hypothesis makes the extension problem rigid: every allowed \(\gamma\) leaves the same number \(e\) of additional primary annihilator directions. The intrinsic quotient (11) and the degeneration bound (24) describe that number using the actual exterior pencil.

An upper bound for \(e\) remains missing. The note neither constructs a coefficient satisfying (1), proves that an allowed \(\gamma\) exists, nor supplies the class-locus or primary-plane image bound needed for RC. Its conclusion is a conditional structural reduction and an exact mechanism by which exceptional pencil members force persistent additional annihilators.
