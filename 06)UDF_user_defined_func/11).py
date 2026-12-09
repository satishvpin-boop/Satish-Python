#Function to  create and write  data into  story.txt  "Student.txt"


def create_file():
    f = open("D:/Nsr_Program/story.txt","w")
    f.write("Reading books improves knowledge.\n")
    f.write("Books are our best friends.\n")
    f.write("They help us imagine new worlds.")
    f.close()
    print("\nFile created successfully.\n")

# Function to count total number of words


def countwords():
    f=open("D:/Nsr_Program/story.txt","r")
    data = f.read() #data contains the entire text from the file as one long string
    words = data.split() # is used to  break  the string into seperate words
    print("Total number of words:",len(words))
    f.close

# Function to display words having more than 6  characters


def Longwords() :
    f = open("D:/Nsr_Program/story.txt","r")
    data = f.read()
    words = data.split()
    print("Words having  more than 6 characters:")
    for word in words:
        if len(word) > 6 :
            print(word)
    f.close()


#**************************Functions completed ******************************************


#callingthe function
create_file()


#Menu-driven program

while True :
    print("\nMENU")
    print("1.Count total  number of words")
    print("2.Display words having  more then 6  characters")
    print("3.Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1 :
        countWords ()
    elif choice == 2 :
        Longwords()
    elif choice == 3:
        print("Exiting the program.")
        break
    else :
        print("\nInvalid choice.Please try  again.")

        



