# legacy_validation.py
def validate_user_legacy(user_data):
    # Check if email is valid and age is over 18
    if "email" not in user_data or "@" not in user_data["email"]:
        return False
    if "age" not in user_data or type(user_data["age"]) != int:
        return False
    if user_data["age"] < 18:
        return False
    
    # Optional: check if username is alphanumeric
    if "username" in user_data:
        if not user_data["username"].isalnum():
            return False
            
    return True

    #CODE END
