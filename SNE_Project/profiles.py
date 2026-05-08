class ProfileManager:
    def __init__(self):
        self.users = {}

    def add_user(self, user_id, name, age, city, interests):
        self.users[user_id] = {
            "name": name,
            "age": age,
            "city": city,
            "interests": interests
        }

    def get_profile(self, user_id):
        return self.users.get(user_id, "User not found")

    def update_profile(self, user_id, key, value):
        if user_id in self.users:
            self.users[user_id][key] = value
            return True
        return False