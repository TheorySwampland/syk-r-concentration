# Obstruction for a fixed-body family of eight powers

Date: 2026-10-23. Author: Lacia research team.

Status: an exact ambient-kernel calculation and a uniform dimension obstruction, not independently reviewed. The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The family obtained by varying three diagonal symplectic-plane weights has a common ambient kernel that is too large. For every odd \(q\ge7\), that kernel contains nonboundary cycles for every coefficient. This excludes joint column injectivity within this particular family, even if every member of the family is used.

## Fixed family

Let

\[
q=2s+3\ge5,\qquad
R=H\oplus U_1\oplus U_2\oplus U_3\oplus\mathbb Cz,
\qquad
\dim H=6s,\quad\dim U_i=2.
\]

Put \(W=H\oplus U_1\oplus U_2\oplus U_3\), so \(\dim R=6s+7=3q-2\). Fix a symplectic two-form \(x\) on \(H\), and nonzero plane volumes \(\eta_i\in\Lambda^2U_i\). The maximal-rank two-forms under consideration are

\[
\Omega_t=x+t_1\eta_1+t_2\eta_2+t_3\eta_3,
\qquad t_i\ne0.
\]

Their \(s\)-th powers span exactly the multipliers

\[
F_I=x^{s-|I|}\eta_I,
\qquad
I\subseteq\{1,2,3\},\quad |I|\le\min(s,3).
\tag{1}
\]

Indeed, the expansion of \(\Omega_t^s\) has these distinct squarefree parameter monomials, all with nonzero coefficients. Restricting to \(t_i\ne0\) does not change their span. The span has at most eight dimensions and has eight dimensions once \(s\ge3\).

Define the horizontal common ambient kernel

\[
J=\bigcap_I\ker\left(
F_I:\Lambda_W^{q+1}\longrightarrow\Lambda_W^{2q-2}
\right).
\tag{2}
\]

## Exact kernel

Write \(P_H^h\) for the primitive degree-\(h\) representation of \(H\), with \(P_H^h=0\) when \(h>3s\) or \(h<0\).

**Theorem.** For every \(s\ge1\),

\[
\boxed{\qquad
J=
\bigoplus_{S\subseteq\{1,2,3\}}
\left(\bigotimes_{i\in S}U_i\right)
\otimes P_H^{2s+4-|S|}.
\qquad}
\tag{3}
\]

The embedding in (3) uses one vector from each plane in \(S\), no vector from the other planes, and no additional factor of \(x\) or \(\eta_i\).

To prove this, fix the set \(S\) of singly occupied planes, put \(k=|S|\), and let \(A\subseteq\{1,2,3\}\setminus S\) be the set of doubly occupied planes, with \(j=|A|\). After the Lefschetz decomposition on \(H\), a source component has the form

\[
u_S\eta_Ax^a\rho,
\qquad
\rho\in P_H^h,
\qquad
h+2a+k+2j=2s+4,
\qquad 0\le a\le3s-h.
\tag{4}
\]

Multiplication by \(F_I\) is zero when \(I\) meets \(S\cup A\). Otherwise it is a nonzero scalar multiple of

\[
u_S\eta_{A\cup I}x^{a+s-|I|}\rho
\]

unless the displayed \(H\)-string power exceeds its top. For a fixed \(I\), distinct eligible sets \(A\) have distinct unions \(A\cup I\); distinct primitive degrees also remain in distinct Lefschetz summands. Thus these tests allow no cancellation between different components in (4).

There are \(u=3-k-j\) empty planes. The strongest string test uses \(|I|=\min(s,u)\), so common annihilation is equivalent to

\[
a+s-\min(s,u)>3s-h.
\tag{5}
\]

If \(u\ge s\), this contradicts \(a\le3s-h\). If \(u<s\), substitute (4) into (5). The result is

\[
a+j<1.
\]

Therefore \(a=j=0\). The remaining requirement \(u<s\) is exactly the primitive-degree condition \(2s+4-k\le3s\). This proves (3), including the small ranges where some displayed primitive spaces vanish.

In particular, writing \(p_h=\dim P_H^h\),

\[
\boxed{\qquad
\dim J=p_{2s+4}+6p_{2s+3}+12p_{2s+2}+8p_{2s+1}.
\qquad}
\tag{6}
\]

For \(0\le h\le3s\), one has \(p_h=\binom{6s}{h}-\binom{6s}{h-2}\).

## Uniform dimension obstruction

Assume \(s\ge2\), and put \(B_s=\binom{6s}{2s}\). Keeping only the last two nonnegative summands of (6) gives

\[
\frac{\dim J}{B_s}
\ge
12\left[
\frac{(4s)(4s-1)}{(2s+1)(2s+2)}-1
\right]
+8\left[
\frac{4s}{2s+1}-\frac{2s}{4s+1}
\right].
\]

The two bracketed expressions satisfy, uniformly for \(s\ge2\),

\[
\frac{(4s)(4s-1)}{(2s+1)(2s+2)}-1\ge\frac{13}{15},
\qquad
\frac{4s}{2s+1}-\frac{2s}{4s+1}\ge\frac{52}{45}.
\]

After clearing their positive denominators, the differences have numerators \(4(s-2)(32s+7)\) and \(2(s-2)(62s+13)\), respectively. Hence

\[
\frac{\dim J}{B_s}\ge\frac{884}{45}.
\tag{7}
\]

For any degree-\(q\) coefficient on \(R\), the cycle equation on \(J\) takes values in \(\Lambda_R^{2q+1}\), whose dimension is

\[
T_s=\binom{6s+7}{2s}.
\]

The exact adjacent-dimension ratio gives

\[
\frac{T_s}{B_s}
=\prod_{i=1}^{7}\frac{6s+i}{4s+i}
<\left(\frac32\right)^7
=\frac{2187}{128}.
\tag{8}
\]

Combining (7) and (8),

\[
\begin{aligned}
\dim J-T_s
&>\frac{14737}{5760}B_s
>2B_s\\
&\ge2\binom{6s}{2}
=6s(6s-1)
>6s+7.
\end{aligned}
\tag{9}
\]

The binomial comparison uses \(2\le2s\le3s\). All estimates are symbolic inequalities on the full range \(s\ge2\).

## Actual cycle and boundary

Let \(\gamma\in\Lambda^qR\) be arbitrary. The literal cycle space contained in \(J\) is

\[
Z_\gamma=J\cap\ker(\gamma\wedge-).
\]

Rank-nullity and (9) give

\[
\dim Z_\gamma\ge\dim J-T_s>\dim R.
\]

The entire degree-\((q+1)\) boundary space is \(\gamma R\), of dimension at most \(\dim R\). Therefore \(Z_\gamma\) contains nonboundary cycles. Every one of these cycles is annihilated literally by every \(F_I\), so its cohomology class belongs to every corresponding column kernel. More precisely,

\[
\boxed{\quad
\dim\bigcap_I\ker\left(
F_I:H_\gamma^{q+1}\to H_\gamma^{2q-2}
\right)
\ge\dim J-T_s-(6s+7)
>2\binom{6s}{2s}-(6s+7)>0.
\quad}
\tag{10}
\]

This conclusion holds for every coefficient and requires no lower-gap assumption. In particular, writing \(\gamma=\beta+z\alpha\) does not permit the joint map \(a\mapsto(\beta a,\alpha a)\) to be injective on \(J\): its combined target has dimension exactly \(T_s\).

## Asymptotic size and scope

For each fixed integer \(d\),

\[
\frac{\binom{6s}{2s+d}}{\binom{6s}{2s}}\longrightarrow2^d.
\]

Consequently the four terms of (6), divided by \(B_s\), tend respectively to \(12,36,36,12\). Equations (6) and (8) therefore give

\[
\boxed{\qquad
\frac{\dim J}{\binom{6s+7}{2s}}
\longrightarrow
\frac{96}{(3/2)^7}
=\frac{4096}{729}>1.
\qquad}
\tag{11}
\]

The primitive-core summand \(P_H^{q+1}\) alone has limiting ratio \(512/729\). Its omission of the three carrier sectors accounts for the factor of eight between that ratio and (11).

The obstruction concerns only the powers of \(x+t_1\eta_1+t_2\eta_2+t_3\eta_3\) with this fixed body and these fixed planes. It does not exclude multipliers obtained from arbitrary two-forms on the seven-dimensional carrier \(U_1\oplus U_2\oplus U_3\oplus\mathbb Cz\), or from varying the symplectic body itself. Those larger families remain separate possibilities.
