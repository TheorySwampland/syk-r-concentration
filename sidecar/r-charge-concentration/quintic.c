/* Integer exterior-power minors, C99. Row and column masks increase.
   The product of pivots is taken in pivot order, without permutation signs. */
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#if INT_MAX < 2147483647
#error A signed int of at least 32 bits is needed.
#endif

enum { prime = 1009, top = 15, size = 1 << top, rows = 1900, cols = 1590 };
static int n, degree[size], weight[size], indexOf[size];
static int lengths[top+1][top], basis[top+1][top][440];
static int C[size], L[size], M[size], P[size], R[size], V[size], W[size];
static int a[rows][cols];

static void require(int condition) {
    if (!condition) {
        fputs("Inconsistent minor certificate.\n", stderr);
        exit(EXIT_FAILURE);
    }
}

static int power(int x, int k) {
    int r = 1;
    for (; k; k >>= 1) {
        if (k & 1) r = r*x % prime;
        x = x*x % prime;
    }
    return r;
}

static void init_basis(void) {
    memset(lengths, 0, sizeof lengths);
    for (int u = 0; u < (1<<n); ++u) {
        int d = 0, w = 0;
        for (int i = 0; i < n; ++i) if (u & (1<<i)) { ++d; w += i; }
        w %= n;
        degree[u] = d;
        weight[u] = w;
        indexOf[u] = lengths[d][w]++;
        require(indexOf[u] < 440);
        basis[d][w][indexOf[u]] = u;
    }
}

static void form(int *f, int d, int w, int b) {
    memset(f, 0, size*sizeof *f);
    for (int j = 0; j < lengths[d][w]; ++j)
        f[basis[d][w][j]] = power(b+j, 11);
}

static int sign(int left, int right) {
    int count = 0;
    for (unsigned t = (unsigned)left; t; t &= t-1)
        count += degree[right & ((t & -t)-1)];
    return (count & 1) ? -1 : 1;
}

/* Left multiplication of f by the v-th basis vector. */
static void linear_product(int *out, int v, int *f) {
    int m = 1 << v;
    memset(out, 0, size*sizeof *out);
    for (int i = 0; i < (1<<n); ++i) if (f[i] && !(m & i))
        out[i | m] = (prime + sign(m,i)*f[i]) % prime;
}

/* Left multiplication by a homogeneous form of degree d and weight t. */
static int put(int r, int c, int j, int w, int *f, int d, int t) {
    require(0 <= j && j+d <= n && 0 <= w && w < n && 0 <= t && t < n);
    int nr = lengths[j+d][(w+t)%n];
    require(r+nr <= rows && c+lengths[j][w] <= cols);
    for (int i = 0; i < lengths[d][t]; ++i) {
        int x = basis[d][t][i];
        for (int k = 0; k < lengths[j][w]; ++k) {
            int y = basis[j][w][k];
            if (!(x & y))
                a[r+indexOf[x | y]][c+k] = (prime + sign(x,y)*f[x]) % prime;
        }
    }
    return nr;
}

/* First available nonzero pivot, columns in order. Earlier entries in all
   unused rows are already zero, so a row swap can start at column j. */
static int reduce(int m, int l, int *det) {
    int k = 0;
    *det = 1;
    for (int j = 0; j < l; ++j) {
        int p = k;
        while (p < m && !a[p][j]) ++p;
        if (p == m) continue;
        for (int h = j; h < l; ++h) {
            int z = a[k][h];
            a[k][h] = a[p][h];
            a[p][h] = z;
        }
        int pivot = a[k][j], inv = power(pivot, prime-2);
        *det = (*det)*pivot % prime;
        for (int i = k+1; i < m; ++i) if (a[i][j]) {
            int scale = a[i][j]*inv % prime;
            for (int h = j; h < l; ++h)
                a[i][h] = (a[i][h] + prime*prime - scale*a[k][h]) % prime;
        }
        ++k;
    }
    return k;
}

/* Rows for the pair (j,a), with y,z supplying two independent boundaries.
   The inputs have degrees m+1,m,m-2,m-3 and common weight w. */
static void kernel(int *rowsUsed, int *colsUsed, int m, int w) {
    int r = *rowsUsed, j = *colsUsed;
    int x = j+lengths[m+1][w], y = x+lengths[m][w], z = y+lengths[m-2][w];
    r += put(r, j, m+1, w, C, 5, 0);
    r += put(r, x, m, w, C, 5, 0);
    put(r, j, m+1, w, L, 2, 0);
    r += put(r, y, m-2, w, C, 5, 0);
    put(r, j, m+1, w, V, 1, 0);
    put(r, x, m, w, L, 2, 0);
    r += put(r, z, m-3, w, C, 5, 0);
    *rowsUsed = r;
    *colsUsed = z + lengths[m-3][w];
}

/* e = 0 for C alone, 1 or 2 for the number of auxiliary equations
   on a single input, 3 for two inputs and 4 for four inputs.
   e = 5 for the linear map on B, 6 for the pair of linear maps, and 7 for
   the two quadratic maps restricted to the kernel on B. */
static void test(int j, int d, int e, int ncols, int nullity, int residue) {
    int rank = 0, product = 1, count = 0, maxr = 0, maxc = 0;
    for (int w = 0; w < n; ++w) {
        memset(a, 0, sizeof a);
        int r = 0, c = 0, off[4] = {0};
        if (e >= 5) {
            int m = j-1, t = (w+1)%n;
            kernel(&r, &c, m, w);
            if (e == 6) {
                r += put(r, c, m, t, C, 5, 0);
                put(r, 0, m+1, w, W, 1, 1);
                put(r, c, m, t, L, 2, 0);
                c += lengths[m][t];
                r += put(r, c, m-3, t, C, 5, 0);
                c += lengths[m-3][t];
            } else if (e == 7) {
                int k = c, u = (w+2)%n;
                kernel(&r, &c, m, u);
                put(r, 0, m+1, w, M, 2, 1);
                put(r, k, m+1, u, R, 2, n-1);
                r += put(r, c, m-2, t, C, 5, 0);
                c += lengths[m-2][t];
            }
        } else {
            for (int i = 0; i < (e==4 ? 4 : e==3 ? 2 : 1); ++i) {
                int wi = (w-i+n)%n;
                off[i] = c;
                r += put(r, c, j, wi, C, 5, 0);
                c += lengths[j][wi];
            }
            if (e < 3) {
                /* The ordinary tests have zero, one or two auxiliary equations. */
                for (int h = 0; h < e; ++h) {
                    int t = (w+h)%n;
                    put(r, 0, j, w, h ? M : (d==3 ? P : L), d, h);
                    r += put(r, c, j+d-5, t, C, 5, 0);
                    c += lengths[j+d-5][t];
                }
            } else {
                /* Two or four inputs of consecutive decreasing weights. Each
                   adjacent pair contributes an equation with L and M. */
                int step = (e==4 ? 2 : 1);
                for (int i = 0; i < 2*step; i += 2) {
                    int wi = (w-i+n)%n;
                    put(r, off[i],   j, wi, L, 2, 0);
                    put(r, off[i+1], j, (wi+n-1)%n, M, 2, 1);
                    r += put(r, c, j-3, wi, C, 5, 0);
                    c += lengths[j-3][wi];
                }
                for (int i = 0; i < step; ++i) {
                    int wi = (w-i+n)%n;
                    put(r, off[i],   j, wi, V, 3, 0);
                    put(r, off[i+step], j, (wi+n-step)%n, W, 3, step);
                    r += put(r, c, j-2, wi, C, 5, 0);
                    c += lengths[j-2][wi];
                }
            }
        }
        if (r > maxr) maxr = r;
        if (c > maxc) maxc = c;
        int delta, k = reduce(r, c, &delta);
        rank += k;
        product = product*delta % prime;
        count += c;
        require(delta != 0);
    }
    printf("%2d %2d %2d %2d   %5d %5d %4d %4d  %4d x %4d\n",
           n, j, d, e, count, rank, count-rank, product, maxr, maxc);
    require(count == ncols && count-rank == nullity && product == residue);
}

int main(void) {
    for (int i = 2; i*i <= prime; ++i) require(prime % i);
    puts(" n  j  d  e    cols  rank null prod    max block");
    for (n = 13; n <= 15; n += 2) {
        init_basis();
        form(C, 5, 0, 2);
        form(L, 2, 0, 27);
        form(M, 2, 1, 41);
        form(P, 3, 0, 73);
        form(R, 2, n-1, 73);
        memset(V, 0, sizeof V);
        memset(W, 0, sizeof W);
        V[1] = W[2] = 1;
        if (n == 13) {
            test(4, 0, 0,  715,  0, 838);
            test(5, 2, 1, 1365,  1, 962);
            test(6, 2, 2, 2288, 13, 519);
            test(5, 3, 1, 1573,  1, 272);
            test(6, 1, 5, 3367, 15,  82);
            test(6, 1, 6, 4732, 15, 301);
            test(6, 1, 7, 7020, 28, 928);
        } else {
            test(5, 0, 0, 3003,   1, 685);
            test(6, 2, 1, 5460,  15, 472);
            test(7, 2, 2, 9165, 105, 628);
            test(6, 3, 1, 6370,  15, 252);
            test(7, 1, 5, 13260, 120, 228);
            linear_product(V, 0, L);
            linear_product(W, 1, L);
            test(6, 3, 3, 11830, 30, 963);
            linear_product(W, 2, L);
            test(6, 3, 4, 23660, 60, 231);
        }
    }
    return EXIT_SUCCESS;
}
