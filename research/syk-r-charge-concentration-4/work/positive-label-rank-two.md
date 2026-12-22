# The complete positive-label rank-two exclusion

Date: 2026-11-01. Status: a new uniform derivation, pending independent review. The irreducible actual spin net excludes every coefficient-rank-at-most-two raw source in every positive even body label for \(q\ge9\), with no quadratic-shadow restriction. Combined with the [scalar projection theorem](pencil-geometry.md), this proves that every nonzero generic raw second-compound source has coefficient rank at least three. Eta-cohomology injection, the first wall, and RC remain open.

The unit [entry](../ENTRY.md) was read in full. The predecessor body presentations and proved identities are taken as inputs. All arguments below are symbolic in the representation and body parameters; no finite physical-parameter rank calculation is used.

## Full body module

Let \(S=\mathbb C[x,y,z]\), with

\[
E_By=x,\qquad E_Bz=2y,\qquad E_Bf=e,
\qquad \Delta=xz-y^2.
\]

For \(s\ge0\), \(b=2c\ge2\), and present critical degree \(d=s+c-1\ge0\), retain the complete module

\[
M=M_{s,2c}
=\operatorname{coker}\left[
S(-s-1)\otimes V_{2s+2c+2}
\longrightarrow S\otimes V_{2c}\right],
\tag{1}
\]

whose relations are the full coefficient orbit of

\[
(x+2ty+t^2z)^{s+1}(e+tf)^{2c}.
\]

No source relation is discarded when \(c\ge2\). The accepted [complete body theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/higher-label-shadow.md), Sections 1–2, supplies

\[
\Delta:M_d\xrightarrow{\sim}M_{d+2},
\tag{2}
\]

and the multiplication-compatible full null window

\[
\operatorname{Ann}_x(M)_{s+t}
\cong\mathbb C[y,z]_t^{s+1},
\qquad 0\le t\le2c.
\tag{3}
\]

The same window for \(c=1\), including its raising action, is retained in [the second-label-two body theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-three-space/work/higher-depth-shadow.md), Sections 1 and 4.

For a nonzero highest vector \(\gamma\in M_d\), put \(\rho(\gamma)=\dim S_2\gamma\). Equations (2)–(3) give the complete elementary trichotomy

\[
\boxed{
\begin{array}{c|c}
\rho(\gamma)&\operatorname{Ann}_2(\gamma)\\\hline
3&xS_1\quad\text{and }x\gamma=0,\\
5&\mathbb Cx^2,\\
6&0.
\end{array}}
\tag{4}
\]

Indeed a nonzero Borel-stable quadratic annihilator contains \(x^2\) or \(\Delta\). The latter is excluded by (2). If the annihilator is larger than \(\mathbb Cx^2\), its next Borel direction gives \(xy\), since the alternative \(\Delta\) is again unavailable. Then \(x\gamma\in\operatorname{Ann}_xM_{s+c}\) is killed by \(y\). The injection in (3) from binary degree \(c\) to \(c+1\) forces \(x\gamma=0\). Its three binary quadratic products are independent in the same window, proving (4). This argument also covers \(s=0,c=1\).

Every nonzero highest \(\gamma\) has \(z^2\gamma\ne0\). For rank three this follows from (3). In either other case, if \(z^2\gamma=0\), repeated raising kills the whole five-dimensional Cartan summand of \(S_2\), contradicting its one-dimensional or zero annihilator.

## One actual auxiliary net

Put \(n=2h\ge8\), \(U=\operatorname{Sym}^n\mathbb C^2\), and use

\[
\boxed{\Omega_*=xF-yH-zE.}
\tag{5}
\]

The invariant symmetric form on \(U\) identifies the three skew-adjoint operators with actual alternating maps. The net is invariant under the diagonal body and auxiliary \(\operatorname{SL}_2\). Its second compound has literal coefficient list

\[
\begin{array}{c|rrrrrr}
\text{body monomial}&x^2&xy&xz&y^2&yz&z^2\\\hline
\text{auxiliary operator}&FF&-FH&-FE&HH&HE&EE,
\end{array}
\tag{6}
\]

where \(FF=F_1F_2\), \(EE=E_1E_2\), \(HH=H_1H_2\), and mixed symbols denote the corresponding symmetric sum.

The auxiliary exterior square is multiplicity-free. Its highest vectors are

\[
w_k=(u_1v_2-v_1u_2)^k(u_1u_2)^{n-k},
\qquad k=1,3,\ldots,n-1.
\tag{7}
\]

Their highest weights are \(2J\), \(J=n-k\), so distinct highest weights differ by a multiple of four. On the chart \(u_1=u_2=1\), set

\[
t_i=v_i/u_i,\qquad \tau=t_1+t_2,\qquad \delta=t_2-t_1.
\]

Then \(w_k=\delta^k\), and exact differentiation gives

\[
\begin{aligned}
(F_1+F_2)w_k&=J\tau\delta^k,\\
EEw_k&=-k(k-1)\delta^{k-2},\\
HHw_k&=n(n-2k)\delta^k-4k(k-1)t_1t_2\delta^{k-2},\\
FHw_k&=n(n-k)\tau\delta^k-2k(k-1)t_1t_2\tau\delta^{k-2}.
\end{aligned}
\tag{8}
\]

Terms multiplied by \(k(k-1)\) are zero at \(k=1\). In particular, \(HHw_k\) and \(FHw_k\) never vanish for the indicated \(n,k\). Also \(FFw_k\ne0\): in homogeneous coordinates, the term \(u_1^n u_2^{n-k}v_2^k\) contributes under \(F_1F_2\) a nonzero term with \(v_1\)-exponent one, while every other source term contributes a larger \(v_1\)-exponent.

We shall also use

\[
\begin{aligned}
FFw_1&=n(n-1)t_1t_2\delta,\\
FF(\tau\delta)&=n(n-2)t_1t_2\tau\delta,\\
FH(\tau\delta)&=n\delta\bigl((n-2)(t_1^2+t_2^2)+2(n-3)t_1t_2\bigr),\\
HE(\tau\delta)&=2n\delta,
\qquad FEw_1=-n w_1,
\qquad HHw_1=n(n-2)w_1.
\end{aligned}
\tag{9}
\]

## Rank one is absent at the fixed witness

Consider a highest tensor \(P\otimes\gamma\), with both factors highest. If \(\gamma\) has rank three or five in (4), the raw equation includes

\[
EE P=HH P=0.
\]

The first equation and (8) force \(P\) proportional to \(w_1\), where \(HHw_1=n(n-2)w_1\ne0\).

If \(\gamma\) has rank six, its six independent body outputs force every coefficient of \(\Lambda^2\Omega_*\) to kill \(P\). Their common kernel is zero. Indeed, at every coefficient point \(t\), the original spin operator has a one-dimensional kernel \(\mathbb CP(t)\), and

\[
\ker\Lambda^2\Omega_*(t)=P(t)\wedge U.
\]

The kernel lines at \(E,F,H\) are \(\mathbb Cu^n,\mathbb Cv^n,\mathbb Cu^{n/2}v^{n/2}\), respectively, and are independent. The intersection of their three exterior ideals in degree two is zero.

The closed rank-one kernel locus is Borel-stable; any nonempty such locus would contain the highest tensor just excluded. Thus the fixed witness has no nonzero rank-one raw source in the full module (1).

## A rank-two plane with trivial raising action

Let a highest rank-two raw tensor be

\[
a=A\otimes\gamma+B\otimes\beta,
\tag{10}
\]

with independent body and auxiliary coefficients. Its body coefficient plane is Borel-stable. First suppose raising acts trivially on it, so both \(\gamma,\beta\) are highest.

If their weights coincide, the corresponding auxiliary highest vectors have the same weight. Multiplicity-freeness of (7) makes them proportional, contradicting rank two. Otherwise order the body weights with \(\operatorname{wt}(\gamma)=w>\operatorname{wt}(\beta)\). The auxiliary highest weights force their difference to be a positive multiple of four.

If \(\rho(\gamma)=6\), the highest body output \(x^2\gamma\), at weight \(w+4\), cannot be canceled by any output of \(\beta\). The raw equation would give \(FF A=0\), contrary to (8)–(9) and the nonvanishing observation after (8).

If \(\rho(\gamma)=5\), its output \(xy\gamma\), at weight \(w+2\), is nonzero and exclusive. This would give \(FH A=0\), also impossible.

Consequently \(\rho(\gamma)=3\), so \(x\gamma=0\). If the weight difference is at least eight, the output \(y^2\gamma\), at weight \(w\), is exclusive and gives the impossible equation \(HH A=0\). The difference is therefore exactly four.

The lowest output \(z^2\beta\ne0\) is exclusive, giving \(EE B=0\). Thus \(B=bw_1\), and the auxiliary weight difference gives \(A=aw_3\), with \(a,b\ne0\). The body-weight-\(w\) row is

\[
HH A\otimes y^2\gamma+FF B\otimes x^2\beta=0.
\tag{11}
\]

But

\[
HHw_3=n(n-6)\delta^3-24t_1t_2\delta,
\qquad FFw_1=n(n-1)t_1t_2\delta.
\tag{12}
\]

These two auxiliary vectors are independent because \(n\ge8\). Equation (11) would force \(y^2\gamma=0\), contrary to (3). Thus no rank-two highest tensor has a body coefficient plane with trivial raising action.

## A two-step raising chain with nonzero bottom square

It remains to take

\[
E_B\gamma=0,\qquad E_B\beta=\gamma.
\tag{13}
\]

The highest tensor condition in (10) is

\[
R B=0,\qquad R A=-B,
\qquad R=E_1+E_2.
\tag{14}
\]

Write \(B=bw_k\). There is no auxiliary highest vector of weight two below \(w_k\), so (14) uniquely gives

\[
A=-\frac{b}{2J}(F_1+F_2)w_k
=-\frac b2\tau\delta^k.
\tag{15}
\]

First suppose \(z^2\beta\ne0\). It is the exclusive lowest body-weight output, so \(EE B=0\), hence \(k=1\). Rescale \(b=1\). Thus

\[
B=\delta,\qquad A=-\frac12\tau\delta.
\tag{16}
\]

The highest body-weight row contains only \(FF A\otimes x^2\gamma\). Since \(FF A\ne0\), it gives \(x^2\gamma=0\). The next row is

\[
-FH A\otimes xy\gamma+FF B\otimes x^2\beta=0.
\]

By (9), \(FH A\) has a nonzero \((t_1^2+t_2^2)\delta\) component, while \(FF B\) is proportional to \(t_1t_2\delta\). They are independent. Hence

\[
xy\gamma=0,\qquad x^2\beta=0.
\]

The full null window now gives \(x\gamma=0\), as in (4). The remaining raw equation has only the two independent auxiliary directions \(\tau\delta\) and \(\delta\). Substituting (9) yields

\[
xy\beta=a_n y^2\gamma,
\qquad xz\beta+(n-2)y^2\beta=yz\gamma,
\qquad a_n=-\frac{n-4}{2(n-1)}.
\tag{17}
\]

Both \(x\beta\) and \(y\gamma\) lie in the complete null window at relative degree \(s+c\). Multiplication by \(y\) is injective there. Therefore (17) implies

\[
x\beta=a_n y\gamma,
\qquad y^2\beta=\frac{1-a_n}{n-2}yz\gamma.
\tag{18}
\]

For \(c\ge2\), multiply the second equation by \(x\). Its right side is zero, while its left side, by the first equation, is \(a_n y^3\gamma\). The binary null window contains both degrees \(c-1\) and \(c+2\), because \(c+2\le2c\). Thus \(y^3\gamma\ne0\). Since \(a_n\ne0\), this is impossible.

For \(c=1,s\ge1\), the unique highest critical null line is

\[
\mathbb C\alpha_s,
\qquad \alpha_s=x^s e^2.
\]

Its two-step successor has the full form \(p x^{s-1}ye^2+q x^sef\). The accepted second-label-two body calculation, Section 5.1 of the cited note, says that the condition \(y^2\beta\in\mathbb C yz\alpha_s\) selects exactly the canonical plane

\[
\langle\alpha_s,\ 2s x^{s-1}ye^2+3x^sef\rangle.
\tag{19}
\]

This condition also holds at \(s=1\), either by the same displayed multiplication calculation or the complete [depth-one table](body-label-two.md). The accepted [actual canonical-plane injection](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-three-space/work/all-depth-five-shadow.md), Proposition 3.1, excludes (19) for the very same spin net at every \(s\ge1\).

For \(c=1,s=0\), the source is \(V_2\), and (13) forces \(\gamma=e^2\), \(\beta=ef\), up to common scaling. The first Cartan relations give \(x\beta=-y\gamma\), whereas (18) would require the unequal scalar \(a_n=-(n-4)/(2(n-1))\). This excludes the depth-zero case as well.

Thus no chain with \(z^2\beta\ne0\) gives a raw source.

## A two-step chain with vanishing bottom square

Finally suppose (13) holds and \(z^2\beta=0\). Repeated raising gives the universal identities

\[
\begin{aligned}
x^2\gamma&=0,
&x^2\beta&=-4xy\gamma,\\
xy\beta&=-\tfrac12xz\gamma-y^2\gamma,
&yz\beta&=-\tfrac14z^2\gamma,\\
xz\beta+2y^2\beta&=-2yz\gamma.
\end{aligned}
\tag{20}
\]

For example, \(E_B^5(z^2\beta)=120x^2\gamma\). Thus (4) leaves only rank three or five for \(\gamma\).

If \(\gamma\) has rank five, its five nonzero quadratic outputs are independent. The sixth vector \(\Delta\beta\) is independent of them: if it belonged to their span, its weight forces it to be proportional to \(yz\gamma\); applying \(E_B\) would make \(\Delta\gamma=xz\gamma-y^2\gamma\) proportional to \(xz\gamma+2y^2\gamma\), a contradiction. With the target basis

\[
t_1=xy\gamma,\quad t_2=xz\gamma,\quad t_3=y^2\gamma,
\quad t_4=yz\gamma,\quad t_5=z^2\gamma,
\quad u=\Delta\beta,
\]

identities (20) give

\[
\begin{aligned}
x^2\beta&=-4t_1,&xy\beta&=-\tfrac12t_2-t_3,\\
xz\beta&=-\tfrac23t_4+\tfrac23u,
&y^2\beta&=-\tfrac23t_4-\tfrac13u,\\
yz\beta&=-\tfrac14t_5,&z^2\beta&=0.
\end{aligned}
\tag{21}
\]

The coefficient of \(t_3\) in the actual raw equation is therefore

\[
HH A+FH B=0.
\tag{22}
\]

If \(\gamma\) instead has rank three, then \(x\gamma=0\). Equations (20) give \(x^2\beta=0\), \(xy\beta=-y^2\gamma\). Null-window injectivity makes \(x\beta=-y\gamma\), and hence

\[
xz\beta=-yz\gamma,\qquad y^2\beta=-\tfrac12yz\gamma.
\]

The independent vector \(y^2\gamma\) again has raw coefficient exactly (22). Thus the same actual row is retained in both cases, including the depth-zero second-label-two module.

For arbitrary \(k\) in (7), use (15), normalized by \(b=1\). Exact differentiation gives

\[
HH(\tau\delta^k)
=n(n-2k-2)\tau\delta^k
-4k(k-1)t_1t_2\tau\delta^{k-2}.
\]

Combining this with (8), the left side of (22) is

\[
\boxed{
HH A+FH B
=\frac{n(n+2)}2\,\tau\delta^k\ne0.}
\tag{23}
\]

The mixed terms cancel exactly. This contradiction excludes every chain with \(z^2\beta=0\), independently of body label, depth, and any Casimir resonance.

## Fixed witness and generic projection

**Theorem.** For \(n=2h\ge8\), every \(s\ge0,c\ge1\) with \(d=s+c-1\ge0\), and the same actual net (5),

\[
\boxed{
\ker\left[
\Lambda^2\Omega_*:\Lambda^2U\otimes M_d
\longrightarrow\Lambda^2U^*\otimes M_{d+2}
\right]
\text{ contains no nonzero tensor of coefficient rank at most two}.}
\tag{24}
\]

To complete the proof, the rank-at-most-two locus in the projective source is closed and Borel-stable. Its intersection with the raw kernel would, if nonempty, contain a highest tensor line. Its coefficient space has rank one or two. Rank one was excluded above. A rank-two coefficient plane has either trivial raising action or one two-step raising chain, exhaustively treated in (10)–(23). Thus the locus is empty.

Varying the three original alternating matrices gives a closed incidence in actual-net space times the projective source. Projection is proper, so the bad-net image is closed. The fixed witness lies outside it. For every physical body block this gives a nonempty actual-net open; there are only finitely many blocks for a fixed \(q\), and the same witness avoids all their bad images.

Let a full raw source on this common open have coefficient rank at most two. Project it to one complete positive-label block and apply an arbitrary functional to its full symplectic multiplicity factor. The resulting raw tensor is still for the same actual net, and its coefficient rank is at most two, including possible rank drops. Equation (24) makes it zero. All multiplicity functionals together therefore show

\[
\boxed{
K_\Omega a=0,\quad t(a)\le2
\quad\Longrightarrow\quad \operatorname{pr}_{b\ge2}a=0
\qquad(q\ge9\text{ odd}).}
\tag{25}
\]

## Combined raw-source rank floor

Intersect the preceding open with the scalar open in [pencil-geometry.md](pencil-geometry.md), the inherited rank-one exclusion, and the established raw rank-two shadow bound. The actual-net parameter space is irreducible, so this finite intersection is nonempty. The scalar theorem removes the remaining \(b=0\) projection of any rank-two source. Equation (25) removes every positive even label. Those labels exhaust the even source body degree.

Consequently, for every odd \(q\ge9\), one common nonempty actual-net open satisfies

\[
\boxed{
0\ne a\in
\ker\left[\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z\right]
\quad\Longrightarrow\quad t(a)\ge3.}
\tag{26}
\]

In particular all three inherited rank-two interfaces \((6,6),(5,6),(5,7)\), including their regular and singular pencil branches, are absent on this generic actual-net open. The proof does not assume genericity of an independently chosen compound, nor independence of the two pencil maps.

The next raw-source problem is coefficient rank at least three, together with the actual coefficient-span image dimension in eta incidence. The quadratic body shadow remains different from the required third-plus-fourth exterior shadow. All incoming images, eta boundaries, spectator contributions, primitive corrections, and higher terms of the corrected differential remain required. Equation (26) is a raw-source theorem and supplies no complete first-wall or RC assertion by itself.
