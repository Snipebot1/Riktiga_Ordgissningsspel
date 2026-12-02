
import random  # Importerar random så att programmet kan välja ett slumpmässigt ord.

# En lista med alla ord som programmet kan välja mellan.
ordlista = [
    "tillkortakommande", "oöverskådlighet", "mångfacetterad", "oförsonlighet", "kontemplation",
    "ambivalens", "obestridlighet", "förnumstighet", "vedergällning", "ogenomtränglighet",
    "förbehållsamhet", "förgänglighet", "oförvitlighet", "inkonsekvens", "prokrastinering",
    "disproportionerlig", "epistemologi", "ontologi", "hermeneutik", "fenomenologi",
    "dialektik", "existentialism", "metafysik", "kausalitet", "determinism",
    "subjektivitet", "objektivitet", "intersektionalitet", "kontradiktion", "dekonstruktion",
    "abstraktionsförmåga", "generalisering", "fragmentering", "individualisering", "institutionalisering",
    "rationalisering", "konceptualisering", "oundgänglighet", "oförklarlighet", "självförhärligande",
    "samvetsbetänkligheter", "förutsättningslöshet", "oefterhärmlighet", "föränderlighet", "ovedersäglig",
    "beskaffenhet", "omständlighet", "tillspetsning", "vederhäftighet", "klandervärdhet",
    "ogenomförbarhet", "eftertrycklighet", "skenhelighet", "undfallenhet", "förhärdelse",
    "prejudicerande", "inkommensurabel", "transcendental", "immanent", "empirisk",
    "hypotetisk", "paradigmskifte", "konceptuell", "deduktion", "induktion",
    "inferens", "analogi", "premiss", "postulat", "axiomatik",
    "teleologisk", "antropocentrism", "eurocentrism", "heterogenitet", "homogenisering",
    "diskrepans", "kontingens", "implikation", "konnotation", "denotation",
    "polysemi", "etymologi", "morfologi", "syntaktisk", "semantik",
    "retorik", "allegori", "parafrasering", "obsolet", "inkommensurabilitet",
    "självmotsägelsefullhet", "ofrånkomlighet", "mångtydighet", "förutsägbarhet", "oeftergivlighet",
    "förkastlighet", "tvetydighet", "vidlyftighet", "omvälvning"
]

# En lista med alla bokstäver som användaren får gissa.
bokstäver = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
    'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
    'u', 'v', 'w', 'x', 'y', 'z',
    'å', 'ä', 'ö', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
    'U', 'V', 'W', 'X', 'Y', 'Z',
    'Å', 'Ä', 'Ö'
]

ord = random.choice(ordlista)  # Väljer ett slumpmässigt ord från ordlistan.

felgissningar = []  # Sparar alla bokstäver som användaren har gissat fel.
gissade_bokstäver = []  # Sparar alla bokstäver som användaren har gissat.
gissning_försök = 10  # Bestämmer att användaren börjar med 10 försök.

print("Du ska gissa ett ord, bokstav för bokstav, på 9 bokstäver") #skriver ut "Du ska gissa ett ord, bokstav för bokstav, på 9 bokstäver"

# Loopen fortsätter så länge användaren har mer än 0 försök kvar.
while gissning_försök > 0:

    gissning = input("Ange en gissning ").lower()  # Ber användaren skriva en bokstav och gör om den till liten bokstav.

    # Kontrollerar om användaren redan har gissat samma bokstav.
    if gissning in gissade_bokstäver:
        print("Du har redan gissat den bokstaven!")
        continue  # Börjar om loopen utan att använda ett försök.

    gissade_bokstäver.append(gissning)  # Lägger till den nya gissningen i listan.

    # Kontrollerar om den gissade bokstaven finns i det hemliga ordet.
    if gissning in ord:
        print("Rätt bokstav!") #skriver ut "Rätt bokstav!"
        print(f"Du har {gissning_försök} gissningar kvar.") #skriver ut "Du har och sen hur många gissningar du har kvar"

    # Kontrollerar om användaren har skrivit något som inte är en bokstav.
    elif gissning not in bokstäver:
        print("Ogiltig gissning") # skriver ut "ogiltigt gissning"
        print(f"Du har {gissning_försök} gissningar kvar.") #skriver ut hur många gissningar du har kvar

    # Om bokstaven är giltig men inte finns i ordet räknas det som en felgissning.
    else:
        gissning_försök = gissning_försök - 1  # Tar bort ett försök.
        print(f"Du har {gissning_försök} gissningar kvar.") #skriver ut hur många gissningar du har kvar
        felgissningar.append(gissning)  # Sparar bokstaven i listan med felgissningar.

    # Skriver ut alla bokstäver som användaren har gissat fel.
    print("Felgissningar:", end=" ")
    print(", ".join(felgissningar))  # Skriver ut bokstäverna separerade med kommatecken.

    print("Ordet:", end=" ") #skriver ut "ordet:"

    # Går igenom varje bokstav i det hemliga ordet.
    for bokstav in ord:

        # Kontrollerar om bokstaven redan har gissats.
        if bokstav in gissade_bokstäver:
            print(bokstav, end=" ")  # Visar bokstaven om den har gissats rätt.

        else:
            print("*", end=" ")  # Visar en stjärna om bokstaven inte har gissats.

    print("\n")  # Gör en tom rad för att göra utskriften tydligare.


# Kontrollerar om alla bokstäver i ordet har blivit gissade.
if all(bokstav in gissade_bokstäver for bokstav in ord):
    print("\nGrattis! Du gissade rätt ord:", ord) #skriver ut "Grattis! Du gissade rätt ord:"


# Kontrollerar om användaren har slut på försök.
if gissning_försök == 0:
    print("\nDu förlorade! Ordet var:", ord) #skriver ut "Du förlorade!, Order var:"
















