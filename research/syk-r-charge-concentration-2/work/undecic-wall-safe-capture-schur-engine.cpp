// A single Schur PLUQ both computes its candidate minor and retains its factor.
#include "undecic-pluq-schur-capture-adapter.h"
#define PLUQ PLUQ_undecic_capture_safe_st
#include "undecic-wall-schur-engine.cpp"
#undef PLUQ
