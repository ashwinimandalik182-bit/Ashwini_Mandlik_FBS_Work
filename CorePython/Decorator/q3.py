def decor():
    print("hello Decorator")
    def wrapper():
        print("Hello wrapper")
    return wrapper
@decor
def login():
    print("Hello Login")
@decor
def logout():
    print("Hello Logout")
# res=decor()
# res()
login()
logout()
