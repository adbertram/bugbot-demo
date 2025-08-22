def calculate_average(numbers):
    # Bug 1: Division by zero not handled
    total = sum(numbers)
    return total / len(numbers)

def process_user_data(user_id):
    # Bug 2: SQL injection vulnerability
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return query

def parse_json_data(data):
    # Bug 3: No error handling
    import json
    return json.loads(data)

def check_password(password):
    # Bug 4: Weak password validation
    if len(password) > 3:
        return True
    return False

# Bug 5: Unused variable
unused_variable = "This is never used"

def main():
    # Bug 6: Potential null reference
    data = None
    print(data.upper())

if __name__ == "__main__":
    main()
