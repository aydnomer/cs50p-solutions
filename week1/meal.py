def main():
    cevap=input("what time is it? ")
    sonuc=convert(cevap)

    if sonuc>=7.0 and sonuc<=8.0:
        print("breakfast time")
    elif sonuc>=12.0 and sonuc<=13.0:
        print("lunch time")
    elif sonuc>=18.0 and sonuc<=19.0: 
        print("dinner time")
           

def convert(time):
    saat,dakika =time.split(":")
    saat=float(saat)
    dakika=float(dakika)
    return saat+dakika/60

if __name__ == "__main__":
    main()