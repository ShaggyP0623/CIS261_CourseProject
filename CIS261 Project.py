# Almalik El-Amin
# CIS261
# CIS261 Payroll Program 

def get_input(prompt, min_val=0, max_val=float('inf')):
    """Get and validate numeric input from user"""
    while True:
        try:
            value = float(input(prompt))
            if value < min_val or value > max_val:
                print(f"❌ Please enter a value between {min_val} and {max_val}.")
                continue
            return value
        except ValueError:
            print("❌ Invalid input. Please enter a numeric value.")

def calculate_pay(hours, rate, tax_rate):
    """Calculate gross pay, tax amount, and net pay"""
    gross_pay = hours * rate
    tax = gross_pay * (tax_rate / 100)
    net_pay = gross_pay - tax
    return gross_pay, tax, net_pay

def display_employee(name, hours, rate, gross, tax_rate, tax, net):
    """Display information for a single employee"""
    print("\n--- Employee Payroll Information ---")
    print(f"Employee Name:   {name}")
    print(f"Hours Worked:    {hours:.2f}")
    print(f"Hourly Rate:     ${rate:.2f}")
    print(f"Gross Pay:       ${gross:.2f}")
    print(f"Tax Rate:        {tax_rate:.2f}%")
    print(f"Income Tax:      ${tax:.2f}")
    print(f"Net Pay:         ${net:.2f}")
    print("------------------------------------\n")

def display_totals(emps, hours, gross, tax, net):
    """Display summary totals"""
    print("\n========== Payroll Summary Totals ==========")
    print(f"Total Employees:     {emps}")
    print(f"Total Hours Worked:  {hours:.2f}")
    print(f"Total Gross Pay:     ${gross:.2f}")
    print(f"Total Income Tax:    ${tax:.2f}")
    print(f"Total Net Pay:       ${net:.2f}")
    print("============================================")

def main():
    print("Payroll Program - Phase 1")
    print("Enter 'End' as the employee name to finish.\n")

    # Initialize accumulators for totals
    total_emps = total_hours = total_gross = total_tax = total_net = 0

    while True:
        name = input("Enter employee name (or 'End' to quit): ").strip()
        if name.lower() == "end":
            break

        # Use helper function for numeric inputs
        hours = get_input("Enter total hours worked: ", min_val=0)
        rate = get_input("Enter hourly rate: ", min_val=0)
        tax_rate = get_input("Enter income tax rate (as %): ", min_val=0, max_val=100)

        # Calculate pay
        gross, tax, net = calculate_pay(hours, rate, tax_rate)

        # Display individual employee info
        display_employee(name, hours, rate, gross, tax_rate, tax, net)

        # Update totals
        total_emps += 1
        total_hours += hours
        total_gross += gross
        total_tax += tax
        total_net += net

    # Show totals if any employees were entered
    if total_emps > 0:
        display_totals(total_emps, total_hours, total_gross, total_tax, total_net)
    else:
        print("No employee data entered.")

# Program entry point
if __name__ == "__main__":
    main()
