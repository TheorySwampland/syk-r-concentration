# Cancellation of the highest mixed coefficient in the volume normal

Date: 2026-11-15. Status: the exact chain identity and full-generic first-normal independence theorem below have complete derivations, pending independent review. They identify a correlation that remains after the highest mixed coefficient improves a necessary vector-action map. They do not prove or refute RC.

The [entry](../ENTRY.md) was reread in full. Inputs are [the actual volume reduction](odd-volume-reduction.md), its [cohomology transfer](odd-volume-cohomology-transfer.md), and [the interior relation model](odd-volume-interior-relation.md). The companion [vector-action incidence](volume-vector-action-incidence.md) treats the first factor of the resolvent. All incoming boundaries and the full cohomological normal are retained here.

## Coefficient and derivation

Fix odd $q\ge3$, a splitting $V=L\oplus W$ with $\dim L=q$, and a volume $\nu=x_1\cdots x_q$. Write the full coefficient as

$$
C=f\nu+D+\ell,\qquad
\ell=\sum_{r=0}^{q-2}C_r,\qquad
C_r\in\Lambda^rL\otimes\Lambda^{q-r}W,
\qquad
D\in\Lambda^{q-1}L\otimes W.
\tag{1}
$$

Every $D$ has a unique expression $D=\delta\nu$, where $\delta$ is the even degree-zero derivation of $\Lambda V$ defined by

$$
\delta x_i=w_i,\qquad \delta|_W=0
\quad (w_i\in W).
\tag{2}
$$

Equivalently $\delta=\sum_i w_i\wedge\iota_{x_i^*}$. It lowers $L$-degree by one and raises body degree by one. Put

$$
\eta=\frac12\delta^2\nu
\in\Lambda^{q-2}L\otimes\Lambda^2W.
\tag{3}
$$

The three-block decomposition of the volume note gives

$$
m_\ell=
\begin{pmatrix}
c&0&0\\
v_0&D_0&0\\
0&w_0&-c
\end{pmatrix},
\qquad
\delta=
\begin{pmatrix}
0&a&0\\
0&G&b\\
0&0&0
\end{pmatrix}
\quad\text{on }E\oplus\mathcal M\oplus\nu E.
\tag{4}
$$

Here $E=\Lambda W$, $\mathcal M$ contains exactly $L$-degrees $1,\ldots,q-1$, and $G$ is the internal component of the derivation. All blocks are defined by the actual exterior operations; $a$ is supported on internal $L$-degree one.

The derivation identity $[\delta,m_\nu]=m_{\delta\nu}$ gives, with no sign convention left implicit,

$$
m_D=
\begin{pmatrix}
0&0&0\\
b&0&0\\
0&-a&0
\end{pmatrix}.
\tag{5}
$$

Thus the highest mixed component leaves $D_0$ fixed and changes the outer maps to

$$
v=v_0+b,\qquad w=w_0-a.
\tag{6}
$$

In particular its column and row are correlated by the same derivation.

## Exact chain identity

The internal block of $[\delta,m_\ell]=m_{\delta\ell}$ is

$$
(m_{\delta\ell})_{\rm int}
=[G,D_0]+bw_0-v_0a.
\tag{7}
$$

Likewise the internal block of $[\delta,m_D]=m_{\delta^2\nu}$ is $-2ba$. Hence

$$
(m_\eta)_{\rm int}=-ba.
\tag{8}
$$

Combining (6)–(8) proves the literal operator identity

$$
\boxed{
vw-v_0w_0
=(m_{\delta\ell+\eta})_{\rm int}-[G,D_0].
}
\tag{9}
$$

Both summands in $\delta\ell+\eta$ are allowed lower coefficients: $\delta\ell$ has $L$-degree at most $q-3$, and $\eta$ has $L$-degree $q-2$. The body component of $\delta\ell$ can be nonzero, since $\delta C_1\in\Lambda^qW$. Retaining that body variation is necessary for the full statement.

Equation (9) concerns the complete internal complex $(\mathcal M,D_0)$, before choosing body primitives or source representatives. The commutator has zero induced action on its cohomology. Therefore the difference of the two volume normals is the actual lower-coefficient tangent in direction $\delta\ell+\eta$.

## Full-generic normal independence

Let $\mathcal L$ be the affine space of all lower components $\ell$ in (1). On a nonempty open $\mathcal L^\circ$, every degreewise rank of the linear differential family $D_0(\ell)$ is maximal. For every $\ell\in\mathcal L^\circ$ and every direction $\kappa\in\mathcal L$,

$$
(m_\kappa)_{\rm int}
\quad\text{induces zero on }H_{D_0(\ell)}.
\tag{10}
$$

Indeed every cycle at $\ell$ extends to a local section $z(t)$ of the constant-rank kernel along $\ell+t\kappa$. Differentiating $D_0(\ell+t\kappa)z(t)=0$ gives

$$
(m_\kappa)_{\rm int}z(0)=-D_0(\ell)z'(0),
$$

which is an actual boundary. All directions are allowed because the rank locus is open in the full lower-coefficient affine space.

The reduced volume differential on $\mathcal M$ is $D_0-f^{-1}vw$. Its first normal on the complete $D_0$ cohomology is the induced map $-[vw]$. Applying (10) to (9) proves

$$
\boxed{
[vw]=[v_0w_0]\quad\text{on }H_{D_0(\ell)}
\quad(\ell\in\mathcal L^\circ,\ \text{every }D).
}
\tag{11}
$$

Thus the complete first volume normal is independent of $C_{q-1}$ at full generic lower coefficients. This is stronger than saying that the first factor has unchanged rank: that first factor can change, while its change cancels against the correlated second factor and the full old image.

The quadratic part admits a narrower hypothesis. At any point where the interior map has maximal rank as the actual $C_{q-2}$ coefficient varies, (8) is one such tangent and has zero kernel-to-cokernel compression. Thus the quadratic highest-coefficient term already cancels on that fixed-body rank open. The linear cross term in (9) additionally uses variations of lower components, including the body $c$; no pointwise independence is asserted for an arbitrary nongeneric fixed body.

## Interior and resolvent form

In the first-failure setting $N=2p+q+1$, $\dim W=2p+1$, choose the body and lower coefficients on a common generic open where the concentration and rank hypotheses of the companion notes hold. Their identifications give

$$
H_{D_0}^p\simeq Z:=\ker M,\qquad
H_{D_0}^{p+q}\simeq\operatorname{coker}M.
$$

Write the complete degree-$p$ matrix as

$$
\begin{pmatrix}
B(D)&M\\
fI+K(D)&R(D)
\end{pmatrix},
\qquad
B(D)=B_0+B_D,\quad R(D)=R_0+R_D.
\tag{12}
$$

The linear dependence follows directly from the transfer order: $C_{q-1}$ appears in $B$ only through its literal $D_{q-1}$ contribution, and in $R$ only on the $L$-degree-one source. Let $\pi:T\to\operatorname{coker}M$. The complete first normal is, up to a common minus sign, $\pi B(D)R(D)|_Z$. Equation (11) becomes

$$
\boxed{
\pi B(D)R(D)|_Z=\pi B_0R_0|_Z
\quad\text{for every }D.
}
\tag{13}
$$

For clarity, passing through body cohomology does not alter this induced normal. If $(I_A,P_A,h_A)$ contracts the body, then the difference between $vw$ and $vI_AP_Aw$ is

$$
v(ch_A+h_Ac)w
=-D_0vh_Aw+vh_AwD_0,
$$

whose action on $H_{D_0}$ is zero. This is the retained boundary correction behind the correspondence with the factored maps in the cohomology transfer.

Scaling $D$ in (13) separates the exact polynomial identities

$$
\boxed{
\pi B_DR_D|_Z=0,\qquad
\pi(B_0R_D+B_DR_0)|_Z=0.
}
\tag{14}
$$

Polarization also gives $\pi(B_DR_{D'}+B_{D'}R_D)|_Z=0$ for all pairs of highest mixed coefficients. These are constraints on the actual common coefficient family, not a freedom to choose $B_D$ and $R_D$ independently.

The [vector-action theorem](volume-vector-action-incidence.md) can make $R(D)|_Z$ injective under its precise projection-kernel and dimension hypotheses. Equations (13)–(14) show why that result cannot be combined with an independently selected favorable $\pi B_D$: its image correlation is compulsory. The full remaining map is still

$$
\pi B(D)\bigl(fI-S(D)\bigr)^{-1}R(D)|_Z,
$$

with the secondary repair $S(D)=R(D)h_MB(D)-K(D)$ retained. The present theorem does not make this resolvent independent of $D$ at fixed lower coefficients, nor prove its injection.

## Formal gauge and generic order

The exact coordinate shear supplies a useful broader interpretation. Put $z=f^{-1}$. The exterior automorphism $\exp(-z\delta)$ sends (1) to

$$
\exp(-z\delta)C=z^{-1}\nu+\ell'(z),
\qquad
\ell'(0)=\ell,
\tag{15}
$$

with no component of $L$-degree $q-1$. Its first lower-coefficient jet is

$$
\boxed{
\ell'(z)=\ell-z\left(\delta\ell+\frac12\delta^2\nu\right)+O(z^2).
}
\tag{16}
$$

This follows by expanding $z^{-1}\exp(-z\delta)\nu+\exp(-z\delta)\delta\nu$: the highest mixed terms cancel, and their combined first lower term is $-\frac z2\delta^2\nu$. Lower coefficients can only decrease their $L$-degree under the shear.

The following generic order statement retains the entire corrected complex. Work over the rational function field of all lower and highest mixed coefficient coordinates. In each physical degree, the generic $z$-adic order of every determinantal ideal of

$$
D_0(\ell)-zv(\ell,D)w(\ell,D)
$$

equals its order for the normalized family $D_0(\ell)-zv_0(\ell)w_0(\ell)$ with $D=0$.

To prove this, apply the exact inclusion and projection of the volume reduction before and after (15). Composing inclusion, the shear, and projection gives a chain map between the two internal reduced complexes, whose constant term is the identity on $\mathcal M$. It is therefore a formal chain isomorphism. The degreewise matrices differ by invertible formal row and column transformations, which preserve their determinantal ideal orders.

The normalized lower substitution $\ell\mapsto\ell'(z)$ has the identity constant term. It preserves the valuation of every nonzero rational-coefficient power series: its leading coefficient specializes to the same nonzero rational function of $\ell$. Thus it preserves the minimum valuation among each finite set of minors. This proves the stated generic equality, including the possibility that an entire minor ideal is zero.

Equivalently, the generic nonzero Smith exponents of each reduced differential are unchanged by including the highest mixed coefficient. This comparison is over the full lower-coefficient function field; it does not assert equality of individual minors or exponents at every special fixed lower coefficient. The explicit first-normal identity (11) is its degree-one cohomological manifestation.

## Consequence for exploration

The highest mixed coefficient gives a real vector-action incidence problem and can remove the visible kernel of $R$. It provides no independent increase of the full generic first volume normal, and no new generic determinantal order absent from the normalized lower family. A general injection proof must therefore control the correlated lower-coefficient interior map and its actual successive repair, rather than count the two highest-coefficient actions as separate adjustable maps.
