/* ffpack/ffpack_pluq.inl
 * Copyright (C) 2012 Clement Pernet
 *
 * Written by Clement Pernet <Clement.Pernet@imag.fr>
 *
 *
 * ========LICENCE========
 * This file is part of the library FFLAS-FFPACK.
 *
 * FFLAS-FFPACK is free software: you can redistribute it and/or modify
 * it under the terms of the  GNU Lesser General Public
 * License as published by the Free Software Foundation; either
 * version 2.1 of the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 * Lesser General Public License for more details.
 *
 * You should have received a copy of the GNU Lesser General Public
 * License along with this library; if not, write to the Free Software
 * Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301  USA
 * ========LICENCE========
 *.
 */

// Local derivation: unique recursive entry and overlap-safe matrix S/T moves.
// Compiled FFLAS arithmetic, basecase, and permutation-index algebra are retained.
#ifndef NONIC_PLUQ_SAFE_ST_INL
#define NONIC_PLUQ_SAFE_ST_INL

namespace nonic_safe_st {
constexpr uint64_t array_byte_cap = uint64_t(3) << 30;
struct Statistics {
    uint64_t entered_calls = 0, completed_calls = 0, basecase_calls = 0;
    uint64_t safe_s_calls = 0, safe_t_calls = 0;
    uint64_t s_assigned_entries = 0, t_assigned_entries = 0;
    size_t depth = 0, maximum_depth = 0;
};
inline Statistics statistics;
struct CallScope {
    CallScope() {
        ++statistics.entered_calls;
        ++statistics.depth;
        statistics.maximum_depth = std::max(statistics.maximum_depth, statistics.depth);
    }
    ~CallScope() { --statistics.depth; ++statistics.completed_calls; }
};

template<class Element>
size_t temporary_cells(size_t rows, size_t columns) {
    if (rows && columns > std::numeric_limits<size_t>::max() / rows / sizeof(Element))
        throw std::runtime_error("safe S/T temporary size overflow");
    const size_t count = rows * columns;
    if (uint64_t(count) * sizeof(Element) > array_byte_cap)
        throw std::runtime_error("safe S/T temporary exceeds the private 3-GiB cap");
    return count;
}

template<class Field>
void matrix_apply_s(const Field& F, typename Field::Element_ptr A, size_t lda,
                    size_t width, size_t split, size_t r1, size_t r2,
                    size_t r3, size_t r4) {
    ++statistics.safe_s_calls;
    if (r1 + r2 > split || width > lda)
        throw std::runtime_error("invalid safe S block dimensions");
    const size_t gap = split - r1 - r2, moved = r3 + r4;
    if (!gap || !moved || !width) return;
    std::vector<typename Field::Element> saved(temporary_cells<typename Field::Element>(gap, width));
    for (size_t i = 0; i < gap; ++i)
        for (size_t j = 0; j < width; ++j)
            F.assign(saved[i * width + j], A[(r1 + r2 + i) * lda + j]);
    // Destination rows precede source rows by gap; forward row order preserves overlap.
    for (size_t i = 0; i < moved; ++i)
        for (size_t j = 0; j < width; ++j)
            F.assign(A[(r1 + r2 + i) * lda + j], A[(split + i) * lda + j]);
    for (size_t i = 0; i < gap; ++i)
        for (size_t j = 0; j < width; ++j)
            F.assign(A[(r1 + r2 + moved + i) * lda + j], saved[i * width + j]);
    statistics.s_assigned_entries += uint64_t(2 * gap + moved) * width;
}

template<class Field>
void matrix_apply_t(const Field& F, typename Field::Element_ptr A, size_t lda,
                    size_t width, size_t split, size_t r1, size_t r2,
                    size_t r3, size_t r4) {
    ++statistics.safe_t_calls;
    if (r1 + r3 > split || split + r2 + r4 > lda)
        throw std::runtime_error("invalid safe T block dimensions");
    const size_t saved_width = split - r1;
    if (!saved_width || !width) return;
    std::vector<typename Field::Element> saved(temporary_cells<typename Field::Element>(1, saved_width));
    for (size_t i = 0; i < width; ++i) {
        auto* row = A + i * lda;
        for (size_t j = 0; j < saved_width; ++j) F.assign(saved[j], row[r1 + j]);
        // Each potentially overlapping move has destination <= source; copy forward.
        for (size_t j = 0; j < r2; ++j) F.assign(row[r1 + j], row[split + j]);
        for (size_t j = 0; j < r3; ++j) F.assign(row[r1 + r2 + j], saved[j]);
        for (size_t j = 0; j < r4; ++j)
            F.assign(row[r1 + r2 + r3 + j], row[split + r2 + j]);
        for (size_t j = 0; j < saved_width - r3; ++j)
            F.assign(row[r1 + r2 + r3 + r4 + j], saved[r3 + j]);
    }
    statistics.t_assigned_entries += uint64_t(2 * saved_width + r2 + r4) * width;
}
} // namespace nonic_safe_st

namespace FFPACK {
    template<class Field>
    inline size_t
    _PLUQ_nonic_safe_st (const Field& Fi, const FFLAS::FFLAS_DIAG Diag,
           const size_t M, const size_t N,
           typename Field::Element_ptr A, const size_t lda, size_t*P, size_t *Q,
           size_t BCThreshold)
    {
        nonic_safe_st::CallScope safe_call_scope;
        for (size_t i=0; i<M; ++i) P[i] = i;
        for (size_t i=0; i<N; ++i) Q[i] = i;
        if (std::min (M,N) == 0) return 0;
        if (std::max (M,N) == 1) return (Fi.isZero(*A))? 0 : 1;
#ifdef NOBASECASE
        if (M == 1){
            size_t piv = 0;
            while ((piv < N) && Fi.isZero (A[piv])) piv++;
            if (piv == N)
                return 0;
            if (piv){
                Q[0] = piv;
                Fi.assign (*A, A[piv]);
                Fi.assign (A[piv], Fi.zero);
            }
            if (Diag== FFLAS::FflasUnit){
                typename Field::Element invpivot;
                Fi.inv(invpivot, *A);
                // for (size_t i=piv+1; i<N; ++i)
                // Fi.mulin (A[i], invpivot);
                FFLAS::fscalin(Fi,N-piv-1,invpivot,A+piv+1,1);
            }
            return 1;
        }
        if (N == 1){
            size_t piv = 0;
            while ((piv < M) && Fi.isZero (A[piv*lda])) piv++;
            if (piv == M)
                return 0;
            if (piv){
                P[0] = piv;
                Fi.assign (*A, *(A+piv*lda));
                Fi.assign (*(A+piv*lda), Fi.zero);
            }
            if (Diag== FFLAS::FflasNonUnit){
                typename Field::Element invpivot;
                Fi.inv(invpivot, *A);
                // for (size_t i=piv+1; i<M; ++i)
                // Fi.mulin (*(A+i*lda), invpivot);
                FFLAS::fscalin(Fi,M-piv-1,invpivot,A+(piv+1)*lda,lda);
            }
            return 1;
        }
#else
        if (std::min(M,N) < BCThreshold){
            ++nonic_safe_st::statistics.basecase_calls;
#  ifdef CROUT
            return PLUQ_basecaseCrout(Fi,Diag,M,N,A,lda,P,Q);
#  elif defined BCV2
            return PLUQ_basecaseV2(Fi,Diag,M,N,A,lda,P,Q);
#  elif defined BCV3
            return PLUQ_basecaseV3(Fi,Diag,M,N,A,lda,P,Q);
#  else
            return PLUQ_basecase(Fi,Diag,M,N,A,lda,P,Q);
#  endif
        }
#endif

        FFLAS::FFLAS_DIAG OppDiag = (Diag == FFLAS::FflasUnit)? FFLAS::FflasNonUnit : FFLAS::FflasUnit;
        size_t M2 = M >> 1;
        size_t N2 = N >> 1;
        size_t * P1 = FFLAS::fflas_new<size_t >(M2);
        size_t * Q1 = FFLAS::fflas_new<size_t >(N2);
        size_t R1,R2,R3,R4;

        // A1 = P1 [ L1 ] [ U1 V1 ] Q1
        //         [ M1 ]
        R1 = _PLUQ_nonic_safe_st (Fi, Diag, M2, N2, A, lda, P1, Q1, BCThreshold);
        typename Field::Element_ptr A2 = A + N2;
        typename Field::Element_ptr A3 = A + M2*lda;
        typename Field::Element_ptr A4 = A3 + N2;
        typename Field::Element_ptr F = A2 + R1*lda;
        typename Field::Element_ptr G = A3 + R1;
        // [ B1 ] <- P1^T A2
        // [ B2 ]
#ifdef MONOTONIC_APPLYP
        MonotonicApplyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, N-N2, size_t(0), M2, A2, lda, P1, R1);
        MonotonicApplyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, M-M2, size_t(0), N2, A3, lda, Q1, R1);
#else
        applyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, N-N2, size_t(0), M2, A2, lda, P1);
        // [ C1 C2 ] <- A3 Q1^T
        applyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, M-M2, size_t(0), N2, A3, lda, Q1);
#endif
        // D <- L1^-1 B1
        ftrsm (Fi, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans, OppDiag, R1, N-N2, Fi.one, A, lda, A2, lda);
        // E <- C1 U1^-1
        ftrsm (Fi, FFLAS::FflasRight, FFLAS::FflasUpper, FFLAS::FflasNoTrans, Diag, M-M2, R1, Fi.one, A, lda, A3, lda);
        // F <- B2 - M1 D
        fgemm (Fi, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans, M2-R1, N-N2, R1, Fi.mOne, A + R1*lda, lda, A2, lda, Fi.one, A2+R1*lda, lda);
        // G <- C2 - E V1
        fgemm (Fi, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans, M-M2, N2-R1, R1, Fi.mOne, A3, lda, A+R1, lda, Fi.one, A3+R1, lda);
        // H <- A4 - ED
        fgemm (Fi, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans, M-M2, N-N2, R1, Fi.mOne, A3, lda, A2, lda, Fi.one, A4, lda);
        // F = P2 [ L2 ] [ U2 V2 ] Q2
        //        [ M2 ]
        size_t * P2 = FFLAS::fflas_new<size_t >(M2-R1);
        size_t * Q2 = FFLAS::fflas_new<size_t >(N-N2);
        R2 = _PLUQ_nonic_safe_st (Fi, Diag, M2-R1, N-N2, F, lda, P2, Q2, BCThreshold);
        // G = P3 [ L3 ] [ U3 V3 ] Q3
        //        [ M3 ]
        size_t * P3 = FFLAS::fflas_new<size_t >(M-M2);
        size_t * Q3 = FFLAS::fflas_new<size_t >(N2-R1);
        R3 = _PLUQ_nonic_safe_st (Fi, Diag, M-M2, N2-R1, G, lda, P3, Q3, BCThreshold);
        // [ H1 H2 ] <- P3^T H Q2^T
        // [ H3 H4 ]
#ifdef MONOTONIC_APPLYP
        MonotonicApplyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, M-M2, size_t(0), N-N2, A4, lda, Q2, R2);
        MonotonicApplyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, N-N2, size_t(0), M-M2, A4, lda, P3, R3);
#else
        applyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, M-M2, size_t(0), N-N2, A4, lda, Q2);
        applyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, N-N2, size_t(0), M-M2, A4, lda, P3);
#endif
        // [ E1 ] <- P3^T E
        // [ E2 ]
#ifdef MONOTONIC_APPLYP
        MonotonicApplyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, R1, size_t(0), M-M2, A3, lda, P3, R3);
#else
        applyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, R1, size_t(0), M-M2, A3, lda, P3);
#endif
        // [ M11 ] <- P2^T M1
        // [ M12 ]
#ifdef MONOTONIC_APPLYP
        MonotonicApplyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, R1, size_t(0), M2-R1, A+R1*lda, lda, P2, R2);
        // [ D1 D2 ] <- D Q2^T
        MonotonicApplyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, R1, size_t(0), N-N2, A2, lda, Q2, R2);
        // [ V1 V2 ] <- V1 Q3^T
        MonotonicApplyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, R1, size_t(0), N2-R1, A+R1, lda, Q3, R3);
#else
        applyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, R1, size_t(0), M2-R1, A+R1*lda, lda, P2);
        // [ D1 D2 ] <- D Q2^T
        applyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, R1, size_t(0), N-N2, A2, lda, Q2);
        // [ V1 V2 ] <- V1 Q3^T
        applyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, R1, size_t(0), N2-R1, A+R1, lda, Q3);
#endif
        // I <- H U2^-1
        // K <- H3 U2^-1
        ftrsm (Fi, FFLAS::FflasRight, FFLAS::FflasUpper, FFLAS::FflasNoTrans, Diag, M-M2, R2, Fi.one, F, lda, A4, lda);
        // J <- L3^-1 I (in a temp)
        typename Field::Element_ptr temp = FFLAS::fflas_new (Fi, R3, R2);
        FFLAS::fassign (Fi, R3, R2, A4 , lda, temp , R2);
        ftrsm (Fi, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans, OppDiag, R3, R2, Fi.one, G, lda, temp, R2);
        // N <- L3^-1 H2
        ftrsm (Fi, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans, OppDiag, R3, N-N2-R2, Fi.one, G, lda, A4+R2, lda);
        // O <- N - J V2
        fgemm (Fi, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans, R3, N-N2-R2, R2, Fi.mOne, temp, R2, F+R2, lda, Fi.one, A4+R2, lda);
        FFLAS::fflas_delete (temp);
        // R <- H4 - K V2 - M3 O
        typename Field::Element_ptr R = A4 + R2 + R3*lda;
        fgemm (Fi, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans, M-M2-R3, N-N2-R2, R2, Fi.mOne, A4+R3*lda, lda, F+R2, lda, Fi.one, R, lda);
        fgemm (Fi, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans, M-M2-R3, N-N2-R2, R3, Fi.mOne, G+R3*lda, lda, A4+R2, lda, Fi.one, R, lda);
        // H4 = P4 [ L4 ] [ U4 V4 ] Q4
        //         [ M4 ]
        size_t * P4 = FFLAS::fflas_new<size_t >(M-M2-R3);
        size_t * Q4 = FFLAS::fflas_new<size_t >(N-N2-R2);
        R4 = _PLUQ_nonic_safe_st (Fi, Diag, M-M2-R3, N-N2-R2, R, lda, P4, Q4, BCThreshold);
        // [ E21 M31 0 K1 ] <- P4^T [ E2 M3 0 K ]
        // [ E22 M32 0 K2 ]
#ifdef MONOTONIC_APPLYP
        MonotonicApplyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, N2+R2, size_t(0), M-M2-R3, A3+R3*lda, lda, P4, R4);
        // [ D21 D22 ]     [ D2 ]
        // [ V21 V22 ]  <- [ V2 ] Q4^T
        // [  0   0  ]     [  0 ]
        // [ O1   O2 ]     [  O ]
        MonotonicApplyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, M2+R3, size_t(0), N-N2-R2, A2+R2, lda, Q4, R4);
#else
        applyP (Fi, FFLAS::FflasLeft, FFLAS::FflasNoTrans, N2+R2, size_t(0), M-M2-R3, A3+R3*lda, lda, P4);
        // [ D21 D22 ]     [ D2 ]
        // [ V21 V22 ]  <- [ V2 ] Q4^T
        // [  0   0  ]     [  0 ]
        // [ O1   O2 ]     [  O ]
        applyP (Fi, FFLAS::FflasRight, FFLAS::FflasTrans, M2+R3, size_t(0), N-N2-R2, A2+R2, lda, Q4);
#endif
        // P <- Diag (P1 [ I_R1    ] , P3 [ I_R3    ])
        //               [      P2 ]      [      P4 ]
        size_t* MathP = FFLAS::fflas_new<size_t>(M);
        composePermutationsLLM (MathP, P1, P2, R1, M2);
        composePermutationsLLM (MathP+M2, P3, P4, R3, M-M2);
        FFLAS::fflas_delete( P1);
        FFLAS::fflas_delete( P2);
        FFLAS::fflas_delete( P3);
        FFLAS::fflas_delete( P4);
        for (size_t i=M2; i<M; ++i)
            MathP[i] += M2;
        if (R1+R2 < M2){
            // P <- P S
            PermApplyS (MathP, 1,1,M2, R1, R2, R3, R4);
            // A <-  S^T A
            nonic_safe_st::matrix_apply_s (Fi, A, lda, N, M2, R1, R2, R3, R4);
        }
        MathPerm2LAPACKPerm (P, MathP, M);
        FFLAS::fflas_delete( MathP);

        // Q<- Diag ( [ I_R1    ] Q1,  [ I_R2    ] Q2 )
        //            [      Q3 ]      [      P4 ]
        size_t * MathQ = FFLAS::fflas_new<size_t >(N);
        composePermutationsLLM (MathQ, Q1, Q3, R1, N2);
        composePermutationsLLM (MathQ+N2, Q2, Q4, R2, N-N2);
        FFLAS::fflas_delete( Q1);
        FFLAS::fflas_delete( Q2);
        FFLAS::fflas_delete( Q3);
        FFLAS::fflas_delete( Q4);
        for (size_t i=N2; i<N; ++i)
            MathQ[i] += N2;

        if (R1 < N2){
            // Q <- T Q
            PermApplyT (MathQ, 1,1,N2, R1, R2, R3, R4);
            // A <-   A T^T
            nonic_safe_st::matrix_apply_t (Fi, A, lda, M, N2, R1, R2, R3, R4);
        }
        MathPerm2LAPACKPerm (Q, MathQ, N);
        FFLAS::fflas_delete( MathQ);

        return R1+R2+R3+R4;
    }

} // namespace FFPACK
#endif
