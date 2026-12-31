
def welcome(name):
    return f"Welcome to DevSecOps, {name}!"

def health_check():
    return "Application is running successfully!"

if __name__ == "__main__":
    print(welcome("Rajesh"))
    print(health_check())
