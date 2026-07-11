#!/usr/bin/env python3

import requests
import re
import pydicom
print(f"pydicom version: {pydicom.__version__}")
print("version 2.0 ")
# ----------------------------------------------------------------------
# 1. Fetch the DICOM dump text from the PHP endpoint
# ----------------------------------------------------------------------
url = "https://whiteboard.partners.org/esb/_dev_/dicom/testRTBDI2.php"
url = "https://whiteboard.partners.org/esb/_dev_/dicom/testRTBDI.php"
response = requests.get(url)
if response.status_code != 200:
    raise RuntimeError(f"Failed to fetch DICOM dump: {response.status_code}")
print(f"This is Python code, not PHP.")
print(f"Fetched DICOM dump successfully")
#print(response.text)
raw_text = response.text
lines = raw_text.splitlines()
_PATIENT_GROUP_RE = re.compile(r"^\(0010,")  # matches any tag in group 0010
# ----------------------------------------------------------------------
# 2. Remove the (0010,1100) ReferencedPatientPhotoSequence block entirely
#    (header line + all nested lines + its closing delimiter)
# ----------------------------------------------------------------------
cleaned_lines = []
skipping = False
skip_indent = None

for line in lines:
    indent = len(line) - len(line.lstrip(" "))
    stripped = line.strip()

    if not skipping and stripped.startswith("(0010,1100)"):
        skipping = True
        skip_indent = indent
        continue

    if skipping:
        if stripped == "":
            continue
        if indent > skip_indent:
            continue  # still inside the sequence being removed
        if "SequenceDelimitationItem" in stripped:
            skipping = False  # this closes the sequence we're removing
            continue
        else:
            skipping = False  # back to a genuine top-level tag, stop skipping
         # --- blanket removal of any remaining Patient Information (group 0010) ---
    if  "(0010," in stripped:
        print(f"Removing line due to patient info group 0010: {line}")
        continue
    cleaned_lines.append(line)

cleaned_text = "\n".join(cleaned_lines)

print(f"Original line count: {len(lines)}")
print(f"After removing (0010,1100) block: {len(cleaned_lines)}")
print(f"Cleaned text:\n{cleaned_text}")
