def validate_email():
    return True


def save_user():
    print("User saved")


def register_user():
    validate_email()
    save_user()

def fetch_users():
    requests.get("https://example.com/users")


def store_user():
    database.save_user()


def calculate():
    math.sqrt(25)