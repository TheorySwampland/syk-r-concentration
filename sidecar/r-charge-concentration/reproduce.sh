#!/bin/sh
# Portable, sequential XeLaTeX build. Preserve the four distributed PDFs.
set -eu
cd "$(dirname "$0")/tex"
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
for target in paper-en paper-zh significance-en significance-zh
do
    set -- latexmk -norc -xelatex -outdir=.aux -halt-on-error \
        -interaction=nonstopmode -file-line-error "$target.tex"
    if test -n "${TEX_LOCK:-}"
    then
        /usr/bin/lockf -k "$TEX_LOCK" /usr/bin/nice -n 12 "$@"
    else
        "$@"
    fi
done
