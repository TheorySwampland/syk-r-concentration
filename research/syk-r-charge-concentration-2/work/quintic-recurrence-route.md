# Quintic recurrence scope and resource assessment

Date: 2026-10-20.

The full current entry was reread before this continuation. The purpose was to assess whether the saved \(46{,}795\)-dimensional physical remainder, shared-quintic chain map, and two-quadratic quotient map could supply a new witness at \((q,N)=(5,42)\).

They cannot supply that parameter directly. The phrase “old quintic” labels the input interaction order of a \(q\mapsto q+2\) recurrence. Its output in the cited case is a septic form on \(23\) variables. That output is already covered by a stronger accepted construction. No large matrix was assembled or rank calculation started after this scope correction.

## Parameter identification

The pinned [six-variable wall reduction](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/six-variable-wall-incoming-quotient-witt-recurrence.md) starts with
\[
C\in\Lambda^qV,\qquad \dim V=3q+2,
\]
adjoins a six-dimensional space \(U\), and constructs
\[
D=\sum_{a=0}^6D_a\in\Lambda^{q+2}(V\oplus U),
\qquad
D_2=\omega C,\qquad
\dim(V\oplus U)=3q+8.
\]
Its wall multiplication source is \(\Lambda^{q+3}(V\oplus U)\). After the proved Witt elimination and the fixed quotient by all incoming directions,
\[
\operatorname{corank}m_D
=3q+8+\operatorname{corank}\overline G_D.
\]
Thus old \(q=5\) means \(C\) is quintic on \(17\) variables and \(D\) is septic on \(23\) variables. The residual target \(17\) gives raw corank at most \(23+17=40\) at that septic wall.

The accepted [upstream ledger, result 138](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/output/RESULT.md#138-an-actual-sixteen-dimensional-schur-form-removes-the-septic-t-kernel) already gives raw corank \(23\), namely zero degree-eight cohomology, at the same parameter. The weaker completed recurrence would therefore not add a new RC parameter. In particular it is not a recurrence from quintic dimension \(36\) to quintic dimension \(42\).

## Actual smaller matrix

The reduced maps remain concrete actual-coefficient problems. Their small advertised dimensions do not arise from freely assigned matrix entries.

In the [cone reduction](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/cone-two-quadratic-d5-hyperbolic-pivot.md), write \(W=\mathbb C^{16}\), take an actual septic \(\alpha\), an actual quintic \(\beta\), and use
\[
P=H_\alpha^5,\quad X=H_\alpha^6,\quad
(\dim P,\dim X,\dim H_\alpha^7)=(2548,7448,11319).
\]
The actual map
\[
M_\beta:X\longrightarrow P^*,
\qquad (M_\beta x)(p)=\operatorname{top}(\beta px)
\]
is surjective on the accepted joint open, and \(X_0=\ker M_\beta\) has dimension \(4900\).

For two actual cubics \(\delta,\epsilon\), the [literal Cartan-chain reduction](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/six-cycle-length-two-cartan-chains.md) gives
\[
K_\alpha=
\{(x,y,z)\in X^3:
\epsilon x+\delta y=0,\qquad
\epsilon y+\delta z=0\}.
\]
The later [sharp cubic calculation](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/sharp-cubic-cross-from-accepted-mixed-product.md) bounds its dimension by \(7450\). The proposed remaining injection is
\[
F_\beta:K_\alpha\longrightarrow(P^*)^3,\qquad
(x,y,z)\longmapsto(M_\beta x,M_\beta y,M_\beta z).
\]
All three components use the same \(\beta\). The \(7450\) figure is an upper bound, not a computed basis size. To assemble the matrix, one must first obtain the actual kernel of the two chain equations together with the three \(\alpha\)-annihilator conditions. The incoming quotient is \(\alpha\Lambda^4W\) in every degree-eleven target.

A direct literal construction has \(3\binom{16}{6}=24024\) columns and
\[
2\binom{16}{9}+3\binom{16}{13}=24560
\]
rows before dependencies are removed. It preserves the shared cubic coefficients exactly. Only after computing this kernel can the shared quintic map be formed.

The other proposed map is
\[
H_\alpha^7\longrightarrow
\left(H_\alpha^9/L_c(X_0)\right)^2,
\qquad
z\longmapsto([\tau z],[\gamma z]),
\]
with dimensions \(11319\to12838\). Here \(c\) is one actual cubic, \(\tau,\gamma\) are actual quadratics, and \(X_0\) still depends on the same \(\alpha,\beta\). Its two target quotients must use the same subspace \(L_c(X_0)\). Replacing them with independent random projections would not test the physical map.

Even success on either reduced injection would only supply another principal block. The six-cycle injection would reduce the \(85995\)-dimensional physical problem to \(27195\) dimensions; its final pairing would remain unresolved.

## Storage and arithmetic scale

The following counts describe dense storage for one matrix only. They omit kernel bases, inverses, simultaneous source and target charts, and elimination workspace. The arithmetic column is the classical elimination count in field multiply-add pairs, assuming a rank close to the smaller dimension. It is not a measured runtime.

| Matrix | Shape | Packed 16-bit storage | 64-bit storage | Multiply-add pairs |
| --- | ---: | ---: | ---: | ---: |
| Shared-quintic map at the source upper bound | \(7644\times7450\) | \(0.106\) GiB | \(0.424\) GiB | \(1.43\times10^{11}\) |
| Two-quadratic quotient map | \(12838\times11319\) | \(0.271\) GiB | \(1.083\) GiB | \(5.81\times10^{11}\) |
| Literal chain with \(\alpha\) constraints | \(24560\times24024\) | \(1.099\) GiB | \(4.396\) GiB | \(4.78\times10^{12}\) |
| Final old-quintic physical remainder | \(46795\times46795\) | \(4.079\) GiB | \(16.315\) GiB | \(3.42\times10^{13}\) |

The final two reduced matrices could be stored on the stated machine, but their construction and exact rank computation require a deliberate implementation. In particular the final physical remainder cannot safely be treated as a routine dense calculation with several simultaneous 64-bit buffers on a \(24\)-GiB machine. More importantly, completing this particular instance would recover an already accepted septic parameter, so the resource expenditure is not justified as a route to new RC coverage.

## First useful interaction-order lift

The general recurrence from old \(q=9\) to new \(q=11\) would reach the presently relevant odd wall \(N=35\). The small \(W^{16}\) reductions above were proved for old \(q=5\); no source supplies their same-sized analogue at old \(q=9\).

The dimension left by the general proved Witt step is explicit. Put
\[
t_q=15\binom{3q+2}{q-1}
    +6\binom{3q+2}{q-2}
    +\binom{3q+2}{q-3}.
\]
Then the fixed incoming quotient has dimension
\[
\dim\mathcal Q=\binom{3q+8}{q+3}-2t_q-(3q+8).
\]

| Old \(q\) | New \(q\) | New wall \(N\) | Raw source dimension | Quotient dimension after this Witt step |
| --- | --- | --- | ---: | ---: |
| \(5\) | \(7\) | \(23\) | \(490314\) | \(410459\) |
| \(7\) | \(9\) | \(29\) | \(20030010\) | \(16580073\) |
| \(9\) | \(11\) | \(35\) | \(834451800\) | \(686008015\) |

At the useful \(q=11\) wall, a dense square matrix on this quotient would require approximately \(856029\) TiB even at two bytes per entry. A relaxed final corank allowance does not reduce this representation dimension. A new symbolic block decomposition would be required before proposing a finite rank experiment at that lift.

## Genuine quintic target

For quintic \(N=42\), the first missing low cohomology is \(H_C^{18}\), since the lower edge of the closed window is \(18.5\). Its direct source \(\Lambda^{18}\mathbb C^{42}\) has dimension \(353697121050\). The old-quintic six-variable recurrence does not construct this map or its relevant smaller quotient.

There is a concrete sufficient fixed-interaction route. The accepted [fifteen-variable transfer](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-fifteen-port-two-block-transfer-and-conditional-coverage-oct4.md), with its then-pending port subsequently accepted in the frozen result, takes a strong quintic \(D\) on \(n=2m+3\) variables and a bottom-injective actual quadratic \(L\). With the fixed fifteen-variable port \((E_{15},P_{15})\), it constructs
\[
F=D+E_{15}+\lambda LP_{15},
\qquad
\operatorname{supp}H_F\subseteq[m+7,m+11].
\]
Here \(E_{15}\) is quintic and \(P_{15}\) is cubic. Taking \(n=27,m=12\) yields exactly the desired support \([19,23]\) in dimension \(42\).

The unresolved input is therefore a strong quintic on \(27\) variables, meaning support in degrees \(12,13,14,15\). The needed bottom quadratic injection can be imposed on a hypothetical nonempty strong-\(27\) open. Its separate cone-vanishing open is witnessed by an accepted strong quintic on \(25\) variables, two spectator variables \(x,y\), and \(L=L_{25}+xy\): on degree \(12\), the old degree-\(12\) component has the identity \(xy\) component in its image, while the two spectator copies of old degree \(11\) use the accepted injection \(L_{25}:H^{11}\to H^{13}\). This is an open-intersection argument; the spectator coefficient itself is not claimed to be strong on \(27\) variables.

Under the accepted lower exactness, the strong-\(27\) outgoing rank target is
\[
\operatorname{rank}\!\left(
D:\Lambda^{11}\mathbb C^{27}\longrightarrow\Lambda^{16}\mathbb C^{27}
\right)
=\binom{27}{11}-\binom{27}{6}+27
=12741912.
\]
The raw source has dimension \(13037895\), and the incoming rank is \(295983\). Thus even this smaller sufficient seed requires substantial additional structure; a direct dense witness is not feasible on the stated machine. No saved coefficient in the inspected source supplies it.

## Excluded invariant seed

One small exact representation calculation was performed while identifying a possible seed family; no exterior multiplication matrix was built.

Take \(V=\operatorname{Sym}^{26}\mathbb C^2\), of dimension \(27\), and restrict \(D\in\Lambda^5V\) to the \(SL_2\)-invariant subspace. Every such coefficient fails to be strong. The highest-weight summand of \(\Lambda^{11}V\) is
\[
\operatorname{Sym}^{176}\mathbb C^2,
\]
with multiplicity one, since the unique maximal weight is
\[
26+24+\cdots+6=176.
\]
The critical pairing \(\operatorname{top}(Dab)\) is \(SL_2\)-invariant and alternating because \(a,b\) have odd degree \(11\). The invariant self-duality on \(\operatorname{Sym}^{176}\) is symmetric, so an invariant alternating pairing on its single copy is zero; inequivalent summands cannot pair with it. This entire \(177\)-dimensional summand is therefore in the multiplication kernel. The incoming representation \(\Lambda^6V\) has highest weight
\[
26+24+\cdots+16=126,
\]
so it cannot supply any of that summand. Hence every coefficient in this invariant family has at least \(177\) genuine degree-eleven classes, without any lower-exactness hypothesis.

An exact character count gives a stronger conditional bound. Under lower exactness, the quotient representation has character
\[
\Lambda^{11}V-\Lambda^6V+\Lambda^1V.
\]
It has \(38\) irreducible channels of odd multiplicity, all with symmetric invariant self-duality. Alternation therefore forces at least \(2942\) degree-eleven classes. The invariant coefficient space \((\Lambda^5V)^{SL_2}\) itself has dimension one.

The [character program](quintic-recurrence/quintic27-invariant-parity.py) and [saved one-run count](quintic-recurrence/quintic27-invariant-parity.json) preserve this exact integer computation. This excludes the specified invariant family, not unrestricted quintics. It explains why that tempting representation reduction does not produce the missing strong-\(27\) seed.

No new coefficient witness for quintic \(42\), septic \(23\), or the nonic-to-undecic recurrence is claimed in this note.
