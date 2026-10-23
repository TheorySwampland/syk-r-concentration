# Compatibility source-lift obstruction

Date: 2026-10-23. Author: Lacia research team.

Status: proved identification of the primitive obstruction and a conditional common-line normal form; not independently reviewed. No exclusion of compatibility rank six or RC conclusion is claimed.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. The [actual product identity](actual-compatibility-product-identity.md) supplies the product identities and ambient deformation used below; their proofs are not repeated.

## Actual source and known product

Write
\[
q=2s+3\ge5,\qquad m=3q-1,\qquad n=m/2=3s+4,
\qquad E=\Lambda W,\qquad H=\omega^{s-1}.
\]
Retain the same coefficient, quartet, source, and unique primitives:
\[
\beta a=0,\qquad c=Ha,\qquad
\beta b_i=Q_i c,\qquad Q_1=\omega,
\qquad
k_{ij}=Q_i b_j-Q_j b_i,\qquad p_{ij}=b_i b_j.
\tag{1}
\]
The degrees of \(a,c,H,Q_i,p_{ij}\) are even, while those of \(\beta,b_i,k_{ij}\) are odd.

On the generic coefficient open of the linked product theorem, the actual identities include
\[
ab_i=0,\qquad \beta p_{ij}=0,\qquad
k_{ij}b_\ell=-Q_\ell p_{ij},\qquad k_{ij}k_{r\ell}=0.
\tag{2}
\]
In particular \(\beta p_{ij}=0\) is already proved. The unresolved source-lift condition below is stronger than this identity.

For a fixed pair, set
\[
\beta_t=\beta+t k_{ij},\qquad c_t=c-tp_{ij}.
\tag{3}
\]
The same primitives satisfy \(\beta_t b_\ell=Q_\ell c_t\) and \(\beta_t c_t=0\) exactly for every scalar \(t\). These are ambient identities. For \(s\ge2\), they do not yet give an actual source \(a_t\) with \(c_t=Ha_t\) and \(\beta_ta_t=0\).

## Top primitive obstruction

Assume \(s\ge2\), and let \(P^r\subset E^r\) denote the primitive representation for \(\omega\).

**Proposition.** The quotient algebra by \(H\) has top nonzero degree \(2q-4\), with
\[
\boxed{
\left(E/(H)\right)^{2q-4}\cong
\omega^{s-2}P^{q+3},
\qquad
\operatorname{Ann}_E(H)^{q+3}=P^{q+3}.
}
\tag{4}
\]
Consequently,
\[
\boxed{
p_{ij}\in H E^{q+1}
\quad\Longleftrightarrow\quad
\operatorname{top}(p_{ij}\eta)=0
\quad\text{for every }\eta\in P^{q+3}.
}
\tag{5}
\]

To prove (4), a primitive string of base degree \(r\) has terms
\[
P^r,\ \omega P^r,\ \ldots,\ \omega^{n-r}P^r.
\]
Modulo \(\omega^{s-1}\), only the first \(s-1\) terms of a string survive. The greatest possible degree is
\[
n+(s-1)-1=4s+2=2q-4.
\]
Equality requires primitive base degree \(q+3\) and power \(s-2\), proving the first formula. At degree \(q+3\), only the primitive summand is killed by \(\omega^{s-1}\): every other summand has at least one preceding power and enough remaining string length. This proves the second formula.

The annihilator under the perfect top-wedge pairing of \(H E^{q+1}\subset E^{2q-4}\) is precisely \(\operatorname{Ann}(H)^{q+3}\). This gives (5). If the obstruction is represented by \(\omega^{s-2}\psi\), its pairing with a test vector is
\[
(\psi,\eta)\longmapsto
\operatorname{top}(\omega^{s-2}\psi\eta),
\qquad \psi,\eta\in P^{q+3},
\]
the nondegenerate primitive pairing.

This locates the obstruction at exactly the last nonzero layer of \(E/(H)\). The equations \(\beta b_i=Q_iHa\), \(\beta a=0\), \(ab_i=0\), \(\beta p_{ij}=0\), and the closed-product equations all have degrees strictly above \(2q-4\). An additional condition \(a^2=0\), available for an appropriate limiting physical source, also has degree \(2q+2>2q-4\). All these equations become automatic after passage to \(E/(H)\).

In contrast, products of two degree-\((q-2)\) classes span the quotient's nonzero top layer: every exterior monomial of degree \(2q-4\) splits into two monomials of degree \(q-2\), and this surjectivity descends to the quotient. Thus the known product conditions, including \(a^2=0\), do not eliminate the obstruction by quotient multiplication alone. This is a limitation of that argument, not an exterior counterexample satisfying (1).

## Source tangent test

Choose a local source section over the coefficient open, and write \(a_\xi\) for its derivative in an arbitrary direction \(\xi\in E^q\). Put
\[
S_a=\operatorname{span}\{a,a_\xi:\xi\in E^q\}.
\]
Differentiating \(ab_j=0\) and multiplying by \(b_i\) gives
\[
a_\xi b_jb_i+a b_{j,\xi}b_i=0.
\]
The second term vanishes because \(ab_i=0\). Therefore \(a_\xi p_{ij}=0\). Together with (2), this proves the exact test-space identity
\[
\boxed{
p_{ij}\bigl(\beta E^3+E^2S_a\bigr)=0.
}
\tag{6}
\]
The obstruction in (5) consequently vanishes on
\[
P^{q+3}\cap\bigl(\beta E^3+E^2S_a\bigr).
\]
A sufficient additional bridge would be
\[
P^{q+3}\subseteq\beta E^3+E^2S_a.
\tag{7}
\]
No such spanning statement is proved here. The derivatives depend on a local choice of source section, so (7) cannot be inferred from an unrestricted dimension count on possible derivative values.

## Actual cycle after division

Ambient Lefschetz makes
\[
H:E^{q+1}\longrightarrow E^{2q-4}
\]
injective. Thus if \(p_{ij}=H\alpha\), its preimage \(\alpha\in E^{q+1}\) is unique. The only possible lift of (3) is then
\[
a_t=a-t\alpha.
\]
Since \(ak_{ij}=0\) follows from (2),
\[
\beta_ta_t=-t\,\beta\alpha-t^2k_{ij}\alpha.
\]
Hence the linear deformation is an actual source family exactly when
\[
\boxed{
\beta\alpha=0,\qquad k_{ij}\alpha=0.
}
\tag{8}
\]
The known equations \(\beta p_{ij}=0\) and \(k_{ij}p_{ij}=0\) only give these equations after multiplication by \(H\). They do not permit cancellation of \(H\) in degree \(2q+1\).

If the entire source family must additionally remain square-zero, then \(a_t^2=0\), together with \(a^2=0\), requires \(a\alpha=0\) and \(\alpha^2=0\). These are further source conditions.

For \(q=5\), one has \(H=1\). Division is automatic, and the linked ambient identities already prove the actual source equations. The resulting affine family supplies no rank-six contradiction by itself.

## Conditional common-line normal form

Suppose every \(k_{ij}\) is divisible by one nonzero vector \(x\in W\). Write bars for projection to \(\bar E=\Lambda(W/\mathbb Cx)\). Assume that the projected quartet contains an independent pair \(P,R\) for which
\[
\bar E^{q-4}
\xrightarrow{h\mapsto(\bar P h,\bar R h)}
(\bar E^{q-2})^2
\xrightarrow{(u,v)\mapsto\bar P v-\bar R u}
\bar E^q
\tag{9}
\]
is exact in the middle, and that multiplication by \(\bar P\) is injective in degree \(q-2\).

These are explicit quotient hypotheses. Exactness for the ambient pencil before quotienting by the moving line \(x\) does not, by itself, supply (9).

Since all projected compatibility forms vanish, (9) gives a common projected primitive \(\bar h\). Injectivity of \(\bar P\) then gives \(\bar b_i=\bar Q_i\bar h\) for the entire quartet. Choose a lift \(h\in E^{q-4}\). There are forms \(d_i\in E^{q-3}\) such that
\[
\boxed{
b_i=Q_i h+x d_i,\qquad
k_{ij}=x(Q_i d_j-Q_j d_i).
}
\tag{10}
\]
Here \(h\) is odd and the \(d_i\) are even. Their parities give the exact product identity
\[
\boxed{
p_{ij}=h k_{ij}.
}
\tag{11}
\]
Indeed, \(h^2=x^2=0\), and expanding \(b_i b_j\) leaves
\[
-x h(Q_i d_j-Q_j d_i)=h k_{ij}.
\]
Changing the lift \(h\) by a multiple of \(x\) does not change (11).

Define the residual for the chosen lift by
\[
r=c-\beta h.
\]
The division equations become
\[
\boxed{
\beta x d_i=Q_i r,\qquad
\beta r=0,\qquad
\bar Q_i\bar r=0.
}
\tag{12}
\]
Thus the quotient residual is a literal joint annihilator; it has not been proved zero.

Let \(\mathcal K=\operatorname{span}\{k_{ij}\}\). Equation (11) identifies the product map of the linked theorem with \(z\mapsto hz\) on all of \(\mathcal K\). For every \(z\in\mathcal K\), put
\[
\beta_z=\beta+z,\qquad c_z=c-hz.
\tag{13}
\]
The same primitives give \(\beta_zb_i=Q_ic_z\). Moreover \(\beta_zc_z=0\), since \(\beta hz=0\), \(cz=0\), and \(z h z=-h z^2=0\). Thus the conditional common-line branch admits the full affine family (13), including all six curvature directions at rank six.

Most importantly, the chosen gauge residual is exactly invariant:
\[
\boxed{
c_z-\beta_z h
=c-hz-\beta h-zh
=c-\beta h=r.
}
\tag{14}
\]
The cancellation uses the oddness of both \(h\) and \(z\). This is an ambient affine family with fixed primitives and fixed residual. It does not remove the divisibility obstruction (5), the actual cycle conditions (8), or the quotient residual in (12).

The general rank-six case, the quotient hypothesis for a moving common line, and the physical lift of (13) remain open in this note.
