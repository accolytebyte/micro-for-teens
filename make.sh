#!/bin/bash
# Rebuild everything and run all checks. Usage: ./make.sh [--render]
set -e
cd "$(dirname "$0")"
python3 diagrams/make_all.py
python3 checks/check_numbers.py | tail -1
python3 checks/check_text.py | tail -1
python3 build/build.py
if [ "$1" == "--render" ]; then checks/render.sh; fi
