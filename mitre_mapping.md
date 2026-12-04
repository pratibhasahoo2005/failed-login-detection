# MITRE ATT&CK Mapping

## Project: Advanced Mini SOC – Authentication Log Analyzer

### 1. Technique
- Technique ID: T1110
- Technique Name: Brute Force
- Tactic: Credential Access

### 2. Detection Logic
The Python script counts failed login attempts from each source IP address.

If an IP address has three or more failed login attempts, the script generates a possible brute-force alert.

### 3. Investigation
The project also checks whether a successful login occurred from an IP address that had repeated failed attempts.

### 4. Security Recommendation
- Enable Multi-Factor Authentication (MFA).
- Monitor repeated authentication failures.
- Review suspicious successful logins.
- Apply account lockout policies where appropriate.

### 5. Limitation
This project identifies a suspicious authentication pattern. It does not confirm that a brute-force attack occurred.