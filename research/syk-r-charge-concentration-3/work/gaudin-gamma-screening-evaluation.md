# Charge-correct screening model for the boundary amplitude

Date: 2026-10-28. Status: the charged vertex realization and the precise obstructions to direct screening and inverse-Shapovalov evaluation below are proved; independent review is pending. No primary-source theorem matching the complete dressed amplitude has been identified, and $\gamma_{p-1}\ne0$ remains unproved.

The unit [entry](../ENTRY.md) and the [exact boundary-screening note](gaudin-boundary-screening-pair.md) were reread in full. This continuation checks the charge modes and contravariance of the actual operator against primary screening and conformal-block constructions. It retains the cutoff and finite projection. No finite-$p$ rank calculation, cofactor computation, result-record edit, or commit is used.

## Exact amplitude retained

Let $p\ge2$, $n=p-1$, and use the stable Fock form

$$
\langle s_\lambda,s_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda.
\tag{1}
$$

Write

$$
q_r=h_r[2X],\qquad E_r=e_r[2X],\qquad
\mathsf a_r=[u^r]\exp\left(\sum_{m\ge1}u^m\partial_{s_m}\right),
$$

and keep the actual operator

$$
\mathcal T_n
=\sum_{r=0}^{n}\binom{2n}{r}^{-1}M_{E_r}\mathsf a_r.
\tag{2}
$$

The inherited strict accretivity supplies its inverse through stable degree $p$. Put

$$
\mathsf V(z)
=\exp\left(2\sum_{m\ge1}\frac{s_mz^m}{m}\right)
\exp\left(-\sum_{m\ge1}z^{-m}\partial_{s_m}\right),
\qquad
\mathsf V_j=[z^j]\mathsf V(z).
\tag{3}
$$

The exact scalar is

$$
\boxed{
\gamma_n=(-1)^p
\left\langle
\mathsf V_p(\mathcal T_n^*)^{-1}\mathsf V_p1,\,
h_{2p}
\right\rangle_{1/2}.
}
\tag{4}
$$

The real Fock convention fixes the order; the equivalent Hermitian formula uses the usual conjugations. The inverse in (4) acts only on the intermediate oscillator degree $p$.

The word screening in (4) refers initially to the oscillator modes (3). To compare (4) with a theorem about charged contour screenings, the zero modes must be restored.

## Charge completion and actual mode number

Define Heisenberg operators

$$
a(-m)=2s_m,\qquad a(m)=m\partial_{s_m}\quad(m>0),
\qquad
[a(m),a(-k)]=2m\,\delta_{mk}.
\tag{5}
$$

This normalization is compatible with (1): $a(m)^*=a(-m)$. Adjoin charge states $|c\rangle$ with

$$
a(0)|c\rangle=2c|c\rangle,
\qquad e^\alpha|c\rangle=|c+1\rangle,
\qquad (\alpha,\alpha)=2.
\tag{6}
$$

For the integral lattice charges used below, choose the rank-one cocycle normalization with these raising factors equal to one. The full positive-root field is

$$
\mathsf Y_+(z)
=\mathsf V(z)e^\alpha z^{a(0)}
=\sum_{m\in\mathbb Z}e_mz^{-m-1}.
\tag{7}
$$

On a charge-$c$ state it acts by

$$
\mathsf Y_+(z)(F|c\rangle)
=z^{2c}\mathsf V(z)F\,|c+1\rangle.
\tag{8}
$$

This is the charge factor retained explicitly in [Ginzburg–Schechtman, Sections 6.1 and 6.4](https://arxiv.org/pdf/q-alg/9704014#page=17). Their normalization has Heisenberg commutator $2m$ and full vertex factor $z^{2\alpha\beta}$; (5)--(8) use $\beta=1$.

In particular,

$$
\boxed{
e_m(F|c\rangle)
=\mathsf V_{-m-1-2c}F\,|c+1\rangle.
}
\tag{9}
$$

Starting from charge zero, the two literal oscillator modes in (4) are therefore

$$
e_{-p-1}|0\rangle=q_p|1\rangle,\qquad
e_{-p-3}(F|1\rangle)=\mathsf V_pF\,|2\rangle.
\tag{10}
$$

Extend $(\mathcal T_n^*)^{-1}|_{\Lambda_p}$ to that intermediate charge-one sector by leaving the charge unchanged; denote this operator by $\mathsf R_n$. Then the charge-correct version of (4) is

$$
\boxed{
\gamma_n=(-1)^p
\left\langle
e_{-p-3}\mathsf R_ne_{-p-1}|0\rangle,\,
h_{2p}|2\rangle
\right\rangle.
}
\tag{11}
$$

Thus there is an exact charged descendant matrix element. Its second mode differs from its first by two. Its bra is also a specified oscillator descendant in charge two, rather than a charge-zero vacuum.

For the standard conformal vector
$L_m=\frac14\sum_j:a(m-j)a(j):$, one has central charge one and

$$
L_0(F|c\rangle)=(\deg F+c^2)F|c\rangle.
\tag{12}
$$

The intermediate and final conformal weights in (11) are respectively $p+1$ and $2p+4$, agreeing with the mode shifts in (10). The first state is the ordinary translation descendant
$q_p|1\rangle=L_{-1}^p|1\rangle/p!$.

## Two equal oscillator modes are not two zero-mode screenings

At central charge one, the full fields of charges $\pm\alpha$ have conformal weight one. Their residues are the usual zero-mode screenings. The total-derivative Virasoro identity underlying this fact is [Ginzburg–Schechtman, Section 7.1](https://arxiv.org/pdf/q-alg/9704014#page=23).

A positive zero-mode screening $Q_+=e_0$ acts on charge $c$ by

$$
Q_+(F|c\rangle)=\mathsf V_{-2c-1}F\,|c+1\rangle.
\tag{13}
$$

To make its first oscillator mode equal to $\mathsf V_p$, one must choose

$$
c=-\frac{p+1}{2}.
$$

After that application the charge has increased by one. The next positive zero-mode screening is consequently $\mathsf V_{p-2}$, and the successive oscillator modes are

$$
\mathsf V_p,\quad\mathsf V_{p-2},\quad
\mathsf V_{p-4},\ \ldots.
\tag{14}
$$

The intermediate operator in (4) preserves charge, so it does not reset this shift.

**Zero-mode obstruction.** The product
$\mathsf V_p(\mathcal T_n^*)^{-1}\mathsf V_p$
cannot be identified with two consecutive positive zero-mode screenings with a charge-preserving middle operator. If the first mode is made a zero mode by the charge choice above, the second literal $\mathsf V_p$ is the full current mode $e_{-2}$, rather than $e_0$.

Equivalently, under that charge choice the first step preserves $L_0$, while the second literal $\mathsf V_p$ raises $L_0$ by two. A product of zero-mode screenings would preserve $L_0$ at both steps. This is a uniform charge calculation and does not depend on a finite example.

The obstruction is to this direct identification. Additional charge-changing insertions or a different descendant contour expression may be considered, but their effect on both the inverse and the bra in (11) would have to be derived.

## What the primary screening nontriviality theorem supplies

[Tsuchiya–Kanie, Theorem 3.8 and Proposition 4.4](https://ems.press/content/serial-article-files/42320) construct integrated products of charged vertex operators over specified twisted cycles. Under the stated source/target charge and background-charge conditions, the integral is a Virasoro intertwiner; their nontriviality result gives a nonzero singular image of an appropriate highest vector, or a vector mapping to the target vacuum in the opposite degree range. The theorem and its defining charge formulas were checked in the primary paper.

There are three unresolved identifications before that result could evaluate (11):

* Its successive charge factors must reproduce the two distinct full modes in (10), or an explicitly equivalent contour expression.
* The inserted operator must be the inverse of the truncated sum (2), including its coefficient weights.
* Nontriviality of the resulting intertwiner must imply nonzero pairing with the particular descendant $h_{2p}|2\rangle$.

The first point already fails for the consecutive-zero-mode interpretation by (14). The other two are not consequences of nontriviality of a screening operator. In particular the inherited undressed amplitude is zero,

$$
\left\langle\mathsf V_p^21,h_{2p}\right\rangle=0
\qquad(p\ge2),
\tag{15}
$$

so the choice of matrix element is essential even when the oscillator vertex product itself is nonzero.

## The inverse is not the canonical Shapovalov sewing operator

An inverse bilinear-form matrix in a conformal-block formula is constrained by contravariance; it is not an arbitrary invertible graded matrix. The primary construction in [Fortin–Quintavalle–Skiba, Sections II A and III, equations (24) and (26)](https://arxiv.org/pdf/2409.12224#page=2) uses the Virasoro Shapovalov form defined by $L_m^\dagger=L_{-m}$ and its inverse in the resolution of the identity.

The actual contraction fails this canonical identification in the charge completion above. The exact adjoint formula from the preceding note gives, for every $n\ge1$,

$$
\mathcal T_n^*1=1,\qquad
\mathcal T_n^*q_1=\left(1+\frac1n\right)q_1.
\tag{16}
$$

On charge one, $q_1|1\rangle=a(-1)|1\rangle$ and
$L_1q_1|1\rangle=2|1\rangle$. Hence

$$
\boxed{
[L_1,\mathcal T_n^*]q_1|1\rangle
=\frac2n|1\rangle\ne0.
}
\tag{17}
$$

Equivalently, the form
$B_n(u,v)=\langle u,\mathcal T_n^*v\rangle$ has vacuum normalization one, but

$$
B_n(L_{-1}|1\rangle,q_1|1\rangle)
=2\left(1+\frac1n\right)
\ne
2=B_n(|1\rangle,L_1q_1|1\rangle).
\tag{18}
$$

It is therefore not the Shapovalov form of the same free-boson Virasoro representation. Replacing it by the Hermitian form associated with $\omega\mathcal T_n$ does not repair (18), because $\omega$ is the identity on degrees zero and one. The degree-wise inverse likewise satisfies

$$
[L_1,(\mathcal T_n^*)^{-1}]q_1|1\rangle
=-\frac{2}{n+1}|1\rangle.
\tag{19}
$$

The inverse-Shapovalov formula thus cannot be inserted directly into (11). A changed representation or a pair of nontrivial basis intertwiners is not excluded, but the boundary states and vertex actions would then also need to be transformed explicitly.

There is an additional applicability limit in the cited inverse formula: its proved generic-central-charge expression assumes the parameter $t$ in $c=13-6t-6/t$ is irrational, with rational values requiring a limiting procedure. The natural charge completion here has $c=1$, hence $t=1$. This is not by itself an impossibility result, but it is another step that cannot be omitted even after an operator identification is found.

## The finite generator relations are not lattice-module quotients

The finite input and output relations must remain external to the full Heisenberg action. At the boundary under study,

$$
h_{2p}=0\quad\text{in }\mathcal G_p,
\qquad
e_p=0\quad\text{in }\mathcal G_{p-1}.
\tag{20}
$$

For the literal positive modes (5), however,

$$
\boxed{
a(2p)h_{2p}=1,\qquad
a(p)e_p=(-1)^{p-1}.
}
\tag{21}
$$

These identities follow by taking the $s_{2p}$ coefficient of $h_{2p}$ and the $s_p$ coefficient of $e_p$ in their exponential generating functions. Thus the defining finite ideals are not stable under the positive Heisenberg modes.

Consequently the finite Grassmannian quotients cannot simply be regarded as modules for this same lattice/Heisenberg vertex algebra. This does not prevent working in the full Fock module and imposing the finite projection afterward. It prevents discarding the generators in (20) before using the charged-mode identities.

The exact earlier generator anomaly is still

$$
\mathsf S_ph_{2p}=(-1)^pe_p,\qquad
\mathsf V_pe_p
=(-1)^p\left(
h_{2p}
-\sum_{j=p+1}^{2p}(-1)^je_jq_{2p-j}
\right),
\tag{22}
$$

where $\mathsf S_p=\mathsf V_p^*$. The actual finite source projector remains

$$
\Pi_\partial
=I-\frac{|q_p\rangle\langle q_p|}{p+1},
\tag{23}
$$

while the output removes the different line $\mathbb Ce_p$. Neither (22) nor (23) has been replaced by a vertex-module quotient in this note.

## Evaluation target left open

Equation (11) gives a correct charged realization of the dressed amplitude, while (14), (18), and (21) identify exact failures of three immediate theorem transfers: iterated zero-mode screening, canonical inverse-Shapovalov sewing, and a finite lattice-module quotient.

The primary results checked above do not evaluate the actual scalar. A successful conformal-block construction would need an explicit dressed intertwiner or contour operator that reproduces the inverse of (2), the full modes in (10), and the finite projection and generator correction in (22)--(23). The source match and nonvanishing of that particular matrix element remain open. The statement here is a precise limit of these tested constructions, not a claim that no broader conformal-block theorem could apply.
