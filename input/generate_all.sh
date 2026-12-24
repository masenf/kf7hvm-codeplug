#!/usr/bin/env bash

# execute all generate.sh files in subdirectories of this
# scripts directory (posix-like only)

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"

# RepeaterBook API credentials for local builds (optional)
if [ -f "$DIR/../.env" ]; then
    set -a
    . "$DIR/../.env"
    set +a
fi

if [ -n "$REPEATERBOOK" ]; then
    DZCB_REPEATERBOOK_EXPORTS="$(python "$DIR/fetch_repeaterbook.py")" || exit 1
    export DZCB_REPEATERBOOK_EXPORTS
    # dzcb ignores exports when it has a token of its own
    unset DZCB_REPEATERBOOK_TOKEN
fi

if find --version 2>/dev/null | grep "GNU findutils" > /dev/null; then
    FIND_OPTS="-executable"
else
    FIND_OPTS="-perm +111"
fi

find $DIR \
    -name "generate.sh" \
    $FIND_OPTS -print0 | \
xargs -0 -n 1 bash
