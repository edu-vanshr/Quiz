huvudstad = int(input("Vilken huvudstad har Sverige?"))
print("\n1. Oslo\n2. Stockholm\n3. Köpenhamn")

if huvudstad == 3:
    print(f"Ditt val: {huvudstad}, Fel gissat!")
elif huvudstad == 2:
        print(f"Ditt val: {huvudstad}, Rätt gissat")
elif huvudstad == 1:
        print(f"Ditt val:{huvudstad} Fel Gissat!")
else:
    print(f"Ditt val: {huvudstad}, Fel gissat")


