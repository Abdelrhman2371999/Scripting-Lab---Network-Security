# Day 2: structs and file handling in C

Employee payroll with tax brackets. The brackets are exercise values, not real tax rules.

| File | What it does |
|---|---|
| `employee_management.c` | One employee at a time, appended to `file3.txt` |
| `employee_management_advanced.c` | Up to 100 employees, with a menu and save/load to `employees.txt` |

```bash
gcc -Wall -Wextra employee_management.c -o emp_basic
gcc -Wall -Wextra employee_management_advanced.c -o emp_advanced
./emp_advanced
```

Names are read as a single word, without spaces.
