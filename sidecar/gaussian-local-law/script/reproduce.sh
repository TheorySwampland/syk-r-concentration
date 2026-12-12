#!/bin/sh
# Run one document at a time. Only tex/.aux receives the new output.
set -eu
cd "$(dirname "$0")/.."
export TZ=UTC SOURCE_DATE_EPOCH=1797033600
export TEXMFHOME="$PWD/tex/.aux/empty-home" TEXINPUTS=:
mkdir -p "$TEXMFHOME"
if [ -f tex/optional-theorem.tex ]; then
    printf '%s\n' 'Use the review tree without the optional local theorem setup.' >&2
    exit 1
fi
check_copy() {
    if command -v uv >/dev/null 2>&1; then
        uv run --no-project --offline python -B script/check.py "$@"
    else
        python3 -B script/check.py "$@"
    fi
}
compile_document() {
    if [ -n "${TEX_LOCK:-}" ]; then
        "${LOCKF:-lockf}" -k "$TEX_LOCK" "${NICE:-nice}" -n 12 "$@"
    else
        "$@"
    fi
}
if [ "$#" -gt 1 ]; then
    printf '%s\n' 'Usage: sh script/reproduce.sh [--compare]' >&2
    exit 2
fi
case "${1:-}" in
    ''|--compare) ;;
    *) printf '%s\n' 'Usage: sh script/reproduce.sh [--compare]' >&2; exit 2 ;;
esac
check_copy
for name in paper-en paper-zh significance-en significance-zh; do
    compile_document latexmk -norc -cd -xelatex -outdir=.aux -halt-on-error \
        -file-line-error -interaction=nonstopmode "tex/$name.tex"
done
check_copy --compiled "$@"
