#Nested if statement :  An  if statement inside  another if statement.

#Onecondition  depends on another condition .
#When you  need multi-level  decision making,then fofor nested if.

marks =int(input("\nEnter your marks :"))

if marks >= 35 :
     print("student passed")

     if marks  >= 90 :
         print("Grade: A+")

     elif marks >= 75 :
         print("Grade: A")

     elif marks >= 60 :
         print("Grade : B")

     else :
         print ("Grade : C")
else :
         print("student failed")
    
