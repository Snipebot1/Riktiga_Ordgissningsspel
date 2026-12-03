

import random # Importerar random så att programmet kan välja slumpmässiga ord.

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

spela_igen = "ja" # Skapar en variabel som bestämmer om spelet ska spelas igen.


ja_nej_lista=["ja", "nej"]  # Skapar en lista med de två tillåtna svaren när användaren får frågan om att spela igen.

 
# Upprepar spelet så länge användaren svarar "ja".
while spela_igen == "ja":

    ord = random.choice(ordlista)  # Väljer ett slumpmässigt ord från ordlistan.

    felgissningar = []  # Skapar en tom lista som sparar alla felaktiga gissningar.
    gissade_bokstäver = [] # Skapar en tom lista som sparar alla bokstäver som användaren har gissat.
    gissning_försök = 10 # Bestämmer att användaren börjar med 10 gissningsförsök.


    print("Du ska gissa ett ord, bokstav för bokstav, på 9 bokstäver") # Skriver ut instruktionerna för spelet.

    # Loopen fortsätter så länge användaren har mer än 0 försök kvar.
    while gissning_försök > 0: # Ber användaren skriva en bokstav och gör om den till liten bokstav.


        gissning = input("\nAnge en gissning: ").lower()

        # Kontrollerar om användaren redan har gissat samma bokstav.
        if gissning in gissade_bokstäver:
            print("Du har redan gissat den bokstaven!") # skriver att bokstaven redan har gissats.
            continue #Börjar om loopen utan att gå vidare till resten av koden.

        gissade_bokstäver.append(gissning)  # Lägger till den nya gissningen i listan med gissade bokstäver.


        # Kontrollerar om den gissade bokstaven finns i det hemliga ordet.
        if gissning in ord:
            print("Rätt bokstav!") #skriver att användaren har gissat rätt.
            print(f"Du har nu {gissning_försök} st. gissningar kvar.") # Visar hur många försök användaren har kvar.

        # Kontrollerar om användaren har skrivit något som inte är en bokstav.
        elif gissning not in bokstäver:
            print("Ogiltig gissning")  #skriver att användaren har skrivit en ogiltig gissning.
            print(f"Du har nu {gissning_försök} st. gissningar kvar.") #skriver hur många försök användaren har kvar
            gissade_bokstäver.remove(gissning) # Tar bort den ogiltiga gissningen från listan.

        # Om bokstaven är giltig men inte finns i ordet räknas det som en felgissning.
        else:
            gissning_försök -= 1 # Minskar antalet försök med 1.
            print(f"Du har nu {gissning_försök} st. gissningar kvar.")# skriver hur många försök användaren har kvar.
            felgissningar.append(gissning)  #Lägger till bokstaven i listan med felgissningar.

        # Skriver ut alla bokstäver som användaren har gissat fel.
        print("Felgissningar:", ", ".join(felgissningar)) 

        print("Ordet:", end=" ") # Skriver ut "Ordet:" utan att gå till nästa rad.

        # Går igenom varje bokstav i det hemliga ordet.
        for bokstav in ord:

            # Kontrollerar om bokstaven redan har gissats.
            if bokstav in gissade_bokstäver:
                print(bokstav, end=" ") # Visar bokstaven om användaren har gissat den.


            else:
                print("*", end=" ")  # Visar en stjärna om bokstaven inte har gissats ännu.

        print("") # Gör en radbrytning så att nästa utskrift hamnar på en ny rad.


        # Kontrollerar om alla bokstäver i ordet har blivit gissade.
        if all(bokstav in gissade_bokstäver for bokstav in ord): #om alla bokstäverna i det hemliga ordet har gissats:
            print("\nGrattis! Du gissade rätt ord:", ord) # skriver den att användaren har vunnit och visar det hemliga ordet.
            break  # Avslutar den inre loopen 


    # Kontrollerar om användaren har slut på försök.
    if gissning_försök == 0:#om man har använt alla sina gissningar utan att ha gissat ordet:
        print("\nDu förlorade! Ordet var:", ord) # skriver den att användaren har förlorat och visar det hemliga ordet.

    spela_igen = input("\nVill du spela igen? (ja/nej): ").lower() # Frågar om användaren vill spela en ny omgång och gör svaret till små bokstäver.
    while spela_igen not in ja_nej_lista: #om ens svar till om användaren vill spela igen inte finns i listan ja_nej_lista, så alltså om man inte skriver in ja eller nej:
        spela_igen = input("\nVill du spela igen? (ja/nej): ").lower()#frågar den dig igen om du vill spela igen

print("\nTack för att du spelade!") #Skriver ut ett avslutningsmeddelandet "Tack för att du spelade!" när användaren inte vill spela mer.
