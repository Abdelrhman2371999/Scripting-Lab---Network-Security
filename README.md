# Scripting Lab: Network Security

Four days of exercises that go from C basics to small network security tools in Python. Several exercises keep the first attempt next to a refactored version, so you can compare them.

| Day | Topic | Programs |
|---|---|---|
| [1](Day1/) | C basics | `calculator.c`, `calculator_refactored.c` |
| [2](Day2/) | Structs and file handling in C | `employee_management.c`, `employee_management_advanced.c` |
| [3](Day3/) | Python scripting | `list_manager.py`, `list_manager_refactored.py`, `file_search.py`, `system_tools.py` |
| [4](Day4/) | Security tools in Python | `password_validator.py`, `network_scanner.py`, `file_encryptor.py` |

## Quick start

You need GCC (or MinGW) and Python 3.9 or later.

```bash
git clone https://github.com/Abdelrhman2371999/Scripting-Lab---Network-Security.git
cd Scripting-Lab---Network-Security
pip install -r requirements.txt          # only file_encryptor.py needs this

gcc -Wall -Wextra Day1/calculator_refactored.c -o calculator && ./calculator
python Day4/network_scanner.py 192.168.1.0/28 --ports 22,80,443
python Day4/file_encryptor.py --help
```

## Legal and safe use

Scan only networks that you own or have written permission to test. The tools are for learning. For production work, use maintained tools such as Nmap, GnuPG or age.

## License

[MIT](LICENSE)

---

[Abdelrhman Hamed](https://github.com/Abdelrhman2371999) · [LinkedIn](https://www.linkedin.com/in/abdelrhmanhamed/)
