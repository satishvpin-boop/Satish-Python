#class  with  multiple objects

class cls_room() :   # class is a blueprint ,memory  is not allocated
    length = 0
    width = 0

#method to calculate area
    def area(self):
        Room_area = self.length * self.width
        print("Area =",Room_area,"sq ft")

#study room
obj_study = cls_room()
obj_study.length = 30
obj_study.width = 40
print("\nStudy Room Measurements:")
obj_study.area()

#class_room
obj_classroom = cls_room()
obj_classroom.length = 40
obj_classroom.width = 60
print("\nClass Room Measurements:")
obj_classroom.area()

#Library
obj_library =cls_room()
obj_library.length = 100
obj_library.width = 50
print("\nLibrary Room  Measurements:")
obj_library.area()

#print(id(obj_study))
#print(id(obj_classroom))
#print(id(obj_library))
