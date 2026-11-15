# Hyperbolic extension of the actual quadratic action

Date: 2026-11-15. Status: the actual degeneration, free-pair power criterion, generic centered-power theorem in the triangular range, exact first-power rank, and joint interior minor below have complete derivations, pending independent review. They retain the mixed-coefficient corrections. All-dimension centered-power injection and RC remain unresolved.

The [entry](../ENTRY.md) was reread in full. The input is the simultaneous module identification in [central-exterior-action.md](central-exterior-action.md). The present construction allows the lower quadratic to use the entire quotient body; it is not confined to another small exterior carrier. No finite physical instance, numerical rank, or independently chosen matrix action is used.

## The actual transferred quadratic

Write $W=K\oplus U$, where $K=\langle u,v\rangle$, and let $c\in\Lambda^qW$. Put $c_0=c\bmod K$ and $T=H_{c_0}$. On the central band supplied by the cited theorem, the actual cohomology is simultaneously identified with

$$
\mathcal N=\Lambda K\otimes T,
$$

with its ordinary $K$-action. Every mixed component of $c$ remains in the finite transferred inclusion $I'$ and projection $P'$.

Choose an actual lower-body quadratic $\overline\beta\in\Lambda^2U$, and let $B$ denote its induced multiplication on $T$. The transferred action of the same quadratic on $H_c$ is

$$
\Gamma=P'\,m_{\overline\beta}\,I'
=\Gamma_0+\Gamma_1+\Gamma_2,
\tag{1}
$$

where $\Gamma_i$ raises $K$-degree by $i$ and

$$
\Gamma_0=1\otimes B.
$$

Indeed every correction to $I'$ or $P'$ increases $K$-degree, while the original quadratic preserves it. Terms of increment greater than two vanish. The decomposition retains the complete primitive corrections $\Gamma_1,\Gamma_2$; they are not set to zero.

Both the transfer and the original quadratic action are $\Lambda K$-linear of even parity. Thus (1) represents the actual operator in every band degree, simultaneously. Its compositions represent powers of that same actual quadratic whenever the intermediate degrees stay in the band.

## A positive degeneration

Let $A=m_{uv}$ on $\mathcal N$, and choose the actual quadratic family

$$
\beta_\tau=uv+\tau^2\overline\beta\in\Lambda^2W.
$$

Its transferred action is $A+\tau^2\Gamma$. For $\tau\ne0$, let $G_\tau$ multiply the $K$-degree-$r$ component by $\tau^{-r}$. Then

$$
\boxed{\tau^{-2}G_\tau^{-1}(A+\tau^2\Gamma)G_\tau
=A+\Gamma_0+\tau\Gamma_1+\tau^2\Gamma_2.}
\tag{2}
$$

The right side is polynomial at $\tau=0$ and has limit

$$
L=A+1\otimes B.
\tag{3}
$$

This is a degeneration of the action of actual quadratic coefficients with the body coefficient $c$ fixed. The changes of basis in (2) are used only for rank comparison; the displayed coefficient family remains $uv+\tau^2\overline\beta$.

If the whole degree interval $[j,j+2a]$ stays in the central band, taking powers in (2) gives

$$
\boxed{\operatorname{rank}(\beta_\tau^a:H_c^j\to H_c^{j+2a})
\ge\operatorname{rank}(L^a:\mathcal N^j\to\mathcal N^{j+2a})
\quad\text{for generic }\tau.}
\tag{4}
$$

A nonzero minor at $\tau=0$ on the right remains a nonzero polynomial minor for generic $\tau$, and (2) preserves rank away from zero. Finitely many such degreewise statements can be imposed using one common nonempty parameter open. The conclusion is a lower bound, since the retained corrections can increase rank.

## Complete free-pair power criterion

The even operators $A$ and $B$ commute, and $A^2=0$. Therefore

$$
L^a=B^a+aAB^{a-1}.
\tag{5}
$$

In total degree $j$, write a source as

$$
x+uy+vz+uv\,w,
\qquad
x\in T^j,\quad y,z\in T^{j-1},\quad w\in T^{j-2}.
$$

The complete kernel equations are

$$
\begin{aligned}
B^a x&=0,\\
B^a y=B^a z&=0,\\
aB^{a-1}x+B^a w&=0.
\end{aligned}
\tag{6}
$$

Consequently $L^a$ is injective if the following three actual lower-body maps are injective:

$$
\boxed{\begin{aligned}
B^{a-1}&:T^j\longrightarrow T^{j+2a-2},\\
B^a&:T^{j-1}\longrightarrow T^{j+2a-1},\\
B^{a+1}&:T^{j-2}\longrightarrow T^{j+2a}.
\end{aligned}}
\tag{7}
$$

Indeed the middle line kills $y,z$. Applying $B$ to the last equation of (6), and using its first equation, gives $B^{a+1}w=0$, hence $w=0$. The first map in (7) then kills $x$. For $a=1$, its power-zero map is the identity.

For odd bodies of dimensions $2p+1$ and $2p-1$, set $j=p-a$. Then (7) is precisely the triple of lower centered powers $a-1,a,a+1$, centered at the lower-body parameter $p-1$. If the quotient body is concentrated, the generic two-plane band is

$$
[p-h+2,p+h-1],\qquad q=2h+1.
$$

The interval from $p-a$ to $p+a$ lies in that band whenever

$$
\boxed{1\le a\le h-2.}
\tag{8}
$$

Thus (7), (8), and (4) give an actual two-dimensional propagation of centered-power injection in that range. The edge power $a=h-1$ starts one degree below this free band. The subsequent [target-boundary extension](target-boundary-extension.md) includes it by retaining the outgoing source equation and using the absence of an incoming target boundary. The first actual target-boundary obstruction is $a=h$; no contraction across it is assumed.

The three hypotheses in (7) concern one common $\overline\beta$. When each is known on a nonempty open of the same actual quadratic coefficient space for a fixed quotient body, their opens intersect. If the quotient body also varies, one must similarly use their common open in the actual body/quadratic parameter space. The criterion does not assert those nonempty opens without a separate input.

## A generic triangular range

The companion [stronger symplectic-power seed](symplectic-power-range.md) proves the following actual seed in dimension $2q+3$: for full generic $c$ and a maximal-rank quadratic $\beta$, the maps

$$
\beta^a:H_c^{q+1-a}\longrightarrow H_c^{q+1+a}
$$

are injective for $a\ge2$ when $q\ge3a+1$, together with the retained first-power seed for every odd $q\ge5$. The [exact evaluation minimum](primitive-highest-evaluation-rank.md) and the full incidence comparison supply this stronger range without changing the target boundary test. The derivation remains pending independent review. Put

$$
m=\left\lfloor\frac{q-1}{3}\right\rfloor.
$$

Intersecting the finite seed opens gives all powers $1\le a\le m$ for one common generic pair at $p_0=q+1$. The hyperbolic extension now proves

$$
\boxed{\begin{gathered}
q\ge5\text{ odd},\qquad p\ge q+1,\qquad a\ge1,
\qquad p+a\le q+1+m\\
\Longrightarrow\quad
\beta^a:H_c^{p-a}\longrightarrow H_c^{p+a}
\text{ is injective for generic actual }(c,\beta)
\text{ on }\dim W=2p+1.
\end{gathered}}
\tag{8a}
$$

The generic quadratic may be required to have maximal exterior rank $2p$.

To prove (8a), induct on $t=p-(q+1)$. At $t=0$ it is the seed. At $t>0$, the three required lower powers in (7) have exponents $a-1,a,a+1\le m-t+1$ and are available simultaneously at parameter $p-1$; power zero is the identity. Every genuinely new step has $a\le m-1\le h-2$, so (8) applies. If $\overline\beta$ has maximal rank on the odd-dimensional quotient, then $uv+\tau^2\overline\beta$ has maximal rank $2p$ for every $\tau\ne0$. Equation (4) supplies the required actual witness, and openness transfers it to the full pair space. The finitely many powers at each step again share a common open.

The concentration used in the central band is already available here. The accepted [first-failure reduction](../../syk-r-charge-concentration-3/output/RESULT.md#first-failure-and-actual-induction) puts any first generic failure at $N\ge3q+3$. Every body and quotient in the triangle is smaller: $p\le q+m$ gives $2p+1\le2q+2m+1<3q+3$. Thus the induction does not assume the all-dimension RC conclusion it seeks to support.

In particular, for every odd $q\ge7$, (8a) gives first-power injection at $p=q+2$, in body dimension $2q+5$. More generally it propagates first-power injection through $p=q+m$, while retaining the higher powers at the preceding diagonal positions. This is a theorem about additional quadratic actions inside a known concentration range, not a new RC parameter range.

Beyond the triangle, the recursive proof asks for higher seed powers. The subsequent target-boundary theorem extends the propagation criterion through $a=h-1$, but $a=h$ still has a genuine incoming target image. Higher seed powers and that endpoint boundary remain separate obligations.

## Exact first-power rank

For $a=1$, the coupled even block of $L$ is

$$
\begin{pmatrix}B&0\\I&B\end{pmatrix}:
T^j\oplus T^{j-2}\longrightarrow T^{j+2}\oplus T^j.
$$

Pivot on the displayed identity. Subtracting the corresponding first-source correction from the second source leaves the induced map $-B^2:T^{j-2}\to T^{j+2}$ in the remaining target. The two odd $K$-degree copies are independent copies of $B:T^{j-1}\to T^{j+1}$. Hence

$$
\boxed{\operatorname{rank}L|_{\mathcal N^j}
=\dim T^j
+2\operatorname{rank}(B:T^{j-1}\to T^{j+1})
+\operatorname{rank}(B^2:T^{j-2}\to T^{j+2}).}
\tag{9}
$$

This exact rank is a generic lower bound for the actual $\beta_\tau$ action by (4). At $j=p-1$, it includes the former decomposable rank $\dim T^{p-1}$ and retains both additional lower-body responses. In particular, if the lower centered powers one and two are injective, the right side equals $\dim H_c^{p-1}$ and supplies an injective actual quadratic witness upstairs.

The triangular theorem (8a) supplies those lower-power hypotheses in its stated range. Outside that range they remain a separate seed or induction requirement. Formula (9) itself is unconditional under the stated central-band model.

## Joint corner and deep-row minor

Suppose an actual quadratic $\beta$ has rank $R$ on

$$
H_c^{p-1}\longrightarrow H_c^{p+1}.
$$

For example, (9) supplies such a lower bound and a nonempty quadratic parameter open. Choosing $(q-1)/2$ diagonal alternating $2\times2$ blocks with entries $\beta$, and one zero row and column, gives an actual $C_{q-2}$ corner map $F$ of rank

$$
r_F=(q-1)R.
\tag{10}
$$

There is a precise rank addition to a complementary part of the full interior map. Write

$$
S=S_1\oplus S_{\ge2},\qquad
T=T_{\rm top}\oplus T_{\rm non},
$$

and fix all lower coefficients. The independent $C_{q-2}$ coefficient appears only in the $S_1\to T_{\rm top}$ corner. Let

$$
D=M_0|_{S_{\ge2}}\pmod{T_{\rm top}},\qquad r_D=\operatorname{rank}D.
$$

Choose an $r_F$-minor of $F$ and an $r_D$-minor of $D$. Their source columns lie in disjoint summands, and their target rows do as well. On their combined rows and columns, scaling the actual corner coefficient by $\lambda$ gives

$$
\begin{pmatrix}\lambda F_0+A_0&B_0\\C_0&D_0\end{pmatrix}.
$$

Its determinant has leading coefficient

$$
\lambda^{r_F}\det F_0\det D_0\ne0.
$$

Thus

$$
\boxed{\operatorname{rank}M\ge(q-1)R+
\operatorname{rank}\!\left[M_0:S_{\ge2}\longrightarrow T/T_{\rm top}\right]
\quad\text{for generic actual }C_{q-2}.}
\tag{11}
$$

The cross blocks $B_0,C_0$ remain in this determinant; they cannot cancel its leading coefficient. This is why the addition in (11) is valid. Adding the corner rank to an arbitrary previous rank of $M_0$ would not have this justification and is not asserted.

In the first-power range of (8a), one may take $R=\dim H_c^{p-1}$. The chosen corner then has exactly one auxiliary copy of $H_c^{p-1}$ in its kernel. For the complete generic interior matrix, (11) gives the concrete bound

$$
\boxed{\dim\ker M\le
\dim H_c^{p-1}
+\dim\ker\!\left[M_0:S_{\ge2}\longrightarrow T/T_{\rm top}\right].}
\tag{12}
$$

This is a bound on the full remaining dimension after a valid joint minor. It does not assert that a moving kernel has support in the one zero auxiliary row of the chosen corner witness.

Equations (4), (7), (9), and (11) give a positive mechanism linking a quotient quadratic action to the full actual interior matrix. The source dimensions, the genuine incoming-target endpoint, and any remaining source-repair kernel still require separate control. No unrestricted full-column rank follows from these formulas alone.
