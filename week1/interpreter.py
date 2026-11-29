ifade=input("Expression: ")
x,y,z=ifade.split()

x= float(x)
z= float(z) 

if  y== "+":
    sonuc=(x+z)
elif  y== "-":
    sonuc=(x-z)
elif  y== "*":
    sonuc=(x*z)
elif  y== "/":
    sonuc=(x/z)

print(f"{sonuc:.1f}")
