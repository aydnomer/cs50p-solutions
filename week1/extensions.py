Dosya_Adi=input("File Name:")
Dosya_Adi=Dosya_Adi.lower().strip()

if Dosya_Adi.endswith(".gif"):
    print("image/gif")
elif Dosya_Adi.endswith(".jpg") or Dosya_Adi.endswith(".jpeg"):
    print("image/jpeg")
elif Dosya_Adi.endswith(".png"):
    print("image/png")
elif Dosya_Adi.endswith(".pdf"):
    print("application/pdf")
elif Dosya_Adi.endswith(".txt"):
    print("text/plain")
elif Dosya_Adi.endswith(".zip"):
    print("application/zip")
else:
    print("application/octet-stream")