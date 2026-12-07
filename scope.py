# #global
# college="ABC cllg"
# def show():
#     print("welcome to".college)

# show()
# print("outside",college)



# #local
# def display():
#     x=20
#     print(x)

# display()

# count=0
# def add():
 
#  global count
#  count=count+1

#  add()
#  add()
#  print(count)

# nested fucntion
def outer():
    msg="hello"
    def inner():
        print(msg)
    inner()


outer()  
