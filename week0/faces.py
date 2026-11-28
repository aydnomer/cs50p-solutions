def convert(metin):
    metin=metin.replace(":)", "🙂")
    metin=metin.replace(":(", "🙁")
    return metin 

def main():
    metin=input("bir girdi yaz:")
    print(convert(metin))

main()

