# A quartic avoided crossing obstructs pointwise drift damping

Status: an explicit family inside the permitted real quartic Hamiltonian class has a nearly maximal dephased local moment and positive OU drift diverging at an isolated microscopic gap. This excludes a state-independent pointwise damping inequality with forcing bounded by macroscopic data alone. It is not a counterexample to the iid high-probability ETH assertion. No nonvanishing asymptotic probability is claimed.

## An isolated pair in the specified parity sector

Let $N=8k+2$, $n=N/2=4k+1$, and $D=2^{n-1}$. Use the occupation basis with $Z_i$ eigenvalues $z_i\in\{-1,1\}$ and positive parity $\prod_i z_i=1$. Take $A=Z_1$; the sign change from $i\gamma_1\gamma_2=-Z_1$ has no effect on even moments.

Consider the diagonal quartic Hamiltonian

$$
H_{\mathrm d}=\sum_{1\le i<j\le n}J_{ij}Z_iZ_j.
$$

Each $Z_iZ_j$ is an allowed quartic Majorana monomial. Let $F=\{1,2,3,4\}$ and choose the two positive-parity configurations

$$
s=(+,+,\ldots,+),\qquad
t=(-,-,-,-,+,\ldots,+).
$$

Impose the two linear constraints

$$
\sum_{\substack{i<j\\ i,j\in F\ \text{or}\ i,j\notin F}}J_{ij}=0,
\qquad
\sum_{\substack{i\in F\\j\notin F}}J_{ij}=0.
$$

They make $E_s=E_t=0$. A generic coefficient vector on this codimension-two subspace has no other zero level and no other degeneracy in positive parity.

Here is the required genericity check. Write $v(z)_{ij}=z_iz_j$. A further equality $E_z=E_w$ would be forced by the constraints only if $v(z)-v(w)$ were constant on the within-block edges and constant on the cross edges. On the complete graph of the four labels in $F$, a nonzero constant difference would require one sign configuration to have every pair product $+1$ and the other every pair product $-1$, which is impossible on a triangle. The within-block constant is therefore zero. The ratios $w_i/z_i$ are constant on $F$ and on its complement; the complement has odd size, and the size-one case is included. Equal ratios give $w=z$ in positive parity because $n$ is odd. Unequal ratios force every cross product $z_iz_j$ to be constant, leaving only the pair $s,t$ in positive parity. The corresponding argument for $v(z)$ itself shows that only $s,t$ are forced to have zero energy. All other coincidences are proper hyperplanes and can be avoided simultaneously.

Choose such an $H_{\mathrm d}$ and, if desired, normalize $\tau H_{\mathrm d}^2=1$. At fixed $N$ all other levels have a strictly positive separation from one another and from zero.

## The quartic avoided crossing

Let $Q$ be a Hermitian product of one Majorana from each mode in $F$, with its sign chosen conveniently. It flips exactly these four occupation signs, satisfies $Q^2=I$, and partitions the occupation basis into pairs $z,z^F$. Choose phases on the selected pair so that $Q$ restricts to $\sigma_x$. On this pair, $A=Z_1$ and $Z_1Z_5$ both restrict to $\sigma_z$.

Set

$$
a=\frac12,\qquad b=\frac{\sqrt3}{2},\qquad
H_r=H_{\mathrm d}+r(aZ_1Z_5+bQ),\qquad r>0.
$$

This remains a real quartic Hamiltonian. Its selected block is exactly

$$
H_r\big|_{\operatorname{span}\{|s\rangle,|t\rangle\}}
=r(b\sigma_x+a\sigma_z),
$$

with simple central energies $\pm r$. All other levels remain simple and separated for sufficiently small $r$. The observable $A$ is block diagonal in the same occupation-pair decomposition.

For an even integer $m\ge2$, let

$$
\Phi_m(H)=\tau\bigl(\mathcal D_H(A)^m\bigr).
$$

The selected pair has diagonal values $\pm a$; every other diagonal value tends to $+1$ or $-1$ as $r\downarrow0$. Therefore

$$
\Phi_m(H_r)\longrightarrow
1-\frac2D+\frac{2a^m}{D}\ge1-\frac2D.
$$

In particular, the dephased moment stays large.

## Actual quartic noise covariance on the pair

Use the iid quartic OU directions $V_I=\Gamma_I/\sqrt M$, $M=\binom N4$. Compressing these directions to the selected pair gives the exact Bloch-coordinate covariance

$$
\frac1M\operatorname{diag}(8,8,q_z),
\qquad q_z=4(n-4).
$$

Indeed, the sixteen quartic monomials selecting one Majorana from each of the four flipped modes give eight real and eight imaginary off-diagonal matrix elements. They supply the $\sigma_x$ and $\sigma_y$ variances. The diagonal monomials $Z_iZ_j$ distinguish $s,t$ exactly when one mode lies in $F$ and the other outside, giving $4(n-4)$ copies of $\sigma_z$. The remaining compressed diagonal directions are scalar and do not change eigenvectors. All other quartic monomials have zero compression.

For a two-level Hamiltonian $x\sigma_x+y\sigma_y+z\sigma_z$, the pair contribution to $\Phi_m$ is

$$
\frac2D\left(\frac z{\sqrt{x^2+y^2+z^2}}\right)^m.
$$

Its Hessian is homogeneous of degree $-2$. At $(x,y,z)=(b,0,a)$, direct differentiation gives

$$
\begin{aligned}
&\left(8\partial_x^2+8\partial_y^2+q_z\partial_z^2\right)
\left(\frac z{\sqrt{x^2+y^2+z^2}}\right)^m\\
&\qquad=
m a^{m-2}
\left[
\frac{3m-2}{2}+\frac{9q_z(m-2)}{16}
\right]>0.
\end{aligned}
$$

The radial part of the OU generator vanishes on $\Phi_m$, since positive rescaling of $H$ leaves its eigenprojectors unchanged. Thus the actual quartic-noise generator obeys

$$
\boxed{\quad
\mathcal L\Phi_m(H_r)
=\frac{2m a^{m-2}}{DMr^2}
\left[
\frac{3m-2}{2}+\frac{9q_z(m-2)}{16}
\right]
+O_{N,m}(r^{-1}).
\quad}
$$

The remainder estimate keeps the microscopic gap explicit. In the eigenprojector Hessian, a contribution with two small denominators must stay within the selected pair. Every denominator involving an outside level remains bounded. Terms connecting the pair to outside levels therefore contribute at most $O_{N,m}(r^{-1})$; outside eigenprojectors themselves have bounded reduced resolvents. Since $A$ is block diagonal in the occupation-pair decomposition, the coefficient of $r^{-2}$ is precisely the compressed-pair Hessian above.

For example, at $m=2$ this becomes

$$
\mathcal L\Phi_2(H_r)=\frac8{DMr^2}+O_N(r^{-1})\longrightarrow+\infty.
$$

One must not identify the compressed-pair positive and negative square terms with the full completed-square forms. Outside-pair noise can contribute $r^{-2}$ to both full squares and cancel in their difference. The claim here concerns the full generator, whose leading coefficient is obtained directly from the eigenprojector Hessian.

## Scope of the obstruction

At each fixed $N$, all coefficients, $\tau H_r^2$, and $\|H_r\|$ stay bounded as $r\downarrow0$, while $\Phi_m$ stays near one and its OU drift diverges positively. Thus an inequality of the form

$$
\mathcal L\Phi_m\le-c_N\Phi_m+R_N
$$

cannot hold pointwise for every permitted quartic Hamiltonian if $R_N$ stays bounded along this family and does not retain microscopic gap or current information.

The example can also be placed near a simple macroscopic reference. Let $\ell=(n-1)/2=2k$ and start with

$$
H_{\mathrm{match}}
=\ell^{-1/2}
\left(\sum_{j=1}^{k}Z_{2j-1}Z_{2j}
-\sum_{j=k+1}^{2k}Z_{2j-1}Z_{2j}\right).
$$

It obeys the two pair constraints, has variance one, norm $\sqrt\ell$, and $P_4(H_{\mathrm{match}}^2)=0$ because distinct matching terms have disjoint Majorana supports. Its positive-parity density is the normalized binomial law and has a positive central mass. An arbitrarily small generic diagonal perturbation within the same constraint subspace, followed by normalization, removes the unwanted degeneracies. At fixed $N$, continuity permits retaining bounded norm and an arbitrarily small quartic-square component before adding the avoided crossing. This does not assert that the family satisfies every typical iid event.

For each fixed sufficiently small $r>0$, the constructed spectrum is simple and the positive drift is strict. Both properties persist on an open neighborhood in the full quartic coefficient space, which has positive Gaussian probability at that fixed $N$. The neighborhood may be extremely small and may shrink rapidly with $N$ or $r$. No lower bound uniform in $N$ on its probability is obtained.

Accordingly, this excludes a pointwise comparison based only on the exact channel and bounded macroscopic data. It does not exclude an iid high-probability comparison with additional typical-event input, and it does not decide strong subsystem ETH.
