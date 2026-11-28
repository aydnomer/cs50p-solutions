selamlama=input("greetings: ")
selamlama=selamlama.lower().strip()

if selamlama.startswith("hello"):
    print("$0") 
elif selamlama.startswith("h"):
    print("$20")
else:
    print("$100")
