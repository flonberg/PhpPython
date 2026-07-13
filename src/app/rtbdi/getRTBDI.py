#!/usr/bin/env python3

import sys
import json
import requests
import re
import pydicom

url = "https://whiteboard.partners.org/esb/_dev_/dicom/testRTBDI2.php"

try:
    response = requests.get(url)
    if response.status_code != 200:
        raise RuntimeError(f"Failed to fetch DICOM dump: {response.status_code}")

    raw_text = response.text
    lines = raw_text.splitlines()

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
                continue
            if "SequenceDelimitationItem" in stripped:
                skipping = False
                continue
            else:
                skipping = False

        if "(0010," in stripped:
            continue

        cleaned_lines.append(line)

    cleaned_text = "\n".join(cleaned_lines)

    # ONLY thing printed to stdout — this is what PHP will json_decode()
    print(json.dumps({"success": True, "cleaned_text": cleaned_text}))

except Exception as e:
    print(json.dumps({"success": False, "error": str(e)}))
