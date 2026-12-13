
class Cls_Nsr_Payroll():
    print("\nWelcome to the NSR Employee Pay  Calculator")

    def calculate_salary(self):

        try:
            hourly_rate = float(input("\nEnter hourly rate for the employee : "))
            hours_worked = float(input("Enter number of hours worked : "))

            if hourly_rate > 0 and hours_worked > 0:
                    total_salary = hourly_rate * hours_worked
                    print(f"\nEmployees Monthly  Salary  : R. {total_salary:.2f}")

            else :
                print(f"\nMessage: Hourly rate and hours worked must  be positive value: ")

        except ValueError :
           print("\nError: Please enter valid numeric values for hourly  ")

payroll = Cls_Nsr_Payroll()
payroll.calculate_salary()
