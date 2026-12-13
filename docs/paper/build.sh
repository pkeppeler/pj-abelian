#!/usr/bin/env bash
# Build docs/paper/paper.tex and paper.pdf from paper.md.
# Needs pandoc and a TeX Live with latex-recommended and latex-extra
# (Debian/Ubuntu: apt-get install pandoc texlive-latex-base texlive-latex-recommended
#  texlive-fonts-recommended texlive-latex-extra).
# The PDF is a build product: do not commit it if it exceeds 2 MB.
set -euo pipefail
cd "$(dirname "$0")"
pandoc paper.md -s --from markdown+tex_math_dollars-yaml_metadata_block \
  --metadata title="The sandpile identity switches from a pillar to a band at aspect ratio 1.3627941399" \
  -V geometry:margin=2cm -V fontsize=10pt -V colorlinks=true \
  -V header-includes='\usepackage{amsmath}\usepackage{amssymb}' \
  -o paper.tex
for i in 1 2; do pdflatex -interaction=nonstopmode -halt-on-error paper.tex >/dev/null; done
echo "built paper.tex and paper.pdf ($(du -h paper.pdf | cut -f1))"
