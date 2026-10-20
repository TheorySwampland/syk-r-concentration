// Preserve the frozen undecic rank implementation while replacing its PLUQ entry.
#include "undecic-pluq-safe-adapter.h"

#define PLUQ PLUQ_undecic_safe_st
#include "undecic-wall-rank-engine.cpp"
#undef PLUQ
