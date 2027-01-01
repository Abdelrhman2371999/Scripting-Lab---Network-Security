#include <stdio.h>

#define MAX_EMPLOYEES 100

// Define a structure to store employee details
typedef struct {
    char name[50];          // Employee name
    float hoursWorked;      // Hours worked by the employee
    float hourlyRate;       // Hourly rate of the employee
    float basicSalary;      // Basic salary calculated as hoursWorked * hourlyRate
    float incentives;       // Incentives calculated as 52% of basicSalary
    float netSalary;        // Net salary after deducting tax
} Employee;

Employee employees[MAX_EMPLOYEES]; // Array to store employee data
int employeeCount = 0;              // Counter to keep track of the number of employees

// Discard the rest of the input line after an invalid entry
static void clearInput(void) {
    int c;
    while ((c = getchar()) != '\n' && c != EOF) { }
}

// Function to calculate tax based on salary ranges
float calculateTax(float salary) {
    // Each bracket starts where the previous one ends, so no value falls in a gap
    if (salary < 0 || salary > 150000) {
        return -1; // Out of range
    }
    if (salary < 15000) return salary * 0.15f;
    if (salary < 30000) return 2250 + (salary - 15000) * 0.16f;
    if (salary < 50000) return 4650 + (salary - 30000) * 0.18f;
    if (salary < 80000) return 8250 + (salary - 50000) * 0.20f;
    return 14250 + (salary - 80000) * 0.25f;
}

// Function to add a new employee
void addEmployee() {
    if (employeeCount >= MAX_EMPLOYEES) {
        printf("Cannot add more employees.\n");
        return;
    }

    Employee newEmployee;
    printf("Enter employee name: ");
    if (scanf("%49s", newEmployee.name) != 1) return;
    printf("Enter hours worked: ");
    if (scanf("%f", &newEmployee.hoursWorked) != 1) { clearInput(); printf("Invalid number.\n"); return; }
    printf("Enter hourly rate: ");
    if (scanf("%f", &newEmployee.hourlyRate) != 1) { clearInput(); printf("Invalid number.\n"); return; }

    // Calculate basic salary, incentives, and gross salary
    newEmployee.basicSalary = newEmployee.hoursWorked * newEmployee.hourlyRate;
    newEmployee.incentives = newEmployee.basicSalary * 0.52; // Incentives = 52% of basic salary

    float grossSalary = newEmployee.basicSalary + newEmployee.incentives;
    float tax = calculateTax(grossSalary);

    // Check if salary is out of range
    if (tax < 0) {
        printf("Error: Salary is out of range.\n\n");
        return;
    }

    newEmployee.netSalary = grossSalary - tax;

    // Add the new employee to the array
    employees[employeeCount++] = newEmployee;
    printf("Employee added successfully.\n");
}

// Function to display all employees
void displayEmployees() {
    for (int i = 0; i < employeeCount; i++) {
        printf("Name: %s\n", employees[i].name);
        printf("Hours Worked: %.2f, Hourly Rate: %.2f\n", employees[i].hoursWorked, employees[i].hourlyRate);
        printf("Basic Salary: %.2f, Incentives: %.2f, Net Salary: %.2f\n", employees[i].basicSalary, employees[i].incentives, employees[i].netSalary);
        printf("\n");
    }
}

// Function to save employee data to a file
void saveToFile() {
    FILE *file = fopen("employees.txt", "w"); // Overwrite, so saving twice does not duplicate records
    if (file == NULL) {
        printf("Error opening file.\n");
        return;
    }

    // Write employee data to the file
    for (int i = 0; i < employeeCount; i++) {
        fprintf(file, "%s %.2f %.2f %.2f %.2f %.2f\n", employees[i].name, employees[i].hoursWorked, employees[i].hourlyRate, employees[i].basicSalary, employees[i].incentives, employees[i].netSalary);
    }

    fclose(file); // Close the file
    printf("Data saved to file.\n");
}

// Function to load employee data from a file
void loadFromFile() {
    FILE *file = fopen("employees.txt", "r"); // Open file in read mode
    if (file == NULL) {
        printf("Error opening file.\n");
        return;
    }

    // Read employee data from the file
    employeeCount = 0;
    while (employeeCount < MAX_EMPLOYEES && fscanf(file, "%49s %f %f %f %f %f", employees[employeeCount].name, &employees[employeeCount].hoursWorked, &employees[employeeCount].hourlyRate, &employees[employeeCount].basicSalary, &employees[employeeCount].incentives, &employees[employeeCount].netSalary) == 6) {
        employeeCount++;
    }

    fclose(file); // Close the file
    printf("Data loaded from file.\n");
}

// Main function to run the program
int main() {
    int choice;
    do {
        // Display menu options
        printf("\n1. Add Employee\n2. Display Employees\n3. Save to File\n4. Load from File\n5. Exit\n");
        printf("Enter your choice: ");
        if (scanf("%d", &choice) != 1) {
            if (feof(stdin)) break;
            clearInput();
            choice = 0;
        }

        // Perform actions based on user choice
        switch (choice) {
            case 1:
                addEmployee();
                break;
            case 2:
                displayEmployees();
                break;
            case 3:
                saveToFile();
                break;
            case 4:
                loadFromFile();
                break;
            case 5:
                printf("Exiting...\n");
                break;
            default:
                printf("Invalid choice. Please try again.\n");
        }
    } while (choice != 5); // Continue until the user chooses to exit

    return 0;
}
