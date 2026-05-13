class str_reverse():
    def __init__(self):
        self.user = str(input("Enter a string: "))
        self.userstr = self.user[::-1]

reverse = str_reverse()
print("Reversed string: ", reverse.userstr)