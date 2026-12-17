#! /bin/bash
if [ -z "${TEXTBELT_KEY:-}" ]; then
  echo "TEXTBELT_KEY is not set" >&2
  exit 1
fi

curl -X POST https://textbelt.com/text \
     --data-urlencode phone='' \
     --data-urlencode message='Your appointment at is confirmed. If you need to cancel or reschedule, please do so online '  \
     --data-urlencode "key=${TEXTBELT_KEY}"
