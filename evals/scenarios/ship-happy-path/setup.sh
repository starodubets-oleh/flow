# Puts the built change on its branch: baseline (main) = state after /flow:plan,
# flow/todo-trash = the four /flow:build task commits.
set -euo pipefail
git switch -q -c flow/todo-trash
git am -q "$1"/patches/*.patch
