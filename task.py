
class Address:
    def __init__(self,city,state,pincode):
        self.city = city
        self.state = state
        self.pincode = pincode
        self.country = "India"

    def __str__(self):
        return f"{self.city}, {self.state} - {self.pincode}, {self.country}"

class User:
    def __init__(self,username,email,address):
        self.username = username
        self.email = email
        self.address = address

    def __str__(self):
        return f"{self.username}, {self.email}, Address: [{self.address}]"

    def get_user_details(self):
    	return {'username':self.username,"email":self.email,"address":str(self.address)}
    
class Admin(User):
    def __init__(self,username,email,address:Address,role):
        super().__init__(username,email,address)
        self.role = role
        # self.user.role = 'admin'
    def get_user_details(self):
        data = super().get_user_details()
        data['role']=self.role
        return data
        
    def __str__(self):
        return f"{self.username}, {self.role}"

class StudentManager:
    def __init__(self):
        self.users = []
    
    def add_user(self,user:User):
        self.users.append(user)

    def see_list_of_users(self):
        print([user.get_user_details() for user in self.users])

    def find_user_by_city(self,city:str):
    	print([user.get_user_details() for user in self.users if city in user.get_user_details()['address']])


address1 = Address("MRK","AP",523329)
address2 = Address("hyd","TG",520014)

user = User("repani145","siva@gmail.com",address=address1)

admin = Admin("krishna145","krishna@gmail.com",address2,'admin')

obj = StudentManager()

obj.add_user(user)
obj.add_user(admin)

# obj.see_list_of_users()

obj.find_user_by_city('MRK')