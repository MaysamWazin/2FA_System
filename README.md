# Two-Factor Authentication System (TOTP)

## Disclaimer
Educational CLI demo only. Do not use in production without security review. Uses time-based OTP (TOTP) compatible with Google Authenticator, Authy, etc.

## Setup (Windows)
1. 
   python -m venv venv
   venv\\Scripts\\activate
   pip install -r requirements.txt
   ```
2. Run: `python main.py`

## Features
- First run: Sets up user (username, password) and displays QR code secret.
- Login: Username + password + 6-digit OTP from authenticator app.
- OTP valid for 30s, auto-resync.
- Passwords hashed securely (bcrypt).

## Usage
1. Run `python main.py`.
2. Register new user or login.
3. Scan QR with authenticator app on first run.
4. Test login with valid OTP.

Stop with Ctrl + C.

