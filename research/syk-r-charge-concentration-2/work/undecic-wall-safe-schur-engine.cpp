// The token alias also covers the rank source nested in the frozen Schur source.
#include "undecic-pluq-safe-adapter.h"

#define PLUQ PLUQ_undecic_safe_st
#include "undecic-wall-schur-engine.cpp"
#undef PLUQ
