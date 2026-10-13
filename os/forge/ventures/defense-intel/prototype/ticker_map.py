"""Hand-built recipient -> ticker map for the Muster tape.

Every row has: search terms sent to USAspending (recipient_search_text matches the
recipient name OR USAspending's parent-recipient name), name tokens (a recipient whose
own legal name contains one of these is a 'name' match), a reject list (names we refuse
to assign), and a source.

Basis of each matched recipient is recorded per row in data/recipients.json:
  name   = the recipient's own legal name contains a brand token (verifiable by eye)
  parent = matched only through USAspending's parent-recipient field (SAM.gov/D&B
           ownership data). NOT independently verified against the 10-K Exhibit 21.
The tape shows both totals so the reader can see how much rests on the parent field.
"""

SRC_NAME = "USAspending recipient legal name (api.usaspending.gov spending_by_category/recipient)"

# ticker: (company, search terms, name tokens, reject substrings)
MAP = {
    "LMT":  ("Lockheed Martin", ["LOCKHEED MARTIN"], ["LOCKHEED"], []),
    "RTX":  ("RTX", ["RAYTHEON", "RTX CORP", "PRATT & WHITNEY", "COLLINS AEROSPACE"],
             ["RAYTHEON", "RTX", "PRATT & WHITNEY", "COLLINS"], []),
    "NOC":  ("Northrop Grumman", ["NORTHROP GRUMMAN"], ["NORTHROP"], []),
    "GD":   ("General Dynamics", ["GENERAL DYNAMICS"], ["GENERAL DYNAMICS"], []),
    "LHX":  ("L3Harris", ["L3HARRIS", "L3 HARRIS", "HARRIS CORP"], ["L3HARRIS", "L3 TECHNOLOGIES", "HARRIS CORP"], []),
    "HII":  ("Huntington Ingalls", ["HUNTINGTON INGALLS"], ["HUNTINGTON INGALLS", "HII "], []),
    "BA":   ("Boeing", ["BOEING"], ["BOEING"], ["BELL BOEING JOINT"]),
    "LDOS": ("Leidos", ["LEIDOS"], ["LEIDOS"], []),
    "BAH":  ("Booz Allen Hamilton", ["BOOZ ALLEN"], ["BOOZ ALLEN"], []),
    "CACI": ("CACI International", ["CACI"], ["CACI"], []),
    "SAIC": ("Science Applications Intl", ["SCIENCE APPLICATIONS INTERNATIONAL"], ["SCIENCE APPLICATIONS INTERNATIONAL"], []),
    "KTOS": ("Kratos Defense", ["KRATOS"], ["KRATOS"], []),
    "AVAV": ("AeroVironment", ["AEROVIRONMENT"], ["AEROVIRONMENT"], []),
    "PLTR": ("Palantir", ["PALANTIR"], ["PALANTIR"], []),
    "TXT":  ("Textron", ["TEXTRON"], ["TEXTRON"], ["BELL BOEING JOINT"]),
    "CW":   ("Curtiss-Wright", ["CURTISS-WRIGHT", "CURTISS WRIGHT"], ["CURTISS-WRIGHT", "CURTISS WRIGHT"], []),
    "MRCY": ("Mercury Systems", ["MERCURY SYSTEMS"], ["MERCURY SYSTEMS", "MERCURY MISSION"], []),
    "BWXT": ("BWX Technologies", ["BWX TECHNOLOGIES", "BWXT"], ["BWXT", "BWX TECHNOLOGIES"], []),
    "PSN":  ("Parsons", ["PARSONS CORP", "PARSONS GOVERNMENT"], ["PARSONS"], []),
    "AXON": ("Axon Enterprise", ["AXON ENTERPRISE"], ["AXON ENTERPRISE"], []),
}

# Recipients we know are joint ventures or otherwise ambiguous: counted as unmapped, never guessed.
JV_REJECT = ["BELL BOEING JOINT"]
