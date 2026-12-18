
def nsr_admission():

    try:
        courses = {
            "Etl Testing":35000,
            "Python":36000,
            "Cloud Testing":20000
            }

        name = input("\nEnter Student name:").upper()
        course = input("Enter course name: ").title()
        discount = input("Enter the discount percentage: ")

        course_fee = courses[course]
        discount_percent = int(discount)
        discount_amount = course_fee * discount_percent / 100
        final_fee = course_fee - discount_amount

        print(f"\nCourse Fee for {course}: Rs. {course_fee}")
        print(f"\nDiscount Amount: Rs.{discount_amount:.2f}")
        print(f"\nFinal fee to be paid : Rs.{final_fee:.2f}")

    except KeyError:
        print(f"\nThe enter {course} course is not exist")

        print("\nChoose the below courses")

        for c in courses:
            print(c)

    except ValueError:
        print("\nDiscount value is invalid.It Must be a number")


    finally:
        print(f"\n Dear {name}, Thank you for visiting NSR Technologies")

nsr_admission()
