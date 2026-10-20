# Finite moving-kernel local module

Status: exact local module calculation. The invariant-ring degree cut gives the universal defects \(156\) and \(564\) already used in [finite wall obstruction](nonic-finite-wall-obstruction.md). The observed modular nullity \(357\) in case \(101\) is not explained or promoted to a generic-rank assertion here.

## Invariant ring

For a full Fano-character block \(W\), let
\[
A=(\Lambda W)^{(\mathbb Z/2)^3}.
\]
Its degree-three basis consists of the seven Fano line monomials, and its degree-four basis consists of their complementary monomials. Thus
\[
A=\mathbb C\oplus U[3]\oplus U^*[4]\oplus\mathbb Ct[7],
\qquad \dim U=7.
\]
After choosing signs in the complementary basis, the only nonzero products between positive-degree basis vectors are
\[
u_i v_j=\delta_{ij}t.
\]
In particular, if \(\mathfrak m=A^{>0}\), then
\[
\mathfrak m^2=\mathbb Ct,\qquad \mathfrak m^3=0.
\]

## Nonzero-character module

Fix a nonzero character \(v\), and call the coordinate with that character \(z\). The other six coordinates form three pairs \((x_i,y_i)\) whose characters differ by \(v\). Choose labels
\[
\operatorname{wt}(z)=(0,1),\qquad
\operatorname{wt}(x_i)=(c_i,0),\qquad
\operatorname{wt}(y_i)=(c_i,1),
\]
where the \(c_i\) are the three nonzero elements of \(\mathbb F_2^2\). Set \(p_i=x_i y_i\). Let \(\tau_{\mathrm{even}}\) and \(\tau_{\mathrm{odd}}\) denote the four transverse cubic monomials choosing one coordinate from each pair and having respectively an even or odd number of \(y_i\).

The entire weight-\(v\) module \(B=(\Lambda W)_v\) has the following literal monomial basis:

| Degree | Basis |
| ---: | --- |
| \(1\) | \(z\) |
| \(2\) | \(p_1,p_2,p_3\) |
| \(3\) | The four \(\tau_{\mathrm{odd}}\) |
| \(4\) | The four \(z\tau_{\mathrm{even}}\) |
| \(5\) | \(zp_1p_2,zp_1p_3,zp_2p_3\) |
| \(6\) | \(p_1p_2p_3\) |

In these coordinates,
\[
A^3=\langle zp_i\rangle_{i=1}^3\oplus\langle\tau_{\mathrm{even}}\rangle,
\qquad
A^4=\langle p_ip_j\rangle_{i<j}\oplus\langle z\tau_{\mathrm{odd}}\rangle.
\]
The complete nonzero positive-degree action has the following support; coefficients are the exterior signs of the displayed monomials:

| Actor subspace | Source degree | Target degree | Action |
| --- | ---: | ---: | --- |
| \(\langle zp_i\rangle\subset A^3\) | \(2\) | \(5\) | Pair multiplication, zero when the pair repeats |
| \(\langle\tau_{\mathrm{even}}\rangle\subset A^3\) | \(1\) | \(4\) | \(z\) maps to the corresponding \(z\tau_{\mathrm{even}}\) |
| \(\langle\tau_{\mathrm{even}}\rangle\subset A^3\) | \(3\) | \(6\) | Complementary transverse monomial pairing |
| \(\langle p_ip_j\rangle\subset A^4\) | \(1\) | \(5\) | \(z\) maps to \(zp_ip_j\) |
| \(\langle p_ip_j\rangle\subset A^4\) | \(2\) | \(6\) | Complementary pair pairing |

All other positive-degree products vanish. In particular,
\[
\operatorname{Ann}_A(B)
=\langle z\tau_{\mathrm{odd}}\rangle\oplus\mathbb Ct,
\qquad
\mathfrak m^2 B=0.
\]
Every positive invariant annihilates \(B^{\ge4}\). Conversely, no nonzero degree-three actor annihilates \(B\): its two displayed actor subspaces are detected separately on \(B^2\) and \(B^1\). The three degree-four actors \(p_ip_j\) are detected on \(B^1\). This proves the stated annihilator is exact.

## Degree cut

For the spectator-odd wall, the two charged spectator variables give two copies of
\[
\beta:E^{10}_{29}\longrightarrow E^{19}_{29}.
\]
In a character with one nonzero full-block component, isolate the other full block:
\[
E_{29,\chi}=A\otimes K.
\]
Here \(K\) contains the nonzero full-block module \(B\), the two partial-block character modules, and the remaining neutral spectator variable. These remaining blocks have total ambient dimension \(22\), and exterior duality gives \(\dim K^d=\dim K^{22-d}\).

Write the invariant coefficient by its degree in \(A\):
\[
\beta=\beta_0+\sum_i u_i P_i+\sum_i v_i Q_i+tR.
\]
The local multiplication rules force
\[
\beta\left(U[3]\otimes K^7\oplus\mathbb Ct[7]\otimes K^3\right)
\subseteq
U[3]\otimes K^{16}\oplus\mathbb Ct[7]\otimes K^{12}.
\]
Consequently the kernel has dimension at least
\[
7\bigl(\dim K^7-\dim K^6\bigr)+\dim K^3-\dim K^{12},
\]
whenever this number is positive.

Let \(b\) be the number of nonzero partial-block characters. The local character polynomials are
\[
\begin{aligned}
B(t)&=t+3t^2+4t^3+4t^4+3t^5+t^6,\\
D(t)&=1+t+3t^2+11t^3+11t^4+3t^5+t^6+t^7,\\
F(t)&=2t+6t^2+8t^3+8t^4+6t^5+2t^6,
\end{aligned}
\]
and
\[
K(t)=B(t)D(t)^{2-b}F(t)^b(1+t).
\]
The relevant coefficients are:

| \(b\) | \(\dim K^3\) | \(\dim K^6\) | \(\dim K^7\) | \(\dim K^{12}\) | Source-minus-target cut |
| ---: | ---: | ---: | ---: | ---: | ---: |
| \(0\) | \(22\) | \(576\) | \(1{,}224\) | \(5{,}180\) | \(-622\) |
| \(1\) | \(16\) | \(568\) | \(1{,}312\) | \(5{,}068\) | \(156\) |
| \(2\) | \(4\) | \(600\) | \(1{,}392\) | \(4{,}984\) | \(564\) |

Thus the cases \(111\) and \(121\) have universal defects at least \(156\) and \(564\) per \(\beta\) block. Their full spectator-odd wall contains two copies. This is a coefficient-independent dimension argument; it does not assume that a sampled modular rank is generic.

The same cut does not explain the observed \(357\) in case \(101\). The exact local module above is available for future elimination arguments, but no further rank claim follows from its nilpotence alone.
