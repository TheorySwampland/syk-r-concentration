# The eleven-variable auxiliary septic extension

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: the sole authorized arithmetic trial passed all three matrices; the complete source and certificate are frozen for fresh independent reconstruction and whole-source review. The parent proposed the strong-seventeen depth-two base and authorized one bounded trial after the analytic check. The author and `conormal_counterexample` checked the exact model and its matrices. Those are contributor checks, recorded in [the component note](septic-eleven-component-check.md). The parent and `upstream_map` then identified the same witness's uniform old-seed scope at dimensions nineteen and twenty-three; the author checked that extension and read its accepted premise assembly and whole review. All are contributors, not the new fresh reviewer. The separate strong-seventeen premise and inherited depth have now passed their uninvolved complete review, which the author and parent read. The original dimension-twenty-eight criterion and coefficient recipe below were written before the trial; the retained JSON binds that pretrial source. No large physical septic matrix is constructed.

## Result and premise

A nonempty coefficient open of septics on dimension twenty-eight satisfies

$$
\boxed{H_F^p=0\quad\text{for }p\notin[11,17].}
\tag{1}
$$

This is the integer closed GCW interval for $(q,N)=(7,28)$. The same three auxiliary matrices also give generic GCW at $N=30$ with support $[12,18]$ and at $N=34$ with support $[14,20]$, by applying the uniform old-seed consequence below to the previously accepted strong depth-two seeds on nineteen and twenty-three variables. Thus this one certificate supplies all three even-dimensional applications. The construction uses one actual exterior septic, not independently chosen entries in the different matrices.

The [strong-seventeen source](septic-strong17-torus.md) certifies that the full coefficient space $\Lambda^7V$, $\dim V=17$, has a nonempty strong open. Its actual coefficient is used solely for that existence premise. The accepted fifteen-variable septic has depth two. Apply the accepted depth inheritance theorem from dimension fifteen to independently strong dimension seventeen, with

$$
d=1,\qquad h=2,\qquad d+2h=5\le6=q-1.
$$

Consequently there is a nonempty full coefficient open of strong $D\in\Lambda^7V$ for which a prescribed rank-sixteen quadratic $L$ has

$$
\operatorname{supp}H_D\subseteq[6,11],\qquad
L^2:H_D^6\hookrightarrow H_D^{10},\qquad
L:H_D^7\hookrightarrow H_D^9.
\tag{2}
$$

The exact inheritance argument and its coefficient-open intersection are also detailed in [the eighteen-variable length-two source](septic-eighteen-two-string-progress.md). No claim that its displayed torus coefficient itself satisfies (2) is needed.

Depth and old exterior duality force every quadratic Jordan-string center to be eight or nine. Thus the complete old bottom/length list is

$$
(6,3),(7,3),(7,2),(8,2),(8,1),(9,1).
\tag{3}
$$

The dimensions in degrees six through eleven are $9996,18767,24157,24157,18767,9996$. Subtracting successive string contributions gives paired multiplicities $9996,8771,5390$ at lengths three, two, one. Each is positive. These dimensions follow from strongness and the binomial dimensions, not from a new old-space rank computation.

## Actual exterior construction

Let $X$ be eleven dimensional, and choose the same actual forms

$$
\sigma\in\Lambda^7X,\qquad \rho\in\Lambda^5X,\qquad \Psi\in\Lambda^3X
$$

in every block. Set

$$
F=D+\sigma+L\rho+L^2\Psi\in\Lambda^7(V\oplus X).
\tag{4}
$$

The accepted [single-even-operator theorem](nonic-seed-bridge.md) supplies the exact model on each old string:

$$
R_r\otimes\Lambda X,\qquad R_r=\mathbf C[t]/(t^r),\quad |t|=2,
\qquad\delta=\sigma+t\rho+t^2\Psi.
\tag{5}
$$

Every perturbing coefficient has positive auxiliary degree, so the finite auxiliary filtration in that theorem applies. The constant old-parity sign on one string has no effect on injectivity. In particular (5) is a complete cohomology model; it is not a first-order transfer assumption.

For physical degrees at most ten, the largest weighted offsets at lengths $r=1,2,3$ are respectively $d=2,3,4$. There are no incoming model boundaries because the putative source physical degree is at most $10-7=3$, whereas the smallest old bottom is six. The literal maximal maps are

$$
\begin{aligned}
T_1:&\ \Lambda^2X\longrightarrow\Lambda^9X,
&&\alpha\longmapsto\sigma\alpha,\\
T_2:&\ \Lambda^3X\oplus t\Lambda^1X\longrightarrow\Lambda^{10}X\oplus t\Lambda^8X,
&&(\alpha,\beta)\longmapsto(\sigma\alpha,\rho\alpha+\sigma\beta),\\
T_3:&\ \Lambda^4X\oplus t\Lambda^2X\oplus t^2\Lambda^0X
\longrightarrow\Lambda^{11}X\oplus t\Lambda^9X\oplus t^2\Lambda^7X,
&&(\alpha,\beta,\gamma)\longmapsto
(\sigma\alpha,\rho\alpha+\sigma\beta,\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
\tag{6}
$$

These are square maps of sizes $55$, $176$, $386$.

## Pairing and exact matrix

Let $\lambda_r$ extract $t^{r-1}e_0\cdots e_{10}$ from $R_r\otimes\Lambda X$. Its Frobenius top degree is $11+2(r-1)=2(r+1)+7$. At degree $d=r+1$, the bilinear pairing

$$
B_r(u,v)=\lambda_r(u\delta v)
\tag{7}
$$

therefore represents $T_r$ through a perfect pairing of the target with the source. Its symmetry is $B_r(v,u)=(-1)^dB_r(u,v)$. The matrices are symmetric, alternating, symmetric, and the sole alternating size $176$ is even.

Write $B_\eta^{(a,b)}(u,v)=\operatorname{vol}_X(u\eta v)$ when $a+b+\deg\eta=11$. In the ordered source decompositions of (6), the exact blocks are

$$
M_1=B_\sigma^{(2,2)},\qquad
M_2=\begin{pmatrix}
B_\rho^{(3,3)}&B_\sigma^{(3,1)}\\
-(B_\sigma^{(3,1)})^{\mathsf T}&0
\end{pmatrix},
\tag{8}
$$

$$
M_3=\begin{pmatrix}
B_\Psi^{(4,4)}&B_\rho^{(4,2)}&B_\sigma^{(4,0)}\\
(B_\rho^{(4,2)})^{\mathsf T}&B_\sigma^{(2,2)}&0\\
(B_\sigma^{(4,0)})^{\mathsf T}&0&0
\end{pmatrix}.
\tag{9}
$$

The central block in (9) is exactly $M_1$ with the same quadratic basis. All other repeated coefficients also agree literally.

For independent reconstruction, order the source basis first by increasing $t$ power $i=0,\ldots,r-1$, then by lexicographic increasing subsets $I\subseteq\{0,\ldots,10\}$ of size $d-2i$, omitting negative sizes. The row $(i,I)$ and column $(j,J)$ have zero entry if $I\cap J\ne\varnothing$ or $i+j>r-1$. Otherwise set

$$
k=r-1-i-j,\qquad K=\{0,\ldots,10\}\setminus(I\cup J),\qquad |K|=7-2k.
$$

The entry is

$$
\epsilon(I,K,J)\,c_{|K|,K},
\tag{10}
$$

where $\epsilon$ is the sign of the concatenated increasing lists $I,K,J$ relative to $0,\ldots,10$. This is precisely the coefficient of $u\delta v$ in (7), including all wedge signs.

## Window consequence

If the three matrices are nonsingular, (6) is injective at every maximal offset. A nonzero lower-offset kernel vector can be right-wedged with a suitable auxiliary monomial to reach that maximal offset while keeping one nonzero $t$ component. Such a monomial exists: its resulting auxiliary degree is at most four, below eleven. Distinct powers of $t$ do not cancel. The right-wedged vector remains in the kernel by associativity and contradicts maximal injectivity. Hence all offsets that can contribute physical degree at most ten are injective.

The exact model (5) gives $H_F^p=0$ for $p\le10$. Exterior duality in physical dimension twenty-eight gives the same vanishing for $p\ge18$, proving (1). Conversely, each length has positive old multiplicity, and its maximal offset occurs at physical degree ten. Singularity of any one matrix gives degree-ten cohomology with no incoming boundary. Thus joint nonsingularity is also necessary within this strong-depth-two one-quadratic family.

The three determinants are polynomials with integer coefficients on the full irreducible triple space $\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X$. One common integer triple with all three determinants nonzero modulo a prime proves simultaneous nonvanishing over $\mathbf Q$ and hence a nonempty full coefficient open. Combining that triple with any old pair from (2) gives an actual complex witness (4). Exactness is open in the full physical septic coefficient space; therefore that witness proves the generic assertion, without claiming that every physical septic belongs to the special form (4).

## Uniform old-seed consequence

The same fixed auxiliary triple applies to every strong depth-two septic pair $(D,L)$ on odd dimension

$$
n=2m+5,\qquad\operatorname{supp}H_D\subseteq[m,m+5],\qquad m\ge1.
$$

Depth two and old duality put every quadratic-string center in $\{m+2,m+3\}$. Consequently the complete allowed bottom/length list is

$$
(m,3),(m+1,3),(m+1,2),(m+2,2),(m+2,1),(m+3,1).
\tag{11}
$$

Some types may have multiplicity zero; their presence is not needed for sufficiency. The actual extension is again (4) on dimension

$$
N=n+11=2m+16.
$$

To vanish below the desired lower endpoint $m+5$, the maximal offsets at lengths one, two, three remain exactly $2,3,4$. For example the smallest bottom of a length-$r$ string is $m+3-r$, so its largest offset in physical degree $m+4$ is $r+1$. Thus the already certified matrices (8) and (9), with precisely the same actual auxiliary coefficients, handle all strings through degree $m+4$. Lower-offset injectivity follows by the same auxiliary wedge argument. Every possible incoming physical degree is at most $m+4-7=m-3<m$, so no incoming-boundary issue changes when $m$ changes.

The exact model proves vanishing through $m+4$. Exterior duality on $2m+16$ variables gives vanishing from $m+12$ upward. Hence

$$
\boxed{\operatorname{supp}H_{D+\sigma+L\rho+L^2\Psi}\subseteq[m+5,m+11].}
\tag{12}
$$

These are exactly $\lceil(N-7)/2\rceil$ and $\lfloor(N+7)/2\rfloor$. Genericity follows in the full physical coefficient space as before. No additional arithmetic, coefficient choice, or compatibility between distinct old seed formulas is needed.

For the unconditional applications, the accepted [eight-auxiliary source](odd-q-eight-auxiliary-extension.md), section “New septic application at dimension 29 and 31,” and its [complete passing review](odd-q-eight-auxiliary-extension-review.md) already assemble both older premises. The immutable seven-quotient theorem supplies strong depth two at dimension nineteen, bottom seven, for a prescribed rank-eighteen quadratic. The separately accepted strong-twenty-three source supplies a nonempty full strong open at bottom nine. Its depth-two open follows from dimension nineteen by adding four variables, with $d=2$, $h=2$, and $d+2h=6=q-1$, and intersecting the independent full strong target open. Thus the same physical quadratic at dimension twenty-three has $L^2:H^9\hookrightarrow H^{13}$ and $L:H^{10}\hookrightarrow H^{12}$. These statements are imported through that complete accepted assembly; no historical certificate is replayed.

The three resulting new applications are

| Old strong dimension | Old bottom $m$ | New dimension | Closed GCW support |
| --- | --- | --- | --- |
| $17$ | $6$ | $28$ | $[11,17]$ |
| $19$ | $7$ | $30$ | $[12,18]$ |
| $23$ | $9$ | $34$ | $[14,20]$ |

Only the first uses the new strong-seventeen determinant. The latter two use previously accepted old-seed premises and the same new auxiliary certificate. The accepted fixed-parameter GCW-to-RC implication therefore gives RC at each of $(7,28),(7,30),(7,34)$. This is a finite set of applications, not a claim of a recursion supplying new strong odd-dimensional seeds.

## Single trial specification

The sole authorized trial uses prime $65521$ and all $\binom{11}{7}+\binom{11}{5}+\binom{11}{3}=957$ coefficients. For an increasing support $K$, put $m(K)=\sum_{a\in K}2^a$ and let $r$ be the first eight bytes, read big-endian, of the SHA-256 digest of the ASCII string

```
septic28-aux11-v1:2807:<degree>:<mask>
```

reduced modulo $200$. The integer coefficient is $r-100$ for $r<100$ and $r-99$ otherwise. Thus each coefficient lies in $\{-100,\ldots,-1,1,\ldots,100\}$. The degree and mask are decimal integers, with no padding or trailing newline. This specifies one shared exterior triple deterministically before the computation.

The generator [septic-eleven-auxiliary-extension.py](septic-eleven-auxiliary-extension.py) records the entire triple, every ordered source basis, all $55^2+176^2+386^2=182997$ matrix entries modulo the prime, all three determinants, entry-array hashes, the generator and pretrial-source hashes, elapsed time, and peak process memory. It verifies the symmetry, zero diagonal in the alternating block, and literal equality of the repeated $55$-dimensional block. It refuses to overwrite an existing result, preventing an accidental repeat. Only these three bounded matrices are constructed.

## Frozen dependency

| Source | SHA-256 | Role |
| --- | --- | --- |
| `msg/septic-strong17-torus.md` | `05555622cbe3fb1a327da2eedf630874b1cc26ce070d99581be91e6d23ae9d52` | New strong-seventeen existence, requiring its separate independent acceptance |
| `msg/septic-strong17-review.md` | `856b17d8a3c8a4bd831684a603ede0bea5a0a56501206621809abc938e11e33e` | Passing independent reconstruction and whole-source strong/depth review, now read and accepted |
| `msg/septic-eighteen-two-string-progress.md` | `16e86581f8f51be95c21f9a2b62b414ba88b1c5c2ec486435c4d947e211b7c86` | Explicit old depth specialization and source provenance |
| `input/upstream/work/q7-critical-quartic-seven-quotient-jet-closure.md` | `b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae` | Accepted strong-fifteen depth-two premise |
| Its scaling fresh review | `693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03` | Accepted premise review |
| `input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md` | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` | Exact depth inheritance and full-space openness |
| Its fresh review | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` | Accepted theorem review |
| `msg/nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` | Exact one-even-operator model for arbitrary positive auxiliary coefficients |
| `msg/nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` | Accepted complete model review |
| `msg/odd-q-eight-auxiliary-extension.md` | `917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4` | Accepted complete strong-depth premise assembly at nineteen and twenty-three |
| `msg/odd-q-eight-auxiliary-extension-review.md` | `48df4f614dc400d01fd401ff09a5a23df6272355eab0353ad50ca7f712f77a79` | Complete passing review of that assembly |
| `msg/septic-strong23-concentration.md` | `17bc569555601893f9beed1cd4dde27ac1448bb888ce385421c75e9fa9c741b7` | Previously accepted full strong-twenty-three open |
| `msg/septic-symmetric-review.md` | `7ef005610a2beb231105135e1626c1687146521e8e05578b3fb33143c9f61b82` | Complete accepted strong-twenty-three certificate and assembly review |

No historical accepted certificate is rerun here. Arithmetic success must be independently reconstructed from the declarative rule (10), followed by an uninvolved whole-source audit. The strong-seventeen premise has its separate passing review. This complete package still requires its own independent acceptance before promoting the dimension-twenty-eight, thirty, and thirty-four consequences.

## Retained arithmetic outcome

The single declared triple passed. The run created [the complete retained certificate](septic-eleven-auxiliary-extension.json), containing every one of its $957$ coefficients, all ordered bases, and all $182997$ modular matrix entries.

| String length | Matrix size | Symmetry | Determinant modulo $65521$ |
| --- | --- | --- | --- |
| $1$ | $55$ | Symmetric | $51876$ |
| $2$ | $176$ | Alternating | $46127$ |
| $3$ | $386$ | Symmetric | $62038$ |

All three determinants are nonzero for the same actual triple. Since each entry is an integer, they certify the three rational determinants are nonzero, subject to independent reconstruction. The analytic argument above then proves (1); no extra rank or matrix premise remains.

The measured author run took $0.099092$ seconds and reported peak process memory $35864576$ bytes. The retained JSON is $577440$ bytes. These are measurements of this run, not asymptotic resource claims.

| New artifact | SHA-256 |
| --- | --- |
| Generator `septic-eleven-auxiliary-extension.py` | `17c3513004d35d88b4a8fb45584249cd4361ef0381fb4d460b033d0ee542c210` |
| Complete coefficient and matrix JSON | `db5e7438b53d51762a53aa7a5d7769b8eac2f5f44bf637b80bae735ce6169624` |

The JSON's pretrial-source hash intentionally refers to the version before this outcome and review-status update were appended. The frozen final source has its own separately reported hash. The generator and retained output were not changed after the run, and the candidate was not repeated.
