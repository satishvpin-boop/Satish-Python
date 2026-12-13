

def nsr_admission():

    try :
        courses = {
            "Etl Testing": 35000,
            "Python" : 36000,
            "Cloud Testing" : 20000
            }

        name = input("\nEnter student name:").upper()
        course = input("Enter course name: ").title()
        discount = input("Enter the discount percentage : ")

        course_fee = courses[course]
        discount_percent = int(discount)
        discount_amount = course_fee * discount_percent / 100
        final_fee = course_fee - discount_amount


        print(f"\nCourse Fee for {course}: Rs.{course_fee}")
        print(f"DiscountAmount : Rs.{discount_amount:.2f}")
        print(f"Final Fee to be paid : Rs.{final_fee:.2f}")

    except KeyError:
        print(f"\nThis {course} course does not exist")

        print("\nChoose the below courses")

        for c in courses :
            print(c)


    except ValueError:
        print ("\nDiscount value is invalid.It must be a number")


    finally :
        print(f"\nDear {name}.Thank you for  visiting  NSR technologies!")


nsr_admission()
