# The exact two-coordinate quotient at the interior resonance

Date: 2026-10-28. Status: proved by specialization of the actual interior symbol and the polynomial identities below; independent review pending.

For every integer $i\ge3$, specialize the auxiliary collision parameters to

$$
q=3i,\qquad (a,b)=(i+2,2i+2).
\tag{1}
$$

The actual middle and one-step highest CD second normals are independent at every such resonance. This note gives the exact four-coordinate old quotient and a polynomial two-coordinate quotient that removes these two CD columns. No exceptional denominator or rank failure occurs for $i\ge3$.

The field-functional calculation that removes the C² and D² second images is separate. After that product projection has been applied, the composite quotient supplied here removes exactly the remaining two scalar CD directions. No third coefficient is computed in this note, and no new rank gain or RC conclusion is asserted.

## Actual normalization

Start from [the interior mixed symbol](interior-mixed-symbol.md) and its frozen [exact record](interior-mixed-symbol.json). Every source correction in that record is retained before specialization; H and G are not replaced by independently chosen coefficients.

At (1), the target separate primitive type is $(i-1,2i-1)$. Normalize the eight augmented target coordinates by the same nonzero coefficient

$$
G_{i-2}=[X^{i-2}Y^{q-i+2}]G_0.
$$

Order the normalized coordinates as

$$
y=(a_{0,i+2},a_{1,i+1},a_{1,i+2},
b_i,b_{i+1},b_{i+2},a_{-,i+1},a_{-,i+2}),
\tag{2}
$$

where the subscripts after each row name are X exponents. The bottom row is the actual $b=a_2-G\beta$. The Y exponent is fixed by the row's total degree.

## Four-coordinate old quotient

Put

$$
d_i=(3i+1)(4i-1),\qquad e_i=2i+1.
$$

The exact old quotient $z=\mathcal O_i y$ is

$$
\begin{aligned}
z_0={}&y_0+\frac{6i-1}{d_i}y_2+\frac{12i}{d_i}y_4
+\frac{6i^2+15i+1}{e_id_i}y_5+\frac4{d_i}y_7,\\
z_1={}&y_1+\frac{6i^2+5i-2}{2d_i}y_2
-\frac{3i+1}{d_i}y_4
-\frac{6i^2+23i+5}{4e_id_i}y_5-\frac2{d_i}y_7,\\
z_2={}&y_3+\frac{(i+1)(6i-1)}{d_i}y_4
+\frac{(i+1)(6i^2+11i-1)}{4e_id_i}y_5,\\
z_3={}&y_6+\frac{3i^2+4i-1}{d_i}y_7.
\end{aligned}
\tag{3}
$$

Its identity coordinates are $y_0,y_1,y_3,y_6$. It annihilates the four actual old source columns $K_3,LK_2,L^2K_1,K_2$, with the last column odd. The eliminated old pivot uses row indices $(2,4,5,7)$ and has determinant

$$
\boxed{
-\frac{17496i^3(2i+1)(3i+1)^5(3i+2)(4i-1)^4(6i+1)^2}
{(i-1)^4(i+1)^4(i+2)^4}.}
\tag{4}
$$

Thus the old image has rank four, $\mathcal O_i$ has rank four, and its kernel is exactly that image. Every denominator in (3)–(4) is nonzero for $i\ge3$.

## Two surviving CD directions

Let m,h denote the middle and one-step highest CD columns after (3). They are columns three and four of the actual interior four-by-six symbol, in its stated one-based order. Define

$$
Q_-=12i^2-3i-1,\qquad Q_+=12i^2+2i-1,
$$

$$
T=135i^5+468i^4+312i^3+28i^2-17i-2.
\tag{5}
$$

Their last two entries satisfy the exact formulas

$$
\boxed{
h_2=\frac{(6i+1)T}{2i(i-1)(i+1)^2(i+2)(2i+1)^2(3i+1)},
\qquad h_3=0,}
\tag{6}
$$

$$
\boxed{
m_3=\frac{81i^2Q_-Q_+}
{8(i-1)(i+1)^2(i+2)(2i+1)(3i+1)(6i+1)}.}
\tag{7}
$$

These give a uniform two-column rank certificate. Indeed

$$
Q_-=(i-1)(12i+9)+8>0,\qquad
Q_+=(i-1)(12i+14)+13>0,
$$

$$
T=135i^5+468i^4+312i^3+(i-1)(28i+11)+9>0
\quad(i\ge1).
\tag{8}
$$

For $i\ge3$ all denominators are positive, so the two-row determinant on coordinates $(z_2,z_3)$ is $-h_2m_3\ne0$. In particular, removing these columns does not rely on a generic-rank assertion with an unidentified exceptional set.

## Polynomial two-coordinate quotient

In addition to (5), put

$$
\begin{aligned}
A={}&2808i^5+2088i^4+432i^3-37i^2-34i-4,\\
B={}&2700i^5+3024i^4+1107i^3+16i^2-68i-8,\\
P={}&1170288i^9+3895776i^8+3812616i^7+1558278i^6
+179022i^5\\
&-71121i^4-24678i^3-1285i^2+336i+32,\\
S={}&1020600i^9+3523824i^8+3691818i^7+1613826i^6
+201519i^5\\
&-72620i^4-25493i^3-1302i^2+340i+32,\\
K={}&9iQ_-Q_+.
\end{aligned}
\tag{9}
$$

The required quotient can be written without any new denominator:

$$
\boxed{
\mathcal R_i z=
\begin{pmatrix}
2KTz_0-KAz_2+Pz_3\\
4KTz_1+KBz_2-Sz_3
\end{pmatrix}.}
\tag{10}
$$

It annihilates both actual CD columns. A transparent way to verify this is to reduce them to the following exact basis of their span:

$$
\frac{h}{h_2}=
\begin{pmatrix}A/(2T)\\-B/(4T)\\1\\0\end{pmatrix},
\qquad
\frac{m-(m_2/h_2)h}{m_3}=
\begin{pmatrix}-P/(2KT)\\S/(4KT)\\0\\1\end{pmatrix}.
\tag{11}
$$

Substitution of (11) into (10) makes both images zero. Conversely, the first two columns of $\mathcal R_i$ have determinant

$$
\boxed{8K^2T^2>0\qquad(i\ge3).}
\tag{12}
$$

Therefore $\mathcal R_i$ has rank two and

$$
\ker\mathcal R_i=\operatorname{span}(m,h).
\tag{13}
$$

Equivalently, one may use the normalized quotient

$$
z_j-\frac{h_j}{h_2}z_2
-\frac{m_j-h_jm_2/h_2}{m_3}z_3,
\qquad j=0,1.
\tag{14}
$$

Equation (10) simply clears the two positive denominators in (14). The sign and scale of either output coordinate are immaterial for the subsequent nonvanishing test, but the displayed convention is fixed in the accompanying record.

## Composite test and record

The exact two-coordinate test on the normalized raw eight-vector is

$$
\boxed{y\longmapsto\mathcal R_i\mathcal O_i y.}
\tag{15}
$$

Its kernel is precisely the sum of the old four-column image and the two actual corrected CD images. This follows from (3)–(4), (6)–(8), and (12)–(13). Once the separate product field functional has annihilated the C² and D² second images, (15) is therefore the remaining scalar quotient in which the corrected third vector must be tested.

The [symbolic check](resonant-collision-quotient.py) reads the frozen actual interior record, specializes q and a by (1) with i still indeterminate, and verifies the displayed old quotient, both CD columns, the annihilation identity, and the two uniform rank certificates. The [exact output](resonant-collision-quotient.json) contains the complete specialized old block, both CD vectors, $\mathcal O_i$, $\mathcal R_i$, and their composite. No finite i or physical exterior matrix is used.

This note supplies the quotient and its precise domain of validity. It does not recompute the product-functional argument or the corrected CD² third vector; those are separate obligations in the resonance calculation.
