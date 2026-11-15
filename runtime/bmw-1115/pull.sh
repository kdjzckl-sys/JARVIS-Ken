#!/bin/sh
c=$1
[ -s adv/$c.txt ] && exit 0
curl -s -A "Mozilla/5.0 (research-script)" -o adv/$c.pdf "https://reports.adviserinfo.sec.gov/reports/ADV/$c/PDF/$c.pdf" && pdftotext -layout adv/$c.pdf adv/$c.txt 2>/dev/null
rm -f adv/$c.pdf
