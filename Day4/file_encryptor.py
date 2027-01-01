#!/usr/bin/env python3
"""Encrypt and decrypt files with Fernet (AES-128-CBC with HMAC-SHA256).

Examples:
    python file_encryptor.py genkey
    python file_encryptor.py encrypt report.pdf
    python file_encryptor.py decrypt report.pdf.encrypted

Keep the key file safe. Without it, encrypted files cannot be recovered.
"""

import argparse
import os
import sys
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

SUFFIX = ".encrypted"


def generate_key(key_path: Path) -> None:
    """Create a new key. Never overwrites a key, because old files need it."""
    descriptor = os.open(key_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "wb") as file:
        file.write(Fernet.generate_key())


def write_new(path: Path, data: bytes) -> None:
    """Write data to a file that must not exist yet."""
    with open(path, "xb") as file:
        file.write(data)


def encrypt_file(key_path: Path, source: Path) -> Path:
    """Write <source>.encrypted and keep the original file."""
    target = source.with_name(source.name + SUFFIX)
    write_new(target, Fernet(key_path.read_bytes()).encrypt(source.read_bytes()))
    return target


def decrypt_file(key_path: Path, source: Path) -> Path:
    """Restore the original name, or add .decrypted if that file still exists."""
    name = source.name.removesuffix(SUFFIX)
    target = source.with_name(name)
    if target.exists():
        target = source.with_name(name + ".decrypted")
    write_new(target, Fernet(key_path.read_bytes()).decrypt(source.read_bytes()))
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description="Encrypt and decrypt files.")
    parser.add_argument("action", choices=["genkey", "encrypt", "decrypt"])
    parser.add_argument("file", nargs="?", type=Path)
    parser.add_argument("--key", type=Path, default=Path("secret.key"))
    args = parser.parse_args()

    if args.action != "genkey" and args.file is None:
        parser.error(f"{args.action} needs a file")

    try:
        if args.action == "genkey":
            generate_key(args.key)
            print(f"Key saved to {args.key}. Back it up and never commit it.")
        elif args.action == "encrypt":
            print(f"Created {encrypt_file(args.key, args.file)}")
        else:
            print(f"Created {decrypt_file(args.key, args.file)}")
    except FileExistsError as error:
        print(f"Error: {error.filename} already exists.", file=sys.stderr)
    except FileNotFoundError as error:
        print(f"Error: {error.filename} was not found.", file=sys.stderr)
    except InvalidToken:
        print("Error: wrong key, or the file was changed.", file=sys.stderr)
    except ValueError:
        print(f"Error: {args.key} is not a valid key.", file=sys.stderr)
    else:
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
