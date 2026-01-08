#!/usr/bin/env bash
# download zip of the repository at the specific commit SHA
# run this in the folder where you want the zip downloaded into
curl -L -o repo.zip "https://api.github.com/repos/salt-die/Advent-of-Code/zipball/4d24c327b68cf523c18db360bb8792cafbcddcc8"

# this should work as well to get main branch: curl -L -o repo.zip "https://api.github.com/repos/salt-die/Advent-of-Code/zipball/main"

# extract into a temporary directory
mkdir tmp-unzip
unzip -q repo.zip -d tmp-unzip

# move the 2025 folder out (the zip contains a single top-level dir; the glob matches it)
mv tmp-unzip/*/2025 ./2025

# cleanup
rm -rf tmp-unzip repo.zip

echo "Done — folder ./2025 contains the files from that commit."