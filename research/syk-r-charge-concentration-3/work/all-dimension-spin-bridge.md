# The spin matrix bridge in arbitrary first-failure dimension

Date: 2026-10-28. Status: the actual obstruction sequence, parity-dependent raw kernel statement, and two limitations of the old primitive detector below are proved. They do not establish the full all-dimension matrix injection. Independent mathematical review remains pending.

The unit [entry](../ENTRY.md) was reread in full. This branch concerns a hypothetical first RC failure

$$
N=2p+q+1,\qquad q=2h+1\ge3,\qquad p\ge q+1.
\tag{1}
$$

The normalized body is $W$ of dimension $2p+1$, and $\eta\in\Lambda^qW$ is full generic. Since $\dim W<N$, the first-failure assumption supplies RC in this smaller dimension. The preceding even-dimensional extension also supplies the closed window in its zero-index residue. Thus

$$
M=H_\eta(W),\qquad
M^j=0\quad\text{unless}\quad p-h\le j\le p+h+1.
\tag{2}
$$

The matrix has odd size $q$ and actual two-form entries. The target is

$$
\Omega:U\otimes M^{p-1}\longrightarrow U^*\otimes M^{p+1},
\qquad\dim U=q.
\tag{3}
$$

No arbitrary maps between the cohomology spaces replace exterior multiplication. The first-wall higher-compound calculation is a separate branch and is not revisited here.

## The exact primitive obstruction sequence

This part applies to any matrix of actual even two-form entries, independently of the spin witness. Put $E=\Lambda W$ and define graded exterior modules

$$
K^j=\ker\bigl(\Omega:U\otimes E^j\to U^*\otimes E^{j+2}\bigr),
\qquad
R^j=\frac{U^*\otimes E^j}{\Omega(U\otimes E^{j-2})}.
\tag{4}
$$

Multiplication by $\eta$ is a differential on both modules. Write

$$
a=p-1,\qquad d=p+1-q=a+2-q.
\tag{5}
$$

Since $d=p-2h<p-h$, equation (2) gives $H_\eta^d(E)=0$.

**Proposition.** There is an exact sequence of actual cohomology spaces

$$
\boxed{
H_\eta^a(K)
\longrightarrow
\ker\bigl(\Omega:U\otimes M^a\to U^*\otimes M^{a+2}\bigr)
\xrightarrow{\ \kappa\ }
H_\eta^d(R)
\xrightarrow{\ \delta\ }
H_\eta^{a+q}(K).
}
\tag{6}
$$

The initial arrow is induced by the inclusion of $K$ into $U\otimes E$. No injectivity of that initial arrow is asserted.

**Proof.** Represent a class in the middle kernel by an actual $\eta$-cycle $x\in U\otimes E^a$. Choose $y\in U^*\otimes E^d$ with

$$
\Omega x=\eta y.
\tag{7}
$$

Then $[y]\in R^d$ is an $\eta$-cycle. Two choices of $y$ differ by an $\eta$-cycle in $U^*\otimes E^d$, hence by an $\eta$-boundary because $H_\eta^d(E)=0$. Changing $x$ by the incoming boundary $\eta v$ changes $y$ by $\Omega v$. Therefore $\kappa([x])=[y]$ is well-defined in $H_\eta^d(R)$.

Conversely, an $\eta$-cycle class in $R^d$ has a representative $y$ satisfying $\eta y=\Omega x$ for some $x\in U\otimes E^a$. The identity $\eta\Omega=\Omega\eta$ gives $\eta x\in K^{a+q}$. Define

$$
\delta([y])=[\eta x].
\tag{8}
$$

Changing $x$ by $k\in K^a$ changes $\eta x$ by a boundary in $K$. Changing $y$ by an $\Omega$-multiple changes $x$ by an $\eta$-multiple, and changing $y$ by an $\eta$-multiple leaves $\eta y$ unchanged. Thus (8) is well-defined.

If $\kappa([x])=0$, write $y=\Omega v+\eta w$. Then $x-\eta v$ is an $\eta$-cycle in $K^a$, proving exactness at the matrix kernel. If $\delta([y])=0$, choose $k\in K^a$ with $\eta x=\eta k$; then $x-k$ is a cycle representing a matrix-kernel class sent to $[y]$. This proves exactness at $H_\eta^d(R)$. $\square$

The strong first-wall primitive condition is therefore replaced by a cohomology group of the actual cokernel, together with its connecting map. A nonzero primitive class need not produce a kernel of (3): it can have nonzero image under $\delta$. Conversely, discarding that connecting map can discard the obstruction that prevents a primitive lift from being an actual cycle.

Sufficient conditions for injection in (3) are $H_\eta^a(K)=0$ and $H_\eta^d(R)=0$. They are sufficient rather than necessary; the exact sequence permits weaker conclusions based on the two displayed maps.

## Incoming primitive boundaries become unavoidable

The first-wall proof used injectivity of the unquotiented map $\eta:R^d\to R^{d+q}$ because its primitive degree was two. That unquotiented condition cannot persist uniformly.

**Proposition.** If $p\ge2q-1$, then for every fixed two-form matrix $\Omega$, multiplication by full generic $\eta$ on $R^d$ has a nonzero kernel coming from incoming boundaries.

**Proof.** Here $d=p+1-q\ge q$, while $d<p$. Since $\dim W=2p+1$, the strict increase of binomial coefficients below the middle gives

$$
\dim R^d\ge q\left[\binom{2p+1}{d}-\binom{2p+1}{d-2}\right]>0.
$$

The module $R$ is generated in degree zero, so exterior products give a surjection

$$
E^q\otimes R^{d-q}\longrightarrow R^d.
$$

Consequently some $\eta$ acts nontrivially from $R^{d-q}$ to $R^d$, and the same holds on a nonempty open of full $\eta$ coefficients. Its nonzero image lies in the kernel of $\eta:R^d\to R^{d+q}$ because $q$ is odd. $\square$

This is a uniform failure of the old unquotiented sufficient condition, not a failure of (3). The correct object in (6) divides out exactly these incoming boundaries.

## Independent scalar and body parameters

Use the accepted spin matrix

$$
U=\operatorname{Sym}^{2h}H,\qquad
\Omega=\rho_h(X(B)),\qquad\dim H=2.
$$

Its scalar polynomial ring is $S=\operatorname{Sym}(\operatorname{Sym}^2H)$, with variable degree two. The scalar Pfaffian quotient is $A_h=S/\operatorname{Ann}(Q^{h-1})$. It is the finite $\operatorname{Sp}_4$ module of highest weight $(h-1,h-1)$ with physical Levi twist $\det^{h-1}H$.

Let $E_0$ be symplectic of dimension $2r$, independently of $h$, and put $Z=E_0\otimes H$. The three forms $B_+,B_0,B_-$ are the actual quadratic forms of the [body decomposition](spin-body-decomposition.md). Its channels are

$$
\Lambda Z
=\bigoplus_{a_0+b\le r}
V^{\operatorname{Sp}(E_0)}_{(2^{a_0},1^b)}
\otimes V^{\operatorname{Sp}_4}_{(s+b,s)},
\qquad s=r-a_0-b,
\tag{9}
$$

with body twist $\det^rH$. The [actual graph-Koszul construction](spin-body-derived-tensor.md) tensors this with the scalar module using the difference of the two actions. The total physical twist is therefore

$$
t_0=r+h-1.
\tag{10}
$$

For every actual tensor constituent $V^{\operatorname{Sp}_4}_{(m,n)}$, $m\ge n\ge0$, the same four signed Weyl weights used in the [body Tor derivation](spin-body-tor.md) give

$$
\begin{array}{c|c|c}
i&\operatorname{GL}(H)\text{ type}&\text{physical degree}\\\hline
0&\det^{t_0-m}H\otimes\operatorname{Sym}^{m-n}H&2t_0-m-n\\
1&\det^{t_0-m}H\otimes\operatorname{Sym}^{m+n+2}H&2t_0+2-m+n\\
2&\det^{t_0-n+1}H\otimes\operatorname{Sym}^{m+n+2}H&2t_0+4+m-n\\
3&\det^{t_0+n+3}H\otimes\operatorname{Sym}^{m-n}H&2t_0+6+m+n.
\end{array}
\tag{11}
$$

The upper bound $m\le(h-1)+(s+b)\le t_0$ retains nonnegative determinant exponents. In particular,

$$
\operatorname{Tor}_2^S(A_h,\Lambda Z)_D=0\quad(D<2r+q+1),
\qquad
\operatorname{Tor}_3^S(A_h,\Lambda Z)_D=0\quad(D<2r+q+3).
\tag{12}
$$

These are derived with $r$ and $h$ independent. They do not substitute $r=h+1$ after the body dimension has changed.

## Even primitive center

If $p=2r$ is even, take $W=Z\oplus\mathbb Cz$. The spectator adds only nonnegative degree shifts to (12), so second Tor vanishes below $p+q+1$ and third Tor below $p+q+3$.

Let $P=(P_i)$ be the actual maximal-Pfaffian column of $\Omega$, whose entries have exterior degree $q-1$. The scalar Pfaffian resolution has physical shifts

$$
0\longrightarrow S(-2q)
\xrightarrow{P} U\otimes S(-q-1)
\xrightarrow{\Omega}U^*\otimes S(-q+1)
\longrightarrow S.
\tag{13}
$$

The raw matrix in source degree $p-1$ is at total degree $D=p+q$. By (12), its second and third homology vanish there. Therefore

$$
\boxed{
K^{p-1}=P\,E^{p-q},\qquad
P:E^{p-q}\hookrightarrow U\otimes E^{p-1}.
}
\tag{14}
$$

Thus the first-wall raw kernel description does extend to every even $p\ge q+1$, with its Pfaffian-column input growing from degree one to degree $p-q$.

Equation (14) alone does not compute $H_\eta^{p-1}(K)$ in (6). The cycle equation involves $K^{p+q-1}$, where the total degree is $p+2q$ and the gap (12) no longer removes all second Tor. Likewise, replacing $P E^{p-q}$ by $P H_\eta^{p-q}$ is invalid unless the required lifting through the kernel of $P$ is proved. The latter cohomology group vanishes by (2), but the replacement is precisely an unproved exactness step.

## The new coupled Tor-one repair

There is a further change even in the parity where (14) survives. Write $T_i^j=\operatorname{Tor}_i^S(A_h,\Lambda Z)_j$ and retain $p=2r$. Equation (11) gives $T_1^j=0$ for $j>p+q-1$. Since $W=Z\oplus\mathbb Cz$,

$$
\operatorname{Tor}_1^S(A_h,\Lambda W)_p=T_1^p\oplus zT_1^{p-1},
\qquad
\operatorname{Tor}_1^S(A_h,\Lambda W)_{p+q}=zT_1^{p+q-1}.
$$

For $\eta=\eta_0+z\eta_1$, the actual induced action is therefore

$$
\boxed{
(u,zv)\longmapsto z(\eta_1u-\eta_0v).
}
\tag{14a}
$$

The minus sign is the odd degree of $\eta_0$. At the first wall $p=q+1$, the complete lower Tor gap makes $T_1^{p-1}=0$. For every later even $p\ge q+3$, that second source is genuinely present.

To see this without tensor multiplicity enumeration, choose the body channel

$$
a_0=r-h-2,\qquad b=3,\qquad s=h-1.
$$

Its first Cartan relation is $B_+^h\xi_{a_0,3}=0$ in physical degree $p-1$. The scalar ideal contains the entire $\operatorname{SL}_2$ orbit of $x_+^h$, so this first-relation module maps to zero after tensoring with $A_h$. Its next relation term starts in physical degree $p+7$, hence cannot bound it. Consequently

$$
V^{\operatorname{Sp}(E_0)}_{(2^{r-h-2},1^3)}
\otimes\det^{r-h-2}H\otimes\operatorname{Sym}^{q+2}H
\subseteq T_1^{p-1},
\tag{14b}
$$

The nonzero second summand in (14a) can cancel against the spectator action on the first summand. Proving injection of either piece separately would not eliminate that coupled kernel.

## Odd primitive center

If $p=2r+1$ is odd, the natural full hyperbody construction has

$$
W=Z\oplus T,\qquad\dim T=3.
$$

Now second Tor starts at $2r+q+1=p+q$, exactly the total degree of the matrix source. This first degree is genuinely occupied. In (9), choose

$$
b=0,\qquad s=h-1,\qquad a_0=r-h+1.
$$

This body channel has $\operatorname{Sp}_4$ type $(h-1,h-1)$. Its tensor product with the scalar module contains the trivial representation. The $m=n=0$ term of (11) gives the nonzero summand

$$
\boxed{
V^{\operatorname{Sp}(E_0)}_{(2^{r-h+1})}
\otimes\det^{r+h}H\otimes\operatorname{Sym}^2H
\subseteq\operatorname{Tor}_2^S(A_h,\Lambda W)_{p+q}.
}
\tag{15}
$$

The assumptions in (1) ensure $0\le r-h+1\le r$. Spectator shifts do not contribute additional terms from a lower second-Tor degree, since there is no such degree.

Third Tor still vanishes at $p+q$. Hence $P:E^{p-q}\to U\otimes E^{p-1}$ is injective, but the actual raw kernel has the exact extension

$$
\boxed{
0\longrightarrow P E^{p-q}
\longrightarrow K^{p-1}
\longrightarrow\operatorname{Tor}_2^S(A_h,\Lambda W)_{p+q}
\longrightarrow0.
}
\tag{16}
$$

This is an actual uniform extra raw kernel, not a statement that it survives $\eta$-cohomology. The extra class can fail to be an $\eta$-cycle or can be an incoming boundary. A construction using a codimension-one restriction of a larger hyperbody would be a different witness and requires its own module calculation; (15) does not classify it.

## The full annihilator of the middle body socle

There is a useful all-degree extension of the first-wall body detector. For $Z=E_0\otimes H$, put

$$
\mathcal P_r=V^{\operatorname{Sp}(E_0)}_{(2^r)}\subseteq\Lambda^{2r}Z,
\qquad L=\operatorname{span}(B_+,B_0,B_-).
$$

**Proposition.** In the complete exterior algebra,

$$
\boxed{\operatorname{Ann}_{\Lambda Z}(\mathcal P_r)=(L).}
\tag{17}
$$

The same identity holds after adjoining any spectator space.

**Proof.** The complete common annihilator of the three $B$ operators is the sum of the top $S$-socles of the channels (9). The channel indexed by $(a_0,b)$ has top degree $4r-2a_0-b$ and $H$-type $\operatorname{Sym}^bH$ with its degree twist, as recorded in the body decomposition.

Choose symplectic basis $e_i,f_i$ of $E_0$ and basis $u,v$ of $H$. A highest vector of $\mathcal P_r$ is

$$
\xi=\prod_{i=1}^r(e_i u)(e_i v).
$$

For every $(a_0,b)$, the nonzero product

$$
\xi\,
\prod_{i=a_0+1}^{a_0+b}(f_i u)
\prod_{i=a_0+b+1}^{r}(f_i u)(f_i v)
\tag{18}
$$

has the specified top degree, symplectic highest weight $(2^{a_0},1^b)$ and $H$-highest weight $b$. Positive symplectic root operators either create an already occupied $e$ factor or replace an occupied $f_i$ by an already occupied later $f_j$; the $H$ raising operator also creates a repeated factor. Thus (18) is the highest vector of that top channel. Its group orbit spans the whole top channel.

It follows that $\operatorname{Ann}(L)=\mathcal P_r\Lambda Z$. Frobenius double-annihilator duality gives $\operatorname{Ann}(\mathcal P_r)=(L)$. Spectators preserve the identity coefficientwise. $\square$

This proves joint detection by the complete middle socle in every primitive degree. It does not say that one generic $\eta$ separates all those primitive classes simultaneously.

## A uniform dimension barrier for the old single-socle detector

Return to even $p=2r$, with $d=2r-2h$. The componentwise detector used at the first wall would now be

$$
\Phi_\eta:(\Lambda W/(L))^d\longrightarrow\mathcal P_r^*,
\qquad
\gamma\longmapsto\bigl[\pi\mapsto\operatorname{top}_W(\eta\gamma\pi)\bigr].
\tag{19}
$$

The source contains the primitive generator channel

$$
V^{\operatorname{Sp}_{2r}}_{(2^{r-h})}
\subseteq(\Lambda Z/(L))^{2r-2h}.
$$

This single channel eventually has dimension larger than $\mathcal P_r$. Here is a uniform explicit bound, derived from Weyl dimensions without finite exterior matrices. Let $D_{r,k}=\dim V^{\operatorname{Sp}_{2r}}_{(2^k)}$. Comparing the Weyl products for the weights $(2^k)$ and $(2^{k-1})$ gives

$$
\frac{D_{r,k-1}}{D_{r,k}}
=\frac{k(k+1)(2r-2k+5)(2r-2k+6)}
{(2r-2k+2)(2r-2k+3)(2r-k+4)(2r-k+5)}.
\tag{20a}
$$

Only roots involving the kth coordinate change. The $e_i-e_k$ and $e_k-e_j$ products contribute $k(k+1)/[(r-k+1)(r-k+2)]$; combining the $2e_k$ factor with the two $e_i+e_j$ telescoping products gives the displayed ratio. Multiplying (20a) for $k=r,r-1,\ldots,r-h+1$ yields

$$
\frac{D_{r,r-h}}{D_{r,r}}
=c_h\prod_{j=1}^h
\frac{(r-j+1)(r-j+2)}{(r+j+3)(r+j+4)},
\quad
c_h=\frac{(h+1)(h+2)(2h+3)}6.
\tag{20}
$$

Each of the $2h$ factors in (20) is at least $1-(2h+2)/r$. For $r\ge8h(h+1)$, Bernoulli's inequality therefore gives a product at least $1-4h(h+1)/r\ge1/2$. Since $c_h\ge5$,

$$
\frac{D_{r,r-h}}{D_{r,r}}
\ge\frac{c_h}{2}>1.
\tag{21}
$$

Thus (19) is not injective for any $\eta$ whenever $r\ge8h(h+1)$, equivalently even $p\ge4(q^2-1)$. This is a uniform failure of this particular first-stage detector, even though its collective annihilator is exactly known by (17). It is not a failure of the full matrix map (3): the complete dual matrix kernel has further body channels, and (6) retains both incoming primitive boundaries and the cycle-lifting obstruction.

## Research boundary

The old matrix proof extends uniformly at the raw-kernel level for even $p$, but not for the natural three-spectator construction when $p$ is odd. The old unquotiented primitive condition necessarily develops incoming boundaries for $p\ge2q-1$, and the middle-socle detector itself has a uniform dimension obstruction for sufficiently large even $p$.

The exact remaining object is the sequence (6). A successful argument must control the actual cohomology of $K$ and $R$, or the maps between those groups, with the growing primitive degree and the extra odd-$p$ body channel retained. The companion [module interface](odd-matrix-module-interface.md) gives conditional all-dimension socle separation and a coefficient-degree restriction for polynomial matrix kernels; neither note promotes those necessary conditions to full injection.

The first-wall universal polynomial upgrade also used a torsion-free cohomology source with a single incoming column. At general source degree $p-1$, the incoming exterior space is $E^{p-q-1}$, so that particular torsion-free argument no longer applies automatically. Generic injection and injection of the complete universal polynomial module must be kept separate unless a new torsion-free theorem is supplied.

No full higher-compound claim, first-wall conclusion, or all-$N$ RC conclusion is made. No RESULT edit, commit, finite parameter enumeration, or numerical rank certificate was used.
