# Frågesport-program

# Lista med frågor, alternativ och rätt svar
frågor = [
    {
        "fråga": "Vilken huvudstad har Norge?",
        "alternativ": ["Oslo", "Bergen", "Trondheim"],
        "rätt_svar": 1
    },
    {
        "fråga": "Vilket år började andra världskriget?",
        "alternativ": ["1914", "1945", "1939"],
        "rätt_svar": 3
    },
    {
        "fråga": "Vilket djur är känt för att kunna flyga baklänges?",
        "alternativ": ["Kolibri", "Örn", "Papegoja"],
        "rätt_svar": 1
    },
    {
        "fråga": "Hur många ben har en spindel?",
        "alternativ": ["6", "8", "10"],
        "rätt_svar": 2
    }
]

poäng = 0  # Räknar antal rätt

# Loopa igenom alla frågor
for i, fråga in enumerate(frågor, start=1):
    print(f"\nFråga {i}: {fråga['fråga']}")

    # Visa alternativen
    for j, alt in enumerate(fråga["alternativ"], start=1):
        print(f"{j}. {alt}")

    # Ta användarens val
    try:
        val = int(input("Ditt val: "))
    except ValueError:
        val = 0  # Om användaren inte skriver en siffra

    # Kontrollera svaret
    if val == fråga["rätt_svar"]:
        print("Rätt!")
        poäng += 1
    else:
        rätt_alt = fråga["alternativ"][fråga["rätt_svar"] - 1]
        print(f"Fel, rätt svar var {rätt_alt}")

# Visa slutresultat
print(f"\nDu fick {poäng} av {len(frågor)} rätt.")


