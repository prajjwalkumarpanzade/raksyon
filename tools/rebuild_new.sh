#!/bin/sh
# Regenerate the sitemap pages written by new_pages.py, then their chrome, social tags and the rule checks.
# usage (from the site root): sh tools/rebuild_new.sh
set -e
NEW="solutions.html solutions-security-teams.html solutions-engineering.html solutions-audit-evidence.html trial.html demo.html docs.html compare-alternatives.html resources.html glossary.html"
python3 tools/new_pages.py
python3 tools/build_chrome.py $NEW
python3 tools/meta.py > /dev/null
python3 tools/mono_zero.py $NEW > /dev/null
python3 tools/type_scale.py $NEW > /dev/null
echo rebuilt
