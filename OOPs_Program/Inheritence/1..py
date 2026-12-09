
class parent_class :

    def parent_method(self) :
        print("I belong to parent class ")

class child_cls(parent_class):

    def child_method(self):
        print("I  belong to  child class")

obj_child = child_cls()

obj_child.parent_method()
obj_child.child_method()

#note : childclass inherits from parent class,so it  can use both its own methods and the parent class methods.
