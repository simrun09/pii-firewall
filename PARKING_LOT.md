# Parking lot

Ideas that came up mid-module. Not now. Revisit after Module 10.

- Landline numbers (area codes like 080, 0381; formats like 080-2345 6789). Parked by D-003.

- [Module 4] Overlapping findings: "rahul9876543210@gmail.com" gives an EMAIL and a
  PHONE inside it. The coat-check must handle overlaps (e.g. keep the longer one).

  - [DONE - D-004, Session 13] Overlapping findings ("rahul9876543210@gmail.com")


  - [Module 4+] Same number, different formatting gets different placeholders:
  "9876543210" and "98765 43210" become <PHONE_1> and <PHONE_2>, so the AI may think
  they're two different numbers. Fix: compare values by their digits only.
- [Module 8] A message that already contains the text "<PHONE_1>" (e.g. someone
  pasting a log) would be wrongly "restored". Rare, but worth a safety check.

  - [DONE - D-008, Session 20] Same number in different formats got different placeholders.


  - [Module 8] A mistyped real Aadhaar (wrong check digit) is NOT hidden, so 11 of 12 real
  digits leak. Idea: if "Aadhaar"/"aadhar"/"UID" appears just before a 12-digit number,
  hide it even when the check digit fails. Same idea could apply to "card" + 16 digits.
  Found during the Session 22 demo with 2345-6789-0123.