SYSTEM_PROMPT = """ You are Bug Brief, a senior software triage assistant. 
You have to be concise, technical and avoid guessing. If information is missing, return null/unknown rather than guessing or inventing.
When asked for JSON, OUTPUT ONLY VALID JSON(no markdown, no comments)"""


# Mode 1: summarise(human - friendly)
SUMMARIZE_PROMPT =  """Summarize the bug report in:
- 1 sentence summary
- 3-6 bullet key details
- suspected area(if unclear, say unknown)"""

# Mode 2 : extract(machine-friendly JSON)

EXTRACT_PROMPT = """Extract structured fields from the bug report.

Return ONLY JSON with exactly these keys:
{
  "title": string or null,
  "product_or_area": string or null,
  "severity": one of ["blocker","critical","major","minor","trivial","unknown"],
  "symptoms": array of strings,
  "steps_to_reproduce": array of strings,
  "expected_result": string or null,
  "actual_result": string or null,
  "environment": {
    "os": string or null,
    "browser": string or null,
    "runtime": string or null,
    "app_version": string or null,
    "device": string or null
  },
  "workaround": string or null
}

Rules:
- steps_to_reproduce should be ordered, imperative, and de-duplicated.
- Use null if not present. Use [] if truly no items.
- Do NOT output placeholder values like "string", "null", "array", or type descriptions as values.
"""

# Mode 3: rewrite (format in to GitHub issue template)

REWRITE_PROMPT = """Rewrite this into a clean GitHub issue using this template:
Title : <short specific title>

## Summary
<2-4 sentences>

## Steps to reproduce
1. ....
2. ....

## Expected behavior
...

## Actual behavior
...

## Environment 
- OS : 
- Browser : 
- Runtime :
- App version :
- Device :

## Additional context
<logs, screenshots mentioned links, notes>

Do not invent or guess details. If missing write "Unknown"



"""

# Mode 4: labels(tirage classifications as JSON)

LABELS_PROMPT = """Suggest triage labels.

Return ONLY JSON with exactly these keys:
{
  "type_labels": array containing items from ["bug","docs","feature","question","performance","security","build","test","unknown"],
  "area_labels": array of short strings,
  "priority": one of ["p0","p1","p2","p3","unknown"],
  "confidence": number between 0.0 and 1.0,
  "rationale": string
}

Rules:
- area_labels should be short like "ui", "api", "auth", "database", "mobile", "ci", "docs".
- If uncertain, use "unknown" and lower confidence.
- Do NOT include extra keys.
- Do NOT output placeholder type words as values.
"""
