import os
import json
import pyotp
import qrcode
from PIL import Image
import bcrypt

USERS_FILE = 'users.json'

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f)

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password, hashed):
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def generate_qr(secret):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(secret)
    qr.make(fit=True)
    img = qr.make_image(fill_color='black', back_color='white')
    img.save('totp_qr.png')
    print('QR code saved as totp_qr.png. Scan with authenticator app!')
    img.show()  # Opens image viewer

def main():
    users = load_users()
    print('=== 2FA Login System ===')
    
    while True:
        choice = input('1. Login\n2. Register\nChoice (or q to quit): ').strip()
        if choice.lower() == 'q':
            break
        
        if choice == '2':  # Register
            username = input('Username: ').strip()
            if username in users:
                print('User exists!')
                continue
            password = input('Password: ').strip()
            secret = pyotp.random_base32()
            users[username] = {
                'hashed_password': hash_password(password),
                'totp_secret': secret
            }
            save_users(users)
            print(f'User {username} registered.')
            generate_qr(f'otpauth://totp/2FA Demo:{username}?secret={secret}&issuer=2FA Demo')
        
        elif choice == '1':  # Login
            username = input('Username: ').strip()
            if username not in users:
                print('User not found!')
                continue
            password = input('Password: ').strip()
            if not verify_password(password, users[username]['hashed_password']):
                print('Invalid password!')
                continue
            totp = pyotp.TOTP(users[username]['totp_secret'])
            otp = input('Enter 6-digit OTP: ').strip()
            try:
                if totp.verify(otp):
                    print('Login successful! Welcome.')
                else:
                    print('Invalid OTP!')
            except Exception as e:
                print(f'OTP error: {e}')

if __name__ == '__main__':
    main()

