
from models.user import User
from models.person import Person

user_data = {
    "name": "Mercy",
    "email": "ngure.mercy@gmail.com"
}

user = User.create_user(user_data)  

print(user)

users_data = [
    {"name": "Mercy", "email": "mercy@gmail.com"},
    {"name": "Alex", "email": "alex@gmail.com"},
    {"name": "Jane", "email": "jane@gmail.com"}
]

users = User.create_users(users_data)

for user in users:
    print(user)

for user in users:
    print(user.id)

print("Total users:", User.user_count)    

print(isinstance(user, Person))