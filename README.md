# bilingual-scam-email-scanner
A python-based scanner that detects potential scam and phishing emails in Korean and English.

## Features

- Detects phishing-related keywords both in English and Korean
- Detects URLs within emails
- Calculates a phishing risk score
- Classifies emails into Low, Medium, or High Risk
- Supports scanning multiple email samples

## Technologies
- Python 3
- Regular Expressions (`re`)
- File Handling

  ## Example Output

  ```text
  ===== SECURITY REPORT (sample_email/phishing_eng.txt) =====
  
  1. Found Suspicious English keyword: 'verify your account'
  2. Found Suspicious English keyword: 'account suspended'
  3. Found 1 URL(s): https://secure-account-verification.xyz

  ----------------------------------------------------------
  Risk Score: 35
  Rish Level: Medium Risk
