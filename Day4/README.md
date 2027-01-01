# Day 4: security tools in Python

> Scan only networks that you own or have written permission to test.

## `password_validator.py`

Checks length, lowercase, uppercase, digit and special character, and lists every rule that failed. Input is hidden.

```bash
python password_validator.py
```

## `network_scanner.py`

Pings every host in a network, then checks TCP ports on the hosts that answer. Uses only the standard library.

```bash
python network_scanner.py 192.168.1.0/28
python network_scanner.py 192.168.1.10 --ports 22,80,8000-8010 --skip-ping
python network_scanner.py 192.168.1.0/24 --output online.txt
```

## `file_encryptor.py`

Encrypts files with Fernet (AES-128-CBC with HMAC-SHA256). Needs `pip install -r ../requirements.txt`.

```bash
python file_encryptor.py genkey                       # creates secret.key once
python file_encryptor.py encrypt report.pdf           # creates report.pdf.encrypted
python file_encryptor.py decrypt report.pdf.encrypted
```

- The original file is kept. Delete it yourself after you test decryption.
- Back up `secret.key`. Without it the files cannot be recovered.
- The whole file is loaded into memory, so this is not suitable for very large files.
