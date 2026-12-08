len(str(12345))

print(type("Hello"))
print(type(12345))
print(type(True))
print(type(3.14))

str()
int()
float()
bool()

name_of_user = input("Enter your name: ")
length_of_name = len(name_of_user)

print(type("Number of letters in your name: ")) #str
print(type(length_of_name)) #int
print("Number of letters in your name: " + str(length_of_name))

#Alternate method
print("Number of letters in your name: " + str(len(input("Enter your name: "))))