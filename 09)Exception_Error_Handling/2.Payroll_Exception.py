
class cls_nsr_payroll():
    print("\nWelcome to the NSR Employee Pay Calculator")

    def calculate_salary(self):
        try:
            hourly_rate = float(input("\nEnter hourly rate for the employee (Rs): "))
            hours_worked = float(input("Enter number of hours worked: "))

            if hourly_rate > 0 and hours_worked > 0 :
                total_salary = hourly_rate * hours_worked
                print(f"\nEmployees Monthly Salary: Rs. {total_salary:.2f}")

            else :
                print("\nMessage: Hourly rate and hours worked must be provided in positive numbers")

        except ValueError:
            print("\nError: Please enter valid numeric values for hourly rate and hours worked")

payroll = cls_nsr_payroll()
payroll.calculate_salary()
