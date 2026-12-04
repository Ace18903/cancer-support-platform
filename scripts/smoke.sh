#!/usr/bin/env bash
# Quick check of a running API, using fake data only
B=http://127.0.0.1:8000
EMAIL=test1@example.com
PASS=fake-password-123

echo "1) register"
curl -s -w "  [%{http_code}]\n" -X POST $B/register -H "Content-Type: application/json" \
  -d "{\"email\":\"$EMAIL\",\"password\":\"$PASS\",\"adult\":true,\"consent\":true}"

echo "2) login"
TOKEN=$(curl -s -X POST $B/login -d "username=$EMAIL&password=$PASS" |
  python3 -c 'import sys,json; print(json.load(sys.stdin)["access_token"])')

echo "3) me with token"
curl -s -w "  [%{http_code}]\n" $B/me -H "Authorization: Bearer $TOKEN"

echo "4) me without token"
curl -s -w "  [%{http_code}]\n" $B/me
