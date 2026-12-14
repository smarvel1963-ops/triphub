#!/bin/bash
# pk.sh: "id:n id:n" = use searched photo n of that place
cd /c/MarvelApps/triphub/tools; python cat_pick_set.py $(for x in "$@"; do i=${x%%:*}; echo "$i=$i:${x##*:}"; done)
