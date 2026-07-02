class College:
    college_name = "ABC College"

    @classmethod
    def change_name(cls, new_name):
        cls.college_name = new_name

print("Old College Name:", College.college_name)

new_name = input("Enter New College Name: ")
College.change_name(new_name)

print("New College Name:", College.college_name)