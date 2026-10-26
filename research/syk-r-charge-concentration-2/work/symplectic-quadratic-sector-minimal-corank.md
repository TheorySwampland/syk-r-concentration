# Minimal corank in the actual quadratic symbol sector

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform rank lower bound and a minimal-corank theorem for the actual quadratic symbol sector, awaiting independent review. The theorem retains the actual exterior operators and their shared coefficient. It does not bound the radical on the full symbol space.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used. The scalar binomial inequality in the dimension estimate concerns only the dimensions in the uniform proof.

## Statement

Let

\[
p=2m+1\ge3,\qquad h=3m+2,\qquad \dim H=2h=3p+1,
\]

and let \(\omega\in\Lambda^2H\) be symplectic. Write

\[
L=\omega\wedge-,\qquad X=\Lambda^pH,\qquad
Y=\Lambda^{2m}H,\qquad a_0=\omega^m.
\]

Use the actual operators and alternating form

\[
J_a=(L^{m+1}|_X)^{-1}L L_a,
\qquad
\Omega(u,v)=\int_H\omega^{m+1}uv,
\]

\[
S_\beta(a,b)=\Omega(J_a\beta,J_b\beta)
=\frac12\Omega\bigl(\beta,[J_a,J_b]\beta\bigr).
\tag{1}
\]

Consider the quadratic symbol sector

\[
Y_1=\omega^{m-1}\Lambda^2H
=\mathbb C a_0\oplus\omega^{m-1}P_H^2,
\qquad
Q_\beta=S_\beta|_{Y_1}.
\tag{2}
\]

**Theorem.** For every odd \(p\ge7\), the generic corank of the actual restricted alternating form is

\[
\boxed{
\operatorname{corank}Q_\beta=
\begin{cases}
1,&p\equiv3\pmod4,\\
2,&p\equiv1\pmod4.
\end{cases}}
\tag{3}
\]

These are the smallest coranks allowed by the forced vector \(a_0\) and alternating parity. Consequently, for generic \(\beta\),

\[
\dim\bigl(\ker S_\beta\cap Y_1\bigr)\le2.
\tag{4}
\]

The proof supplies a uniform rank lower bound for every nonzero quadratic-symbol commutator, including nongeneric symbol pairs.

## Quadratic commutator formula

Let \(\Lambda\) be symplectic contraction, normalized by \(\Lambda\omega=h\), and put

\[
t=m+1=h-p,
\qquad A_\theta=[\Lambda,L_\theta],
\qquad C_\theta=-\frac12[\Lambda,A_\theta]
\qquad(\theta\in\Lambda^2H).
\]

In particular, \(C_\omega=\Lambda\). Abbreviate

\[
\mathcal J_\theta=J_{\omega^{m-1}\theta},
\]

and let \(P:X\to P_H^p\) be the top primitive projector. The elementary exterior commutation relations include

\[
[A_\theta,L]=-2L_\theta,
\qquad [C_\theta,L]=A_\theta,
\qquad [C_\theta,A_\phi]=[C_\phi,A_\theta].
\tag{5}
\]

For \(u\in P_H^p\), Lefschetz decomposition gives

\[
\mathcal J_\theta u
=\frac1t\left(A_\theta u+\frac{L C_\theta u}{t+1}\right).
\tag{6}
\]

Indeed, write \(L_\theta u=u_{p+2}+Lu_p+L^2u_{p-2}\) with primitive summands. The defining equation \(L^{m+1}\mathcal J_\theta u=L^mL_\theta u\) kills the first summand and gives \(\mathcal J_\theta u=u_p+Lu_{p-2}\). Applying \(\Lambda\) twice identifies this expression with (6).

More explicitly,

\[
\mathcal J_\theta u
=\frac1t P A_\theta u
-\frac{L C_\theta u}{(t+1)(t+2)},
\tag{7}
\]

because \(\Lambda A_\theta u=-2C_\theta u\). On a lower Lefschetz input one has the exact identity

\[
\mathcal J_\theta(Lv)=\theta v.
\tag{8}
\]

Combining (7)–(8) and using \(P A_\theta L=-2P L_\theta\) gives

\[
\boxed{
[\mathcal J_\theta,\mathcal J_\phi]u
=\frac{[A_\theta,A_\phi]u}{t^2}
-\frac{t+2}{t^2(t+1)}
P\bigl(L_\theta C_\phi-L_\phi C_\theta\bigr)u.
}
\tag{9}
\]

The first term is primitive by the last identity in (5). Both the source support and the image of this commutator lie in \(P_H^p\): it kills \(L\Lambda^{p-2}H\) by (8), and its symplectic skew-adjointness gives the image statement. This is also the quadratic case of [Lefschetz localization](symplectic-commutator-lefschetz-localization.md).

## Injective commutator map

Set \(Z=P_H^2\) and consider the equivariant map

\[
\Phi:\Lambda^2Z\longrightarrow\operatorname{End}(X),
\qquad \Phi(\theta\wedge\phi)
=[\mathcal J_\theta,\mathcal J_\phi].
\tag{10}
\]

Here the wedge in \(\Lambda^2Z\) is the exterior product of the symbol vector space, distinguished from exterior multiplication inside \(\Lambda H\).

The symplectic representation decomposition is

\[
\Lambda^2Z
\cong V_{\varpi_1+\varpi_3}\oplus V_{2\varpi_1}.
\tag{11}
\]

For completeness, choose a symplectic basis \(e_i,f_i\), \(1\le i\le h\), with \(\omega=\sum_i e_if_i\). Highest-weight vectors for the two summands are

\[
T_{13}=(e_1e_2)\wedge(e_1e_3),
\qquad
T_2=\sum_{i=2}^h(e_1e_i)\wedge(e_1f_i).
\tag{12}
\]

The standard raising operators annihilate these vectors. Their irreducible dimensions are, respectively,

\[
\frac{(h-2)(h+1)(2h-1)(2h+1)}2,
\qquad h(2h+1).
\]

They add to \(\binom{\dim Z}{2}\), where \(\dim Z=(h-1)(2h+1)\), proving (11).

Both summands have nonzero image under \(\Phi\), with explicit rank bounds. Write

\[
H_0=\langle e_i,f_i: i\ge4\rangle,
\qquad H_1=\langle e_i,f_i:i\ge2\rangle,
\]

and define

\[
R_p=\dim P_{H_0}^{p-2}
=\binom{3p-5}{p-2}-\binom{3p-5}{p-4},
\tag{13}
\]

with negative lower binomial indices interpreted as zero.

For \(T_{13}\), the natural bracket \([A_{e_1e_2},A_{e_1e_3}]\) vanishes. If \(w\in P_{H_0}^{p-2}\), then \(u=f_1f_2w\) is primitive and

\[
\bigl(L_{e_1e_2}C_{e_1e_3}
-L_{e_1e_3}C_{e_1e_2}\bigr)u=-e_1e_3w.
\]

The output is already primitive. Equation (9) therefore gives

\[
\Phi(T_{13})(f_1f_2w)
=\frac{t+2}{t^2(t+1)}e_1e_3w,
\qquad
\operatorname{rank}\Phi(T_{13})\ge R_p.
\tag{14}
\]

For the adjoint highest vector, write \(E_i,F_i\) for exterior multiplication by \(e_i,f_i\), and \(\partial_{e_i},\partial_{f_i}\) for the corresponding exterior derivatives. Directly from the definitions,

\[
\begin{aligned}
A_{e_1e_i}&=E_1\partial_{f_i}-E_i\partial_{f_1},&
C_{e_1e_i}&=-\partial_{f_1}\partial_{f_i},\\
A_{e_1f_i}&=-E_1\partial_{e_i}-F_i\partial_{f_1},&
C_{e_1f_i}&=\partial_{f_1}\partial_{e_i}.
\end{aligned}
\]

Hence, on degree \(p\),

\[
\begin{aligned}
\sum_{i=2}^h[A_{e_1e_i},A_{e_1f_i}]
&=-2(h-1)E_1\partial_{f_1},\\
\sum_{i=2}^h
\bigl(L_{e_1e_i}C_{e_1f_i}-L_{e_1f_i}C_{e_1e_i}\bigr)
&=-(p-1)E_1\partial_{f_1}.
\end{aligned}
\tag{15}
\]

The operator \(E_1\partial_{f_1}\) preserves the primitive subspace. Substituting \(h=3t-1\) and \(p=2t-1\) into (9) gives the exact identity

\[
\boxed{\Phi(T_2)=-\frac4{t+1}E_1\partial_{f_1}P.}
\tag{16}
\]

Its rank is \(\dim P_{H_1}^{p-1}\): it sends \(f_1w\) to \(e_1w\) for every primitive \(w\in\Lambda^{p-1}H_1\), and these exhaust its image on \(P_H^p\). In particular,

\[
\operatorname{rank}\Phi(T_2)
=\dim P_{H_1}^{p-1}\ge R_p,
\tag{17}
\]

where the inequality also follows from the primitive injection \(w\mapsto e_2w\) from \(P_{H_0}^{p-2}\) into \(P_{H_1}^{p-1}\).

Equations (14) and (16), together with (11), prove that \(\Phi\) is injective. Thus two quadratic symbols commute exactly when their classes modulo \(\mathbb C\omega\) are linearly dependent.

## Uniform rank lower bound

The highest-weight rank bounds imply the stronger statement

\[
\boxed{
\operatorname{rank}\Phi(T)\ge R_p
\quad\text{for every }0\ne T\in\Lambda^2Z.
}
\tag{18}
\]

Indeed, the projective closure of the symplectic orbit of \([T]\) contains a Borel-fixed point. In the multiplicity-free sum (11), every Borel-fixed line is one of the two highest-weight lines in (12): a fixed line must be a torus weight line annihilated by all positive root operators, and the two highest weights are distinct. Consequently, a projective degeneration of the orbit of \(T\) reaches one of those two lines. Equivariance identifies the operator orbit with conjugation, which preserves rank; rank cannot increase in the degeneration. Equations (14) and (17) prove (18).

In particular, (18) applies to every independent pair of symbols, not only to a generic pair.

## Pair incidence

Put

\[
b=\dim X,\qquad d=\dim Z=\binom{3p+1}{2}-1.
\]

The incidence of a coefficient killed by a nonzero pair commutator is

\[
\mathcal I=
\left\{(\beta,U)\in X\times\operatorname{Gr}(2,Z):
\Phi(\Lambda^2U)\beta=0\right\}.
\tag{19}
\]

The equation is independent of the choice of generator of the one-dimensional space \(\Lambda^2U\). Each fiber over \(U\) has dimension at most \(b-R_p\) by (18), so

\[
\dim\mathcal I\le b-R_p+2d-4.
\tag{20}
\]

The Grassmannian is projective; hence the image in \(X\) is closed and has codimension at least

\[
R_p-(2d-4).
\tag{21}
\]

This number is positive for every odd \(p\ge7\). At the initial value, the scalar dimension formulas give

\[
R_7=\binom{16}{5}-\binom{16}{3}=3808,
\qquad 2d_7-4=456.
\]

For the induction, split off a symplectic six-space. The primitive product injection

\[
P^{p-2}(\mathbb C^{3p-5})\otimes P^2(\mathbb C^6)
\hookrightarrow
P^p(\mathbb C^{3p+1})
\]

gives \(R_{p+2}\ge14R_p\). Meanwhile,

\[
2d_p-4=9p^2+3p-6,
\qquad 2d_{p+2}-4<2(2d_p-4)
\quad(p\ge7).
\]

Thus there is one nonempty coefficient open on which no two independent primitive quadratic symbols have a commutator annihilating \(\beta\).

## Restricted radical

Take \(\beta\) in the preceding coefficient open and in the maximal-rank locus of the restricted family \(Q_\beta\). If \(a,b\in\ker Q_\beta\), extend them to local kernel sections on this maximal-rank locus. Differentiating the identity \(Q_\beta(a,b)=0\) in an arbitrary coefficient direction \(\delta\beta\) gives

\[
0=\Omega\bigl(\delta\beta,[J_a,J_b]\beta\bigr).
\]

The derivatives of the kernel sections contribute zero because each section is in the radical of the restricted form. Nondegeneracy of \(\Omega\) implies

\[
[J_a,J_b]\beta=0.
\tag{22}
\]

The pair-incidence exclusion says that the images of \(a,b\) in \(Y_1/\mathbb C a_0\cong Z\) are dependent. Therefore

\[
\dim\ker Q_\beta\le2.
\]

The line \(\mathbb C a_0\) is always in this radical. Its ambient dimension \(\dim Y_1=\binom{3p+1}{2}\) has the parity of \(m\); the rank of an alternating form is even. This proves (3). Since \(\ker S_\beta\cap Y_1\subseteq\ker Q_\beta\), it also proves (4).

## Remaining boundary

The result supplies actual commutator rank lower bounds and a genuine generic minimal-corank theorem on \(Y_1\). It does not replace the full symbol space \(Y=\Lambda^{2m}H\) by \(Y_1\). A moving radical in \(Y\) can have small intersection with \(Y_1\), and the coupling to the higher primitive symbol components is not controlled by (3). No bounded corank for the full Schur form or for the endpoint matrix follows here.
