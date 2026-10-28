# The actual normalization-defect connecting map

Date: 2026-10-28. Status: the canonical Tor identification, the normalization-defect connecting map, its complete primitive ambiguity, and the two-stage comparison with cone primitives below are proved. These are maps for the actual restricted boundary space. Faithfulness on every nonzero descended source has not been proved. The unit entry was reread in full; no finite parameter enumeration or numerical rank computation was made.

The accepted source, coefficient ideal, and all-$h$ condition are those of [rectangle-conormal-closure.md](rectangle-conormal-closure.md). The loss in ordinary cone comparison is retained from [rectangle-ci-comparison.md](rectangle-ci-comparison.md). The present construction uses the square coordinate ring and its normalization instead of projecting away the critical degree.

## Coordinate ring and grading

Let

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j.
$$

Put

$$
I=\ker\alpha,\qquad B=S/I,\qquad
M=R^{(2)}=\bigoplus_{j\ge0}R_{2j},\qquad C=M/B,
\qquad L=(B_0,\ldots,B_n)\subset S.
\tag{1}
$$

Here $B$ denotes the coordinate ring, whereas $B_r$ denotes its independent ambient coefficient variable. All four modules in (1) use the $S$ grading: one square coordinate has degree one and corresponds to coefficient degree two in $R$.

The established power-map theorem gives

$$
I_j=0\ (j\le n),\qquad
B_j=M_j=R_{2j}\ (j\ge n),\qquad C_j=0\ (j\ge n).
\tag{2}
$$

In particular

$$
B_{n-1}=A_{n-1}:=\alpha_{n-1}(S_{n-1})=(J^{n-1})_{2n-2},
\qquad J=(b_0,\ldots,b_{2n}).
$$

Let $U_0$ have basis $e_0,\ldots,e_n$. For an $S$-module $N$, write $K_i(L;N)=N\otimes\Lambda^iU_0(-i)$, with differential given by the actual coefficients $b_0,\ldots,b_n$ after substitution. Its degree-$d$ piece has coefficient module $N_{d-i}$.

## Exact Tor model for the restricted target

Set $N=n+1$ for the critical $S$ degree. The three relevant terms of $K(L;B)_N$ are exactly

$$
\boxed{A_{n-1}\otimes\Lambda^2U_0
\xrightarrow{\delta_2}R_{2n}\otimes U_0
\xrightarrow{\delta_1}R_{2n+2}.}
\tag{3}
$$

Thus, for the original restricted module $\mathscr H_n$ with its $R$ internal grading,

$$
\boxed{(\mathscr H_n)_{2n+2}
\cong\operatorname{Tor}_1^S(S/L,B)_{n+1}
\cong I_{n+1}\cap L.}
\tag{4}
$$

The coefficient restriction in the leftmost term of (3) is built into this Tor group. It has not been replaced by all of $R_{2n-2}$.

Here is the explicit second isomorphism. A cycle $u=(u_r)$ in the middle of (3) has unique lifts $H_r=\alpha_n^{-1}(u_r)\in S_n$. Send its class to

$$
\boxed{\sum_{r=0}^{n}B_rH_r.}
\tag{5}
$$

This polynomial lies in $I_{n+1}\cap L$. If it is zero, ordinary Koszul exactness of the independent variables $B_0,\ldots,B_n$ writes the $H_r$ as a skew Koszul boundary with coefficients in $S_{n-1}$, which pulls back to the permitted space $A_{n-1}$. Conversely every permitted boundary maps to zero. Any polynomial in $I_{n+1}\cap L$ admits such a decomposition into the $B_r$, proving surjectivity. Equivalently, $\operatorname{Tor}_1^S(S/L,B)=(I\cap L)/(LI)$ and $(LI)_{n+1}=0$ by (2).

For the actual descended source

$$
Q((t-x)F)=\sum_{r=0}^{n}f_r(F)x^r,
\qquad c_r=\frac{(-1)^rf_r}{\binom{2n}{r}},
\qquad z_Q=\sum_r c_r e_r,
$$

the cycle $h z_Q$, $h\in R_n$, is sent by (5) to exactly the previously defined $\Theta_h(Q)$. No source reparametrization or binomial factor is omitted.

## The normalization-defect sequence

Apply $K(L;-)$ to the actual short exact sequence

$$
0\longrightarrow B\longrightarrow M\longrightarrow C\longrightarrow0.
\tag{6}
$$

At degree $N=n+1$, the position-one and position-zero terms of $K(L;C)$ vanish by (2). Its position-two homology is therefore the explicit quotient

$$
\boxed{\mathcal D_n:=\operatorname{Tor}_2^S(S/L,C)_{n+1}
=\frac{C_{n-1}\otimes\Lambda^2U_0}
{\delta_3(C_{n-2}\otimes\Lambda^3U_0)}.}
\tag{7}
$$

The resulting exact sequence is

$$
\boxed{\operatorname{Tor}_2^S(S/L,M)_{n+1}
\longrightarrow\mathcal D_n
\xrightarrow{\partial}\operatorname{Tor}_1^S(S/L,B)_{n+1}
\longrightarrow\operatorname{Tor}_1^S(S/L,M)_{n+1}
\longrightarrow0.}
\tag{8}
$$

In particular, after defining

$$
\mathcal P_n=\mathcal D_n/operatorname{im}\bigl(\operatorname{Tor}_2^S(S/L,M)_{n+1}\bigr),
$$

the connecting map is an actual injection

$$
\boxed{0\longrightarrow\mathcal P_n
\xrightarrow{\partial}I_{n+1}\cap L
\longrightarrow\operatorname{Tor}_1^S(S/L,M)_{n+1}
\longrightarrow0.}
\tag{9}
$$

This identifies, faithfully, the obstruction caused by the restricted primitive coefficients after the ordinary homology obstruction has vanished. It does not claim that the incoming $\operatorname{Tor}_2(M)$ map is zero.

## The complete primitive correction

Suppose an actual cycle $u=h z_Q$ is an ordinary Koszul boundary over $R$. Choose a homogeneous skew primitive

$$
p\in R_{2n-2}\otimes\Lambda^2U_0,
\qquad\delta_2p=u.
$$

Its coefficient image $\overline p$ modulo $A_{n-1}$ is a class in (7). It is a cycle there because the position-one coefficient module $C_n$ is zero. Its class in $\mathcal P_n$ is independent of the primitive: changing $p$ by an ordinary second cycle changes the class by the first image in (8).

The connecting map sends this class to $[u]$ in (3), hence to $\Theta_h(Q)$ in (4). In particular,

$$
\boxed{\Theta_h(Q)=0
\quad\Longleftrightarrow\quad
[\overline p]=0\text{ in }\mathcal P_n,}
\tag{10}
$$

provided the ordinary boundary premise is retained.

Concretely, vanishing in (10) is equivalent to the existence of an ordinary second cycle $k$ and an ordinary position-three chain $v$ such that

$$
\boxed{\delta_2k=0,\qquad
p-k-\delta_3v\in A_{n-1}\otimes\Lambda^2U_0.}
\tag{11}
$$

All degrees are fixed: $k$ has coefficient degree $2n-2$, and $v$ has coefficient degree $2n-4$. Applying $\delta_2$ to (11) gives a primitive of $u$ with precisely the permitted coefficients. Conversely such a primitive makes $\overline p$ a class coming from an ordinary second cycle. This proves both directions, including the lower-boundary ambiguity.

Dropping the term $k$ would strengthen the assertion without justification. Dropping the quotient by $\delta_3$ would make the answer depend on the chosen representative of the primitive.

## All multipliers and the actual descended source

For a fixed row-killed $Q$, define the first obstruction map

$$
\mathcal O_Q:R_n\longrightarrow\operatorname{Tor}_1^S(S/L,M)_{n+1},
\qquad h\longmapsto[h z_Q].
\tag{12}
$$

If $\mathcal O_Q=0$, choose ordinary primitives using a fixed linear splitting of $\delta_2$ on its image in this degree. The preceding construction gives a well-defined second map

$$
\mathcal C_Q:R_n\longrightarrow\mathcal P_n,
\qquad h\longmapsto[\overline{p_h}].
\tag{13}
$$

It is independent of the splitting and is linear in $h$. Thus the full exact criterion is

$$
\boxed{\Theta_h(Q)=0\text{ for every }h\in R_n
\quad\Longleftrightarrow\quad
\mathcal O_Q=0\text{ and }\mathcal C_Q=0.}
\tag{14}
$$

The second condition is imposed only after the first one makes it defined. The coefficient spaces and splittings are fixed for the parameter $n$; no independently fitted primitive is used to replace the all-$h$ family.

When $n$ is odd, $c_r$ and $h$ individually have odd coefficient degree in $R$ and are not elements of the even normalization module $M$. The construction uses only their product $hc_r\in R_{2n}=M_n$, so (12)–(14) are valid with the same formulas for both parities. No nonexistent lower-degree class of $z_Q$ in $M$ is assumed.

## A concrete dual test for the conductor class

The top defect space is

$$
C_{n-1}=R_{2n-2}/A_{n-1}.
$$

It is the top degree of the level Artinian quotient $R/J^{n-1}$ from the verified power-ideal resolution. In particular,

$$
\dim C_{n-1}
=\binom{3n-2}{n}-\binom{3n-1}{n-1}
=\binom{3n-2}{n-2}.
\tag{15}
$$

The actual maps, rather than only this dimension, enter the test. Multiplication by $b_i$ gives

$$
C_{n-2}\longrightarrow C_{n-1},\qquad\overline f\longmapsto\overline{b_i f},
$$

which is well-defined since $b_i\alpha_{n-2}(S_{n-2})\subseteq A_{n-1}$.

A dual functional on (7) is a skew family $\lambda_{rs}\in C_{n-1}^*$ satisfying

$$
\boxed{\lambda_{jk}(\overline{b_i f})
-\lambda_{ik}(\overline{b_j f})
+\lambda_{ij}(\overline{b_k f})=0}
\tag{16}
$$

for every $i<j<k$ and $f\in R_{2n-4}$. To descend further to $\mathcal P_n^*$, it must also annihilate the coefficient image of every ordinary degree-$(2n-2)$ second cycle. For such a functional, the scalar

$$
\boxed{\sum_{r<s}\lambda_{rs}(\overline{p_{h,rs}})}
\tag{17}
$$

is independent of every primitive and lower-boundary choice in (11). A nonzero value is an actual certificate that $\Theta_h(Q)\ne0$. This supplies a concrete test space for nonvanishing; no claim that a suitable functional has been constructed for every nonzero descended $Q$ is made.

## Retaining the tangent-cone correction

The earlier ordinary cone argument gives, for $n\ge6$ and every $h\in R_n$, a homogeneous representation

$$
h=\sum_i u_i t_i+\sum_r v_r b_r,
\qquad u_i,v_r\in R_{n-2}.
$$

For a row cycle, its cone primitive has the lifted form

$$
p_h=\left(\sum_r v_r e_r\right)\wedge z_Q,
\qquad
r_h:=h z_Q-\delta_2p_h=\left(\sum_i u_i t_i\right)z_Q.
\tag{18}
$$

The cycle $r_h$ retains all the tangent terms that disappeared on the cone. Its ordinary homology class is exactly $\mathcal O_Q(h)$. If that class is zero, choose a correction $q_h$ with $\delta_2q_h=r_h$. The full primitive $p_h+q_h$, rather than $p_h$ alone, is then inserted into (13), (16), and (17).

This is a genuine two-stage derived comparison: the first stage lifts off the tangent cone; the second stage measures the normalization-defect class of the corrected primitive. Changes of the cone representation and of $q_h$ are absorbed by the ordinary second-cycle quotient in (9). Neither stage is inferred from the zero degree-$n$ half quotient.

## Remaining faithful-source question

Equations (4), (9), and (14) are exact statements about the full actual target and all multipliers. The remaining theorem would have to show that no nonzero descended $Q$ can satisfy both $\mathcal O_Q=0$ and $\mathcal C_Q=0$.

The completed scheme membership $Q\in J_G$ under the all-$h$ premise is retained, but it does not prove that the ordinary class in (12) vanishes or classify its coefficient-conductor class. In particular, regularity of the last variable on $R/J_0$ is not silently promoted to regularity on ordinary first Koszul homology. That ordinary torsion question and the complete primitive ambiguity in (11) remain explicit.

No faithful-source theorem, structural nonzero descended kernel, or ordinary-row-to-all-normal-vanishing implication is proved here. The result is the actual Tor and conductor connecting map, with its maps, gradings, parity, all-$h$ quantifier, and tangent corrections fixed. RC remains unresolved.
