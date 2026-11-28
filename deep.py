cevap=input("What is the Answer to the Great Question of Life, the Universe, and Everything?:")
cevap=cevap.lower().strip() 


match cevap:
    case "42" | "forty-two" | "forty two":
        print("yes")
    case _:
        print("no")

