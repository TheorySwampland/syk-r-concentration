# Recursive Schur matching with shared coefficients

Date: 2026-10-20. Author: Lacia research team.

Status: new direct derivation, not independently reviewed. The unit's `ENTRY.md` was read in full for this batch. This note proves recursive rank certificates and an actual augmentation of a terminal intersecting family. It supplies no new RC parameter and makes no claim that the augmentation procedure always closes the wall gap.

## Result

Fix odd \(q\), \(p\ge q\), and \(n=2p+q\). Let \(B_H\) be the actual top-wedge matrix of the monomial \(e_H\), indexed by \(p\)-subsets of \([n]\), as in [second-order coefficient matching](second-order-colored-matching.md). Each \(B_H\) is a signed matching and has symmetry sign \((-1)^p\).

The following finite procedures give nonzero principal minors in the original coefficient variables.

* On an arbitrary current coordinate subset, an ordinary fresh color can remove its available pairs.
* A fresh three-color step can remove the ordinary \(I,J,K\)-pairs and the isolated second-order matching through its \(I\)-pairs.
* The **last ordinary pivot can be reused** with two fresh colors. This can remove additional pairs from a family that is already intersecting, where every ordinary color has zero direct restriction.
* The last matching pivot, even when it is a second-order matching, admits a one-fresh-color return step whenever that return is nonzero.

All steps have explicit compatible coefficient valuations. A color declared fresh has coefficient zero before that step and is assigned exactly once. Reusing a pivot never assigns an independent parameter to it or to a Schur entry.

There is an important physical limitation. After augmenting an intersecting terminal family, the new matching pivot consists of vertices of that family. Every remaining vertex intersects every new pivot vertex, so every original color has zero cross block to the new pivot. The one-color return rule is then zero. Older pivot blocks must be updated before reuse; a four-vertex example below shows that an old channel can be completely consumed.

## State and valuation invariant

Work over a Puiseux-series field in \(s\). All exponents below are rational; a finite computation can be converted to an ordinary polynomial curve by one substitution clearing denominators.

Start with any finite coordinate subset \(S_0\) of the \(p\)-subsets. At a given stage, let

\[
B(s)=\sum_{\text{assigned }H}c_H(s)B_H
\]

be the actual coefficient matrix on \(S_0\). Partition \(S_0=M\sqcup S\), where \(M\) has been selected and \(S\) remains. Write

\[
B(s)=
\begin{pmatrix}
A&F\\
(-1)^pF^{\mathsf T}&D
\end{pmatrix},
\qquad
\mathcal L=
\begin{pmatrix}
-A^{-1}F\\ I_S
\end{pmatrix}.
\]

The residual is \(\mathcal R=\mathcal L^{\mathsf T}B\mathcal L\). Let \(E_S\) denote coordinate inclusion. The invariant consists of numbers

\[
T>\lambda,\qquad \delta=T-\lambda>0,
\]

and, when \(M\ne\varnothing\), the latest nonempty matching pivot \(P\subset M\), with its nonsingular constant matching matrix \(D_P\):

\[
\begin{aligned}
\operatorname{val}(\mathcal R)&\ge T,\\
\mathcal L&=E_S+O(s^\delta),\\
A^{-1}&=s^{-\lambda}\iota_P D_P^{-1}\iota_P^{\mathsf T}
       +O(s^{-\lambda+\delta}).
\end{aligned}
\tag{1}
\]

In particular \(\operatorname{val}(A^{-1})\ge-\lambda\). The final line records the actual leading inverse, not just its largest possible pole.

For the empty initial state, take \(T=1,\lambda=0,\delta=1\), zero residual, and identity lift. No inverse or reuse assertion is needed until a pivot has been selected.

All steps below are required to select their stated final matching nontrivially. A color with no available pair can remain unassigned. A proposed three-color step with no second-order pair can instead be replaced by ordinary steps, omitting empty ones.

## Perturbation formula

Let \(\Delta\) be a sum of fresh physical colors, all with valuation at least \(u>\lambda\). Conjugating by the old residual lift, then eliminating the same \(M\), gives the exact identity

\[
\begin{aligned}
\mathcal R_{\mathrm{new}}
={}&\mathcal R+\mathcal L^{\mathsf T}\Delta\mathcal L\\
&-\mathcal L^{\mathsf T}\Delta\iota_M
(A+\Delta_{MM})^{-1}
\iota_M^{\mathsf T}\Delta\mathcal L .
\end{aligned}
\tag{2}
\]

The inverse expansion converges formally because

\[
\operatorname{val}(A^{-1}\Delta_{MM})\ge u-\lambda>0.
\]

The linear term differs from the direct coordinate restriction \(\Delta_{SS}\) by valuation at least \(u+\delta\). The quadratic and higher terms have valuation at least \(2u-\lambda\). The new lift into the original coordinate space differs from the old lift by valuation at least \(u-\lambda\).

Consequently, if

\[
u+\delta\ge T,\qquad 2u-\lambda\ge T,
\tag{3}
\]

then

\[
\mathcal R_{\mathrm{new}}=\Delta_{SS}+O(s^T).
\tag{4}
\]

This is the transfer rule for fresh ordinary and fresh three-color steps.

## Fresh ordinary step

Choose one fresh color \(H\) that has at least one pair in \(S\), and assign

\[
c_H=s^u,\qquad u=T-\frac{\delta}{4}.
\tag{5}
\]

Conditions (3) hold strictly. Select every \(H\)-pair inside \(S\), and let \(P_H\) be its endpoint set. Formula (4) is

\[
s^uB_H|_S+O(s^T).
\]

The leading \(H\)-matching has no cross edge from \(P_H\) to its complement. Its elimination therefore leaves residual \(O(s^T)\), with Gaussian multiplier of valuation at least \(T-u\). The updated state has

\[
T'=T,\qquad
\lambda'=u,\qquad
\delta'=\frac{\delta}{4}.
\tag{6}
\]

The previous inverse pole is separated from the new one by \(u-\lambda=3\delta/4\), while the new pivot correction starts at relative valuation \(T-u=\delta/4\). Thus the leading inverse in (1) is precisely the embedded inverse of this latest \(H\)-matching, with error gap \(\delta'\).

## Fresh three-color step on an arbitrary subset

Choose three fresh, distinct colors \(I,J,K\). Use the notation

\[
B=(I\cap J)\setminus K,\quad
D=(I\cap K)\setminus J,\quad
R=I\setminus(J\cup K),
\]

and require

\[
B,D\ne\varnothing,\qquad
(J\setminus I)\cap(K\setminus I)=\varnothing.
\tag{7}
\]

Set

\[
u=T-\frac{\delta}{4},\qquad
\eta=\frac{\delta}{16},
\qquad
c_I=s^u,\quad c_J=s^{u+\eta},\quad c_K=s^{u+2\eta}.
\tag{8}
\]

After eliminating the old selected set, (4) reduces the problem to the pure three-color matrix on the current coordinate subset \(S\), modulo \(O(s^T)\).

Process the available \(I,J,K\)-pairs in order. The first \(I\)-pivot consists only of complete \(I\)-pairs present in \(S\). In the notation of [the second-order support formula](second-order-colored-matching.md#support-and-exterior-sign), retain a return pair

\[
X=D\cup R\cup x,\qquad
Y=B\cup R\cup(L\setminus x)
\tag{9}
\]

only when \(X,Y\in S\) and both intermediate \(I\)-pair vertices

\[
U=(K\setminus I)\cup(L\setminus x),
\qquad
V=(J\setminus I)\cup x
\]

were selected in the first round.

The retained return remains a signed matching. Its endpoints have no direct \(J\)- or \(K\)-edge on the first residual: their same-color partner is in the first pivot, while the other color meets the endpoint through \(B\) or \(D\). Thus it remains isolated on every principal coordinate restriction.

The pure three-color calculation is exact. The \(I\)-pivot has no \(J\)- or \(K\)-entry inside it; self returns vanish. The later \(K\)-\(J\)-\(K\) return vanishes because a \(J\)-pair exhausts \(J^c\), and a distinct \(K\) cannot avoid both its endpoints. After the ordinary \(J,K\)-pivots, the only residual is the retained return matching, of scale \(s^{u+3\eta}\). Eliminating it leaves zero.

All Gaussian multipliers in this pure calculation have valuation at least \(\eta\). The perturbation \(O(s^T)\) remains at that valuation after the calculation, because the largest inverse pole is \(u+3\eta<T\), and

\[
T-(u+3\eta)=\eta.
\]

The updated invariant is

\[
T'=T,\qquad
\lambda'=u+3\eta=T-\frac{\delta}{16},
\qquad
\delta'=\frac{\delta}{16}.
\tag{10}
\]

Its latest pivot is the actual second-order matching, with its physical signs. This proves arbitrary finite composition of fresh ordinary and fresh three-color steps, without requiring the current coordinate subset to have any special form.

The coincident-orientation case \(B=D=\varnothing\) is deliberately not an unconditional subset rule here. On a restriction, the two orientations may use different \(I\)-pairs, only one of which is retained, and an unpaired intermediate vertex may remain as a direct neighbor. The full-space parity formula alone does not establish isolation on an arbitrary subset.

## Reuse of the last ordinary pivot

Assume the latest pivot in (1) is a restriction of one original color \(I\):

\[
D_P=B_I|_P.
\]

The coefficient of \(I\) stays fixed. Choose two fresh colors \(J,K\ne I\), and put

\[
\eta=\frac{\delta}{4},\qquad
c_J=s^{\lambda+\eta},\qquad
c_K=s^{\lambda+2\eta}.
\tag{11}
\]

The leading inverse in (1) now supplies the return

\[
E_{JK}^{P}
=B_J(S,P)D_P^{-1}B_K(P,S)
 +B_K(S,P)D_P^{-1}B_J(P,S).
\tag{12}
\]

The exact support and sign formulas from the previous note apply, retaining only paths through the selected \(I\)-pairs.

The resulting residual has the particularly strong expansion

\[
\boxed{
\mathcal R_{\mathrm{new}}
=s^{\lambda+\eta}B_J|_S
 +s^{\lambda+2\eta}B_K|_S
 -s^{\lambda+3\eta}E_{JK}^{P}
 +O(s^T).
}
\tag{13}
\]

Here the error really is \(O(s^T)\), rather than merely later than the displayed return. To see this:

* Lift corrections in the linear term start at \(\lambda+\eta+\delta=T+\eta\).
* Replacing the leading inverse by its error in the quadratic term adds \(\delta\).
* The two square-color returns through \(D_P^{-1}\) vanish.
* Every term of perturbation order at least three with all inverse factors replaced by their leading part contains an internal \(B_J(P,P)\) or \(B_K(P,P)\), both zero. Any surviving term therefore uses an inverse error, adding \(\delta\). Its valuation is at least \(\lambda+3\eta+\delta>T\).

Thus no unrecorded coefficient product competes with (12).

Under (7), the return matching is isolated from the direct \(J,K\)-matrices on arbitrary \(S\). Process the available direct \(J,K\)-pairs and then every nonzero return pair. The same exact two-color elimination as before gives

\[
T'=T,\qquad
\lambda'=\lambda+3\eta=T-\frac{\delta}{4},
\qquad
\delta'=\eta=\frac{\delta}{4}.
\tag{14}
\]

The old color has been reused through its actual inverse and actual coefficient. It has not been assigned a second parameter.

### Terminal case

If \(S\) is pairwise intersecting, then \(B_H|_S=0\) for every original color \(H\). In this case isolation of the return is automatic, and condition (7) can be relaxed: it suffices that the actual filtered matrix (12) is a nonzero off-diagonal matching.

The cross-color support formula always gives a partial matching. If the two orientations coincide, their retained signs must be added, using the actual old \(I\)-pairs. The sum may have coefficients \(0,\pm1,\pm2\); a cancellation must not be replaced by two independent edges. For \(p\ge q\), no diagonal survives. A possible diagonal requires the same middle \(I\)-pair in the two orientations and cancels by odd parity.

Hence any nonzero (12) gives a strict rank improvement after ordinary matching has already reached an intersecting terminal family.

A direct combinatorial way to find a candidate is to take one last \(I\)-pair \(U,V\) and terminal vertices \(X,Y\) with

\[
X\cap U=\varnothing,\qquad Y\cap V=\varnothing.
\]

Their unique colors are

\[
J=[n]\setminus(X\cup U),\qquad
K=[n]\setminus(Y\cup V).
\tag{15}
\]

Check that they are fresh and distinct, then compute (12) on their complete retained support. The outside-\(I\) parts of \(J,K\) are automatically disjoint. No physical multiplication matrix is needed for this test.

An existing ordinary ordered-color certificate can be used directly. Give its active colors the earlier valuations \(a_i=1-2^{-i}\). After its last active color,

\[
T=1,\qquad \lambda=a_m,\qquad \delta=2^{-m}
\]

satisfy (1): earlier inverse poles and Gaussian corrections are separated from the last pivot by at least \(2^{-m}\). Formula (11) then augments that same certificate if a suitable fresh pair is found.

## One-color return through a general matching pivot

Now let the latest \(D_P\) be any nonsingular off-diagonal matching, including a previous Schur matching. Choose one fresh original color \(H\), and set

\[
\eta=\frac{\delta}{4},\qquad
w=\lambda+\eta,\qquad c_H=s^w.
\]

Define

\[
T_H=B_H(S,P)D_P^{-1}B_H(P,S).
\tag{16}
\]

This is a signed partial matching. Each \(S\)-vertex has at most one \(H\)-neighbor in \(P\); the matching \(D_P^{-1}\) determines the middle partner; that partner has at most one \(H\)-neighbor back in \(S\). Different starting vertices cannot acquire the same partner. A diagonal would require one \(H\)-neighbor to equal both distinct endpoints of a middle matching edge, which is impossible.

Every endpoint of (16) is isolated under the direct \(B_H|_S\): its unique \(H\)-neighbor is already in \(P\). Consequently the direct and returned matchings are disjoint.

Formula (2) gives

\[
\mathcal R_{\mathrm{new}}
=s^w B_H|_S-s^{\lambda+2\eta}T_H
 +O(s^{\lambda+3\eta}).
\tag{17}
\]

The old residual and linear lift corrections occur later than this error threshold. The cubic perturbation term can occur at exactly \(\lambda+3\eta\), so it is retained in the error bound rather than declared zero.

Assume \(T_H\ne0\). Remove the direct \(H\)-pairs, then the return pairs. The new invariant is

\[
T'=\lambda+3\eta,\qquad
\lambda'=\lambda+2\eta,\qquad
\delta'=\eta.
\tag{18}
\]

The threshold \(T'\) is smaller than \(T\), but remains strictly above every selected pivot scale. The latest inverse is the embedded inverse of the actual returned matching, with gap \(\eta\). The new lift differs from coordinate inclusion by \(O(s^\eta)\): the new coupling to old pivots has ratio \(s^{w-\lambda}=s^\eta\), while all remaining cross entries after the two new matchings have at least that relative gap.

Thus this rule can be interleaved with the preceding rules in a finite program. Its scalar coefficient is \(c_H^2\) divided by the actual previous pivot scale; separate edges are not assigned separate coefficients.

For a genuine original-color pivot \(D_P=B_I|_P\), (16) is zero whenever \(H\ne I\). The repeated-color path would force \(H\subset I\). A two-color seed is needed before a nonzero one-color return through a nonmonomial matching is possible.

## Principal-minor certificate

Choose a finite program of the admissible operations above. All colors introduced by the program are distinct except for the reuse of an already fixed pivot through its inverse. Assign coefficients by the stated formulas at the moment each fresh color is introduced.

Induction on the program proves (1). Every selected principal pivot is invertible over the Puiseux field. Apply the same elimination to the principal submatrix on all selected vertices; removing never-selected vertices does not change any chosen pair or retained return path, since every intermediate vertex used in a return is selected. This submatrix is exhausted by invertible pivots.

Its determinant is therefore nonzero after the one-parameter substitution. The original determinant polynomial in the actual coefficient variables is nonzero, so the generic full coefficient space has rank at least the total selected vertex count.

The construction is also valid on an initial principal coordinate restriction \(S_0\). It then certifies a minor of the full exterior matrix. It does not turn arbitrary entries on that restriction into independent parameters.

## Four-vertex terminal augmentation

Take \(q=p=3,n=9\), and use the actual colors

\[
I=123,\qquad J=145,\qquad K=267.
\]

Restrict to the four degree-three monomials

\[
U=679,\qquad V=458,\qquad X=238,\qquad Y=139.
\]

In order \(U,V,X,Y\), their actual matrix is

\[
\begin{pmatrix}
0&c_I&c_J&0\\
-c_I&0&0&c_K\\
-c_J&0&0&0\\
0&-c_K&0&0
\end{pmatrix}.
\tag{19}
\]

The \(I\)-pivot removes \(U,V\). The remaining \(X,Y\) intersect in coordinate \(3\), so every original color has zero direct restriction to them. This is a terminal ordinary family on the stated coordinate restriction.

The actual Schur block is

\[
\begin{pmatrix}
0&-c_Jc_K/c_I\\
c_Jc_K/c_I&0
\end{pmatrix}.
\]

It is nonsingular for \(c_Ic_Jc_K\ne0\), and the principal determinant is \(c_J^2c_K^2\). Thus reuse certifies rank four where the existing ordinary prefix certified rank two. For example,

\[
C=s^4e_{123}+s^5(e_{145}+e_{267})
\]

gives old pivot scale four and return scale six. The example uses only a four-by-four physical principal restriction. It makes no claim about the generic rank of the entire degree-three matrix on nine variables.

## Exact obstruction to repeated terminal reuse

Suppose \(S\) was pairwise intersecting before a return selected \(P_{\mathrm{new}}\subset S\). For every remaining \(X\in S\setminus P_{\mathrm{new}}\) and every \(Y\in P_{\mathrm{new}}\),

\[
X\cap Y\ne\varnothing.
\]

Therefore

\[
B_H(S\setminus P_{\mathrm{new}},P_{\mathrm{new}})=0
\quad\text{for every original color }H.
\tag{20}
\]

The new last-pivot conjugation (16) is identically zero. This is a direct physical support obstruction, not a choice of unfavorable valuations.

Returning to an older pivot requires its updated inverse and the updated lift. In the four-vertex example (19), after all four vertices are selected, the inverse restricted to the old \(U,V\) block is exactly zero. Indeed, writing (19) as

\[
\begin{pmatrix}A&F\\ (-1)^pF^{\mathsf T}&0\end{pmatrix}
\]

with invertible \(F\), the lower-left equation in the matrix inverse forces its upper-left block to be zero. The old inverse channel has been consumed by the augmentation.

More generally, the first augmentation produces lift corrections of scale \(\eta\), while its new inverse pole has scale \(\lambda+2\eta\). Their combined contribution to an older inverse channel can have scale

\[
2\eta-(\lambda+2\eta)=-\lambda,
\]

exactly the old leading scale. Those corrections cannot be discarded when testing another return through the old pivot.

Thus the present theorem permits recursive fresh operations and a real terminal augmentation, but does not establish arbitrary closure of an intersecting terminal family. A further reuse rule must retain the updated old inverse or prove an appropriate separation of unaffected pivot channels.

## Remaining task

The finite rules above are a new sufficient upper-bound mechanism for actual exterior multiplication. The last-pivot test (15) can be implemented using retained matching pairs and monomial complements, without a multiplication matrix.

No search for an efficient long program was performed in this batch. In particular, no new small-corank wall witness is claimed. The main unresolved combinatorial issue is whether these operations can achieve a sufficiently small residual while respecting coefficient freshness and the inverse update obstruction (20).
