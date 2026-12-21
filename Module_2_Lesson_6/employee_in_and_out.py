class Employee:
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("employee destroyed")
def Create_obj():
    print("creating object")
    obj = Employee()
    print("function end")
    return obj
print("Calling create_obj() function ")
obj = Create_obj()
print("program ends")