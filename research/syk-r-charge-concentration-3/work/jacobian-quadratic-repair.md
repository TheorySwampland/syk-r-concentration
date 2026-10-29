# The full principal repair of the quadratic Jacobian symbol

Date: 2026-10-28. Status: the raw repair indices, conditional Jacobian primitive, raised identities, and raised-degree loop below are proved. No uniform range of Jacobian exactness is established. Raised exactness alone does not remove the intervening raw cohomology classes.

The [entry](../ENTRY.md) was reread in full. The [quadratic polarization symbol](jacobian-polarization-transfer.md) and the actual first-failure hypotheses are inputs. This note uses the full generic coefficient field and does not claim polynomial primitive descent from generic cohomology vanishing.

## The two different principal differentials

Assume $q\ge5$ odd, $N=2p+q+1$, and $p\ge q+4$. On the two-copy exterior algebra write

$$
c=M_{C(x)},\qquad d=M_{C^{[1]}(x,y)},\qquad
U=\sum_i x_i\iota_{y_i},\qquad
L=\sum_i y_i\iota_{x_i}.
\tag{1}
$$

The exact operator identities are

$$
c^2=d^2=0,\qquad cd=-dc,\qquad
[U,d]=q c,\qquad[U,c]=0,\qquad[L,c]=d.
\tag{2}
$$

For $k\ge0$, they imply

$$
U^kd=dU^k+kq cU^{k-1}.
\tag{3}
$$

Let $\nu$ denote the actual representative $-2\alpha^{[1]}\beta^{[1]}$ of the canonical quadratic symbol. The preceding note proves

$$
d\nu=0,\qquad c\nu=0,\qquad U\nu=0,
\qquad (\deg_x\nu,\deg_y\nu)=(2p-2,2).
\tag{4}
$$

The first-failure cohomology is supported in $[p,p+q+1]$. Since $2p-2>p+q+1$ in the stated range, one can choose an actual coefficientwise principal primitive

$$
\nu=c\tau_0,
\qquad
(\deg_x\tau_0,\deg_y\tau_0)=(2p-q-2,2).
\tag{5}
$$

This is a primitive for c. The required Jacobian primitive would instead be a form h with $dh=\nu$.

## The full raw repair and its exact obstruction band

The raw recursion is

$$
\boxed{
d\tau_r=c\tau_{r+1},\qquad
(\deg_x\tau_r,\deg_y\tau_r)=(2p-q-r-2,r+2).
}
\tag{6}
$$

If $\tau_r$ has been constructed through the preceding equations, then $cd\tau_r=0$. The next raw obstruction is the actual class

$$
\boxed{
o_r=[d\tau_r]\in
H_C^{2p-r-3}\otimes\Lambda^{r+3}V_y.
}
\tag{7}
$$

Its vanishing supplies the next equation in (6). The primitive itself must be retained. A cohomology zero in (7) does not assert $d\tau_r=0$ literally.

The support band makes the only potentially nonzero raw stages

$$
\boxed{p-q-4\le r\le p-3.}
\tag{8}
$$

There are $q+2$ such stages. Their coefficient degrees run once through $p+q+1,p+q,\ldots,p$. All earlier stages have coefficient degree above the band; all later stages have coefficient degree below it.

Consequently the initial high-degree vanishing constructs $\tau_0,\ldots,\tau_{p-q-4}$, but does not construct the next raw primitive at the first index in (8). If choices can be made that kill every obstruction in (8), the later low-degree repairs are automatic. The tower then terminates at

$$
m=2p-q-1,
\qquad \deg_x\tau_m=-1,
\qquad \tau_m=0.
\tag{9}
$$

The preceding repair equation at that endpoint is literally zero, since its possible principal primitive has negative x-degree.

Choices of a repair are not ignored. For instance replacing $\tau_r$ by $\tau_r+c\eta$ changes $d\tau_r$ by $-c\,d\eta$, and changes an existing next primitive by $-d\eta$. Such changes preserve the earlier equation but must propagate through the remaining tower.

## The exact telescoping Jacobian primitive

Along any existing raw tower define

$$
A_r=cU^r\tau_r,
\qquad
h_r=U^{r+1}\tau_r,
\qquad
t_r=Uh_r=U^{r+2}\tau_r.
\tag{10}
$$

Their bidegrees are independent of r:

$$
\deg(A_r)=(2p-2,2),\quad
\deg(h_r)=(2p-q-1,1),\quad
\deg(t_r)=(2p-q,0).
\tag{11}
$$

Equation (3) gives, whenever the next raw repair exists,

$$
\boxed{dh_r=A_{r+1}-(r+1)qA_r.}
\tag{12}
$$

Each $A_r$ is d-closed: this follows from $cd\tau_r=0$ and $[U,c]=0$. Hence

$$
[A_r]=q^r r![\nu]\quad\text{in }H(d)
\tag{13}
$$

for every r reached by the raw tower. More explicitly,

$$
\boxed{
\nu=\frac{A_m}{q^m m!}
-d\left(\sum_{r=0}^{m-1}\frac{h_r}{q^{r+1}(r+1)!}\right).
}
\tag{14}
$$

If the complete raw repair reaches (9), this gives the actual Jacobian primitive

$$
\boxed{
\nu=-d\left(\sum_{r=0}^{m-1}\frac{U^{r+1}\tau_r}{q^{r+1}(r+1)!}\right).
}
\tag{15}
$$

This is a sufficient criterion. No necessity of a particular raw repair tower is asserted merely from knowing that $\nu$ is a Jacobian boundary.

There is also an exact endpoint formula that does not assume the next raw repair. If the tower reaches $\tau_R$, apply (3) to its actual remaining obstruction and telescope the preceding equations. The result is

$$
\boxed{
\nu+d\left(\sum_{s=0}^{R}
\frac{U^{s+1}\tau_s}{q^{s+1}(s+1)!}\right)
=\frac{U^{R+1}(d\tau_R)}{q^{R+1}(R+1)!}.
}
\tag{15a}
$$

At the first potentially nonzero raw stage $R=p-q-4$, the automatically constructed endpoint has

$$
\deg\tau_R=(p+2,p-q-2),
\qquad
\deg(d\tau_R)=(p+q+1,p-q-1).
\tag{15b}
$$

Thus (15a) presents $\nu$, modulo an actual Jacobian boundary, as the indicated raising of one actual top-degree principal obstruction. The preimage $\tau_R$ is not asserted C-closed; its x-degree $p+2$ does not make it a class in the late head.

When $p\ge q+5$, the companion [cubic repair](jacobian-cubic-repair.md) reaches the same preimage and obstruction bidegrees after its own $p-q-5$ automatic repairs. Both endpoints use the same operator d on $\Lambda^{p+2}V_x\otimes\Lambda^{p-q-2}V_y$. Their initial tensor symmetries and raising powers differ, and no identification of the two actual endpoint images is asserted.

## Every raised identity that is used

The forms $h_r$ have y-degree one, so $U^2h_r=0$. Apply $U^2$ to (12) and use (3):

$$
U^2A_{r+1}=(r+3)q\,U^2A_r.
$$

Starting from $U\nu=0$, this proves

$$
\boxed{U^2A_r=0,\qquad ct_r=0}
\tag{16}
$$

at every reached stage. In particular the pure-x form $t_r$ is a genuine C-cycle of degree $2p-q$.

Applying U once to (12), or applying (3) directly, gives the further exact relations

$$
\boxed{
ch_0=0,\qquad
dt_r=ch_{r+1}-(r+2)q\,ch_r.
}
\tag{17}
$$

Thus $h_r$ need not itself be C-closed. It is not legitimate to apply the support gap directly to every $h_r$ just because its coefficient degree is fixed. Since $ct_r=0$, the last identity in (2) gives $dt_r=-cLt_r$. Consequently the precise closed combination is

$$
\boxed{c\bigl(h_{r+1}-(r+2)q h_r+Lt_r\bigr)=0.}
\tag{18}
$$

Its x-degree is $2p-q-1$. The pure-x classes in (16) vanish by the upper support gap when $p\ge2q+2$; the classes of (18) vanish when $p\ge2q+3$. These conclusions supply C-primitives for the indicated cycles, not raw primitives in (6). They do not set $t_r$, $h_r$, or the next $o_r$ literally to zero.

## Raising the raw obstruction returns to the original degree

Suppose a raw tower has reached $\tau_r$, but no next raw primitive has been supplied. Put

$$
R_r=U^{r+1}(d\tau_r).
\tag{19}
$$

It is C-closed. Its x-degree is

$$
\boxed{(2p-r-3)+(r+1)=2p-2,}
\tag{20}
$$

and its y-degree is two. Thus, for every $p\ge q+4$, it is automatically C-exact by the very same support gap that supplied (5). Choose

$$
R_r=c\chi_r,
\qquad
\deg\chi_r=(2p-q-2,2).
\tag{21}
$$

This primitive has exactly the bidegree of $\tau_0$, independently of r. The exact commutator identity at this blocked stage is

$$
\boxed{
dh_r=c\chi_r-(r+1)qA_r.
}
\tag{22}
$$

It replaces the same d-cohomology class by another C-exact representative in the original bidegree. It does not construct $\tau_{r+1}$, whose required bidegree is $(2p-q-r-3,r+3)$ and whose defining equation is the unraised equation (6).

Even the raising constraint on the new representative has a retained correction:

$$
U(c\chi_r)=dt_r+(r+2)q\,ch_r.
\tag{23}
$$

It must not be replaced by literal U-primitivity without another construction. Equations (20)--(23) exhibit the actual degree loop; there is no increasing degree or decreasing raw-obstruction index supplied by (21).

## What the generic exterior annihilation adds

The generic identity $E_{\ge q}H_C=0$ does imply

$$
U^k=0\quad\text{on }H_C\otimes\Lambda V_y
\qquad(k\ge q),
\tag{24}
$$

because every summand of $U^k$ multiplies the x-coefficient by k exterior vectors before contracting y-indices. In particular $U^{r+1}o_r=0$ when $r+1\ge q$.

If $p\ge2q+3$, then the first critical index $r_0=p-q-4$ already satisfies $r_0+1\ge q$. In that range (24) kills the raised image of **every** class in every actual critical obstruction module (7), rather than selecting a smaller class of admissible raw obstructions. In the remaining range $q+4\le p<2q+3$, (20) still makes every raised obstruction class zero by its target degree. Thus raised exactness is automatic throughout the full range of (5).

The missing implication is a construction that turns the raised primitive (21) into the raw primitive (6), or another independent identity that makes the raw class (7) zero. No such construction has been obtained here. Applying $E_{\ge q}H_C=0$ after raising does not furnish it.

## Scope of the conclusion

The complete calculation identifies the $q+2$ raw obstruction stages, gives an explicit Jacobian primitive if those stages are repaired, and proves all of (16)--(23) without discarding intervening C-classes. It yields no unconditional Jacobian exactness range for $\nu$.

All generic C-primitives may be rational in the shared coefficients. Clearing denominators can increase coefficient degree, so no polynomial-degree termination is inferred. The only termination used in (9) and (15) is negative physical x-degree after an actual full raw repair.

Finally, even a future theorem making $\nu$ a Jacobian boundary would remove only the y-degree-two associated-graded tensor image from the preceding note. It would not by itself exclude bottom tensor classes in higher y-filtration or prove that a first failure is impossible.
