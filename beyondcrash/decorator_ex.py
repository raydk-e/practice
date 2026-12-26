# Make a decorator factory which returns a decorator that decorates functions
# with one argument. The factory should take one argument, a type, and then
# returns a decorator that makes function should check if the input is the correct type.
# If it is wrong, it should print("Bad Type") (In reality, it should raise an error,
# but error raising isn't in this tutorial). Look at the tutorial code and expected
# to see what it is if you are confused (I know I would be.) Using isinstance(object,
# type_of_object) or type(object) might help

def checktype(old_method):
    def newmethod(param: str):
        try:
            if type(param) == str:
                return True
        except TypeError:
            print("Type Error")
        old_method(param)
    return newmethod

@checktype
def returntype(param):
    return type(param)

returntype("Hello")
