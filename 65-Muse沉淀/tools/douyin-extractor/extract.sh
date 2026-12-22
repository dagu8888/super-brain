#!/bin/bash
# No-login Douyin extractor wrapper. Usage: extract.sh <link|url|aweme_id> [--json] [--no-transcribe]
cd "$(dirname "$0")" || exit 1
exec ./venv/bin/python extract.py "$@"
