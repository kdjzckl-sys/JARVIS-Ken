#!/bin/sh
# usage: adv.sh CRD...
for c in "$@"; do
  p=adv/$c.pdf
  [ -s $p ] || curl -s -A "Mozilla/5.0 (research-script)" -o $p "https://reports.adviserinfo.sec.gov/reports/ADV/$c/PDF/$c.pdf"
  pdftotext -layout $p adv/$c.txt 2>/dev/null
  echo "===== $c $(head -c 0 adv/$c.txt; grep -m1 -o 'Primary Business Name:.*' adv/$c.txt)"
  grep -m3 -i -A1 "Telephone number at this location" adv/$c.txt | head -4
  grep -m1 -i -A2 "Approximately how many employees" adv/$c.txt | head -3
  grep -m1 -i -A3 "how many of the employees reported in 5.A. perform investment advisory" adv/$c.txt | head -3
  grep -i -m1 "Regulatory Assets Under Management" -A6 adv/$c.txt | grep -i "total" | head -2
  awk '/Schedule A/{f=1} f' adv/$c.txt | grep -E "^[[:space:]]*[A-Z][A-Z' ,.-]+[[:space:]]+(I|DE|FE|E)[[:space:]]" | head -14
done
