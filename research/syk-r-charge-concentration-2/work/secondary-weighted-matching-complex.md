# Weighted matching complex for the secondary module

Date: 2026-10-25. Author: Lacia.

Status: an exact algebraic and representation-theoretic identification, awaiting independent review. The universal secondary obstruction is the cohomology of one weighted odd multiplication operator, and hence a specified component of a mixed matching complex. Both coefficient families and their compatibility are retained. No new vanishing follows merely from this identification. The unit entry was reread in full; no finite exterior instance, enumeration, or numerical rank computation is used.

## Weighted odd form

Let $q\ge7$ be odd, let $\dim W=N=3q-3$, and put $E=\Lambda W$. Introduce one odd exterior generator $e$ of weight $5$, while every vector of $W$ has weight $1$. Thus

$$
\widehat E=E\otimes\Lambda(e),
\qquad
\widehat E^j=E^j\oplus eE^{j-5}.
\tag{1}
$$

Weighted degree has the same parity as ordinary exterior degree. Work over the polynomial ring in the independent full coefficients of $\eta\in E^q$ and $H\in E^{q-5}$, and define

$$
C=\eta+eH.
\tag{2}
$$

Both terms are odd and have weight $q$. Since $e^2=\eta^2=0$ and $H$ is even, one has $C^2=0$.

For $d\in E^{q+1}$ and $c\in E^{q-4}$, the literal multiplication equation is

$$
C(d+ec)=\eta d+e(Hd-\eta c).
\tag{3}
$$

Consequently the universal secondary quotient is exactly

$$
\boxed{
\mathcal Q\cong H_C^{q+1}(\widehat E),
\qquad
(c,d)\longleftrightarrow d+ec.
}
\tag{4}
$$

The incoming term is precisely $C v=\eta v+eHv$ for $v\in W$. There is no additional incoming term containing $e$, since weighted degree $1-5$ is negative. Thus (4) preserves the forced module, rather than adding or dropping boundaries.

## Actual four-term complex

The residue containing weighted degree $1$ has the four terms

$$
\boxed{
0\longrightarrow W
\xrightarrow{C}
E^{q+1}\oplus eE^{q-4}
\xrightarrow{C}
E^{2q+1}\oplus eE^{2q-4}
\xrightarrow{C}
eE^{3q-4}
\longrightarrow0.
}
\tag{5}
$$

The endpoint dimensions are both $N$, and the two middle dimensions agree by exterior duality on $W$. The weighted top degree is $N+5=3q+2$, so (5) is self-dual. Its middle form is symmetric: for two source pairs, top-degree multiplication gives

$$
\mathcal B_{H,\eta}((d,c),(d',c'))
=\operatorname{top}_W\bigl(Hdd'-\eta(dc'+cd')\bigr).
\tag{6}
$$

The incoming image in (5) lies in its radical because $C^2=0$. Generic secondary minimality is exactly exactness at the first middle term, and by duality at both middle terms, after the endpoint maps attain their established ranks.

This weighted reinterpretation does not prove minimality. The residue has zero Euler characteristic and its two middle degrees are tied around the weighted center. Moreover, the weighted exterior algebra is a different object from an unrestricted ordinary exterior algebra on $3q+2$ generators. No RC conclusion is inferred from the notation $C$ alone.

## Bihomogeneous component

For the secondary bidegree, write

$$
\deg_{H,\eta}d=(a,b),
\qquad
\deg_{H,\eta}c=(a+1,b-1),
\qquad m=a+b.
\tag{7}
$$

Negative coefficient degrees mean a zero summand. The number of $H$ coefficients minus the exterior occurrence of $e$ is the invariant integer $a$. In the dual determinant complex, it becomes $a+1$ occurrences of the distinguished color.

Let

$$
s=a+1,
\qquad
M_0=qb+(q-5)a+2q-4.
\tag{8}
$$

Here $M_0$ counts ordinary clones and $s$ counts distinguished clones. These counts remain unchanged under both terms of the differential (2).

## Mixed matching complex

Take disjoint labeled sets $O,Z$ with $|O|=M_0$ and $|Z|=s$. Define $\mathcal X_q(M_0,s)$ to be the matching complex whose allowed edges are

* every $q$-subset of $O$;
* every subset consisting of one member of $Z$ and $q-5$ members of $O$.

A face is a set of pairwise disjoint allowed edges. The two edge sizes are $q$ and $q-4$, both odd. The symmetric groups $\mathfrak S_{M_0}\times\mathfrak S_s$ act by relabeling the two clone sets.

Let

$$
T_{a,b}
=\operatorname{Hom}_{\mathfrak S_s}
\left(\operatorname{sgn}_s,
\widetilde H_{m-1}(\mathcal X_q(M_0,s);\mathbb C)\right),
\tag{9}
$$

an $\mathfrak S_{M_0}$-representation. Then the exact analogue of the [universal matching identification](universal-cycle-matching-complex.md) is

$$
\boxed{
(\mathcal Q_{a,b})^*\otimes\det W
\cong\mathbb S_{T_{a,b}\otimes\operatorname{sgn}_{M_0}}(W).
}
\tag{10}
$$

Here $\mathbb S_T(W)=(T\otimes W^{\otimes M_0})_{\mathfrak S_{M_0}}$. In particular, if $T_{a,b}=\bigoplus_\lambda[\lambda]^{h_\lambda}$, then

$$
\boxed{
\mathcal Q_{a,b}\ne0
\quad\Longleftrightarrow\quad
h_\lambda>0\text{ for some }\lambda_1\le3q-3.
}
\tag{11}
$$

The distinguished sign-isotypic condition and the ordinary partition-width condition are both essential.

To prove (10), first take the sign-isotypic part for $\mathfrak S_s$ on the augmented matching chains. A face with two unmatched distinguished clones has a stabilizer transposition acting trivially on its orientation and negatively under the sign character, so it is killed. Every surviving face therefore uses either $a$ or $a+1$ distinguished edges.

For the ordinary colors, apply the same sign projection and clone normalization as in the cited universal proof. Each edge and the ordinary unmatched set must have distinct colors. Repeated coefficient edges survive: exchanging two identical colored edges exchanges an odd number of clone pairs, agreeing with the face-orientation sign. This holds for both edge sizes $q$ and $q-4$. After the full sign twist, permutations of equal-type edges act symmetrically, giving the ordinary polynomial coefficient factors for $\eta$ and $H$ separately.

Deleting an edge gives the corresponding coefficient derivative and restores its exterior colors. The apolar factorial pairing changes these derivatives to the transpose of ordinary coefficient multiplication, exactly as in the universal proof. Since both edge types have odd parity, the same stage-sign normalization applies to both. Thus the differential is the transpose of (3), including its minus sign, rather than two independent coefficient actions.

At face size $j$, if $h$ distinguished edges are used, the ordinary unmatched count is

$$
r=M_0-qj+5h.
\tag{12}
$$

The surviving possibilities at $j=m-1,m,m+1,m+2$ are precisely the determinant-dual terms of (5):

| Face size | Distinguished edges | Ordinary unmatched count | Distinguished unmatched count |
| --- | ---: | ---: | ---: |
| $m-1$ | $a$ | $3q-4$ | $1$ |
| $m$ | $a$ | $2q-4$ | $1$ |
| $m$ | $a+1$ | $2q+1$ | $0$ |
| $m+1$ | $a$ | $q-4$ | $1$ |
| $m+1$ | $a+1$ | $q+1$ | $0$ |
| $m+2$ | $a+1$ | $1$ | $0$ |

Smaller stages have ordinary unmatched count greater than $N$ and vanish after the Schur functor; larger stages are impossible. Terms whose edge counts would be negative are absent. Exactness of finite-group isotypic projection and of the Schur functor over $\mathbb C$ permits passage to homology, proving (10). The sign twist transposes ordinary partitions, giving (11).

## Coefficient persistence

The [saturation theorem](secondary-universal-polynomial-kernel.md) proves that $\mathcal Q$ is torsion-free over the full polynomial coefficient ring. Consequently a nonzero class in bidegree $(a,b)$ remains nonzero after multiplication by every nonzero coefficient monomial. In the notation of (7),

$$
\boxed{
\mathcal Q_{a,b}\ne0
\quad\Longrightarrow\quad
\mathcal Q_{a+r,b+s}\ne0
\qquad(r,s\ge0).
}
\tag{13}
$$

Thus a single compatible secondary class would force the width-restricted mixed matching homology in (11) to persist throughout that northeast quadrant. The ordinary universal $\eta$-cycle module does not replace this saturated secondary quotient in (13).

A useful sufficient target follows. If, for each fixed $b$, vanishing can be proved at arbitrarily large $a$, then $\mathcal Q=0$. More quantitatively, a mixed estimate proving

$$
\mathcal Q_{a,b}=0\quad\text{whenever }b-c_q a<D_q,
\qquad c_q>0,
\tag{14}
$$

would force full secondary closure, for any finite $D_q$: every hypothetical nonzero bidegree could be shifted far enough in the $H$ direction to enter (14), contradicting (13). No estimate of the form (14) is established here. It identifies why the effect of increasing the independent even-coefficient degree is central to a mixed spectral argument.

## Scope

The established exclusions of $H$-degrees zero and one become vanishing statements for the distinguished-sign components with one and two distinguished clones. The coefficient-degree bounds for universal $\eta$ cycles remain necessary conditions on (4), since every secondary cycle still satisfies $\eta d=0$.

The mixed complex retains the additional equation $Hd=\eta c$. A nonzero class in the ordinary $q$-uniform matching complex does not automatically extend to a class of (9), just as an $\eta$-cycle need not solve that equation. Conversely, an argument proving vanishing in all the required mixed components would settle the universal secondary-generation problem by the established saturation theorem. No such mixed-homology vanishing is asserted here.
