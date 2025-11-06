import random

#pod indexem 0-zdrowie

moja_postać = [100]
wróg = [100]

print("jesteś prawonożny czy lewonożny?P/L")
noga = input().upper()
print('''idziesz po ulicy i nagle spotykasz ziomka z gangu wroga''')
print("*Nieznajomy wyciąga broń*")
print("co zrobisz?")
print("a - wyciągnąć broń/b - schować się za ścianą/c - uciekać")
inp = input().lower()
while moja_postać[0] > 0:
    if inp == "a":
        print("nie zdążyłeś, zabil cię")
        break
    elif inp == "b":
        x = random.randint(1,100)
        if x <= 10:
            print("trafił ci w głowę, zabił cię")
            break
        elif x >= 10 and x <= 30:
            print("strzelił w ciebie!")
            x = random.randint(1,50)
            print(f"zadał ci {x} obrażenia")
            moja_postać[0] -= x
        else:
            print("schowałeś się za ścianą")
            print("czy chcesz atakować przeciwnika?")
            print("tak/nie")
            atak1 = input().lower()
            if atak1 == "tak":
                x = random.randint(1, 100)
                if x <= 50:
                    print("strzeliłeś pierwszy!")
                    x = random.randint(1,50)
                    print(f"zadałes wrogowi {x} obrażenia")
                    wróg[0] -= x
                    print("czy chcesz zaatakować wroga 2 raz?")
                    print("tak/nie")
                    atak2 = input().lower()
                    if atak2 == "tak":
                        print("strzelasz drugi raz")
                        x = random.randint(1,100)
                        if x >= 15:
                            print("strzeliłeś drugi raz!")
                            x = random.randint(1,50)
                            print(f"zadałes wrogowi {x} obrażenia")
                            wróg[0] -= x
                            if wróg[0] <= 0:
                                print("zabiłeś wroga i uciekłeś do domu, podwyższasz reputację w gangu, Brawo!!!")
                                break
                            else:
                                print("wróg łeży na ziemi")
                                print("co zrobisz teraz?")
                                print("A - podejść i zabić go/B - podejść, ukradnąć mu wszystkie rzeczy i uciec/C - uciec")
                                wybór = input().upper()
                                if wybór == "A":
                                    print("zabiłeś wroga! Ale słyszysz policję...")
                                    print("gdzie pobiegniesz?")
                                    print("do przodu/do tyłu")   
                                    policja1 = input().lower()
                                    if policja1 == "do przodu":
                                        print("złapała cię policja, ale twój gang zapamięta cie na zawsze za zabicie wroga!")
                                        break
                                    elif policja1 == "do tyłu":
                                        print("teraz do parku, czy na ulicę?")
                                        policja2 = input().lower()
                                        if policja2 == "do parku":
                                            print("uciekłeś do domu zdrowy, do tego zabiłeś wroga, podwyższasz reputację w gangu, Brawo!!!")
                                            break
                                        elif policja2 == "na ulicę":
                                            print("złapała cię policja, ale twój gang zapamięta cie na zawsze za zabicie wroga!")
                                            break
                                elif wybór == "B":
                                    print("podchodzisz do wroga")
                                    x = random.randint(1,100)
                                    if x > 10:
                                        print("ukradłeś mu wszystkie rzeczy,ale słyszysz policję")         
                                        print("gdzie pobiegniesz?")
                                        print("do przodu/do tyłu")   
                                        policja1 = input().lower()
                                        if policja1 == "do przodu":
                                            print("złapała cię policja,do tego będziesz w niewoli dłużej, ponieważ ukradłeś mu kasę")
                                            break
                                        elif policja1 == "do tyłu":
                                            print("teraz do parku, czy na ulicę?")
                                            policja2 = input().lower()
                                            if policja2 == "do parku":
                                                x = random.randint(1,100)
                                                if x > 10:
                                                    print("uciekłeś do domu zdrowy i zarobiłeś kasę, Brawo!!!")
                                                    break
                                                elif x <= 10:
                                                    print("złapała cię policja,do tego będziesz w niewoli dłużej, ponieważ ukradłeś mu kasę")
                                                    break
                                            elif policja2 == "na ulicę":
                                                print("złapała cię policja,do tego będziesz w niewoli dłużej, ponieważ ukradłeś mu kasę")
                                                break  
                                    elif x <= 10:
                                        print("zastrzelił cię, niestety zmarłeś, ale policja złapała wroga!")
                                        break
                                elif wybór == "C":
                                    print("uciekasz do domu, nie wiesz co jest z wrogiem. Po tym jak powiedziałes to gangowi, nie uwierzyli ci i się śmiali z ciebie")
                                    break
                        elif x < 15:
                            print("wróg strzelił pierwszy")
                            x = random.randint(1,100)
                            if x <= 5:
                                print("też strzeliłeś")
                                x = random.randint(1,50)
                                print(f"zadał ci {x} obrażenia")
                                moja_postać[0] -= x
                                x = random.randint(1,50)
                                print(f"zadałes wrogowi {x} obrażenia")
                                wróg[0] -= x
                                if wróg[0] <= 0:
                                    print("zabiłeś wroga i uciekłeś do domu, podwyższasz reputację w gangu, Brawo!!!")
                                break       
                            elif x > 5:
                                print("strzelił w ciebie")
                                x = random.randint(1,50)
                                print(f"zadał ci {x} obrażenia")
                                moja_postać[0] -= x
                    elif atak2 == "nie":
                        print("uciekasz do domu, nie wiesz co jest z wrogiem. Po tym jak powiedziałes to gangowi, nie uwierzyli ci i się śmiali z ciebie")
                        break            
                if x > 50:
                    print("wróg strzelił pierwszy")
                    x = random.randint(1,50)
                    print(f"zadał ci {x} obrażenia")
                    moja_postać[0] -= x
                    print("czy chcesz zaatakować wroga 2 raz?")
                    print("tak/nie")
                    atak2 = input().lower()
                    if atak2 == "tak":
                        print("strzelasz drugi raz")
                        x = random.randint(1,100)
                        if x <= 15:
                            print("strzeliłeś drugi raz!")
                            x = random.randint(1,50)
                            print(f"zadałes wrogowi {x} obrażenia")
                            wróg[0] -= x
                            if wróg[0] <= 0:
                                print("zabiłeś wroga i uciekłeś do domu, podwyższasz reputację w gangu, Brawo!!!")
                                break
                            else:
                                print("wróg łeży na ziemi")
                                print("co zrobisz teraz?")
                                print("A - podejść i zabić go/B - podejść, ukradnąć mu wszystkie rzeczy i uciec/C - uciec")
                                wybór = input().upper()
                                if wybór == "A":
                                    print("zabiłeś wroga! Ale słyszysz policję...")
                                    print("gdzie pobiegniesz?")
                                    print("do przodu/do tyłu")   
                                    policja1 = input().lower()
                                    if policja1 == "do przodu":
                                        print("złapała cię policja, ale twój gang zapamięta cie na zawsze za zabicie wroga!")
                                        break
                                    elif policja1 == "do tyłu":
                                        print("teraz do parku, czy na ulicę?")
                                        policja2 = input().lower()
                                        if policja2 == "do parku":
                                            print("uciekłeś do domu zdrowy, do tego zabiłeś wroga, podwyższasz reputację w gangu, Brawo!!!")
                                            break
                                        elif policja2 == "na ulicę":
                                            print("złapała cię policja, ale twój gang zapamięta cie na zawsze za zabicie wroga!")
                                            break
                                elif wybór == "B":
                                    print("podchodzisz do wroga")
                                    x = random.randint(1,100)
                                    if x > 10:
                                        print("ukradłeś mu wszystkie rzeczy,ale słyszysz policję")         
                                        print("gdzie pobiegniesz?")
                                        print("do przodu/do tyłu")   
                                        policja1 = input().lower()
                                        if policja1 == "do przodu":
                                            print("złapała cię policja,do tego będziesz w niewoli dłużej, ponieważ ukradłeś mu kasę")
                                            break
                                        elif policja1 == "do tyłu":
                                            print("teraz do parku, czy na ulicę?")
                                            policja2 = input().lower()
                                            if policja2 == "do parku":
                                                x = random.randint(1,100)
                                                if x > 10:
                                                    print("uciekłeś do domu zdrowy i zarobiłeś kasę, Brawo!!!")
                                                    break
                                                elif x <= 10:
                                                    print("złapała cię policja,do tego będziesz w niewoli dłużej, ponieważ ukradłeś mu kasę")
                                                    break
                                            elif policja2 == "na ulicę":
                                                print("złapała cię policja,do tego będziesz w niewoli dłużej, ponieważ ukradłeś mu kasę")
                                                break  
                                    elif x <= 10:
                                        print("zastrzelił cię, niestety zmarłeś, ale policja złapała wroga!")
                                        break
                                elif wybór == "C":
                                    print("uciekasz do domu, nie wiesz co jest z wrogiem. Po tym jak powiedziałes to gangowi, nie uwierzyli ci i się śmiali z ciebie")
                                    break
                        elif x > 15:
                            print("wróg strzelił pierwszy")
                            x = random.randint(1,100)
                            if x <= 5:
                                print("też strzeliłeś")
                                x = random.randint(1,50)
                                print(f"zadał ci {x} obrażenia")
                                moja_postać[0] -= x
                                x = random.randint(1,50)
                                print(f"zadałes wrogowi {x} obrażenia")
                                wróg[0] -= x
                                if wróg[0] <= 0:
                                    print("zabiłeś wroga i uciekłeś do domu, podwyższasz reputację w gangu, Brawo!!!")
                                break       
                            elif x > 5:
                                print("strzelił w ciebie")
                                x = random.randint(1,50)
                                print(f"zadał ci {x} obrażenia")
                                moja_postać[0] -= x
                    elif atak2 == "nie":
                        print("uciekasz do domu, nie wiesz co jest z wrogiem. Po tym jak powiedziałes to gangowi, nie uwierzyli ci i się śmiali z ciebie")
                        break
            elif atak1 == "nie":
                x = random.randint(1, 100)
                if x > 34:
                    print("wróg pobiegł po ciebie, strzela!")
                    x = random.randint(1, 100)  
                    if x > 50:
                        print("wróg trafił w ciebie, spadłeś na ziemię i umarłeś")
                        break
                    elif x <= 50:
                        print("wróg nie trafił w ciebie, uciekłeś do domu, gang nazywa cie tchórzem, reputacja w gangu obniżona")
                        break
                elif x <= 34:
                    print("uciekłeś do domu, gang nazywa cie tchórzem, reputacja w gangu obniżona")
                    break
    elif inp == "c":
        print("uciekasz...")
        x = random.randint(1, 100)
        if x < 10:
            print("nie zdążyłeś się odwrócić, wróg strzeła, zabił cię")
            break
        elif x >= 10 and x < 74:
            print("wróg pobiegł po ciebie, strzela!")
            x = random.randint(1, 100)  
            if x > 50:
                print("wróg trafił w ciebie, spadłeś na ziemię i umarłeś")
                break
            elif x <= 50:
                print("wróg nie trafił w ciebie, uciekłeś do domu, gang nazywa cie tchórzem, reputacja w gangu obniżona")
                break
        elif x >= 74:
            print("uciekasz dalej")
            print("teraz do parku, czy na ulicę?")
            ucieczka1 = input().lower()
            if ucieczka1 == "do parku":
                x = random.randint(1, 100)
                if x > 30:
                    print("wróg trafił w ciebie, spadłeś na ziemię i umarłeś")
                    break
                elif x <= 30:
                    print("wróg nie trafił w ciebie, przestaje biec za tobą, gang nazywa cie tchórzem, reputacja w gangu obniżona")
                    break
            elif ucieczka1 == "na ulicę":
                print("chcesz przebiec przez drogę, ale nagłe szybko jedzie samochód")
                print("poddać się czy przebiec przez drogę?")
                ulica1 = input().lower()
                if ulica1 == "poddać się":
                    print("wróg zabija cie, a sam ucieka")
                    break
                elif ulica1 == "przebiec przez drogę":
                    x = random.randint(1,100)
                    if x == 67 or x == 69 or x == 41:
                        print("zbił cie samochód, zmarłeś na miejscu")
                        break
                    else:
                        print("przebieagasz na drugą stronę ulicy")
                        print("wpadasz do tłumu")
                        print("dokonaj wyboru")
                        print("schować się w tłumie/pobiec dalej")
                        ulica2 = input().lower()
                        if ulica2 == "schować się w tłumie":
                            x = random.randint(1,100)
                            if x >= 40:
                                print("wróg znałazł cię, spróbował złapać, ale ludzie bronili cię, wróg trafił do więzienia, wróciłeś do domu, gang cię pochwalił, Brawo!!!")
                                break
                            elif x < 40:
                                print("wróg nie znalazł cię, wróciłeś do domu")
                        elif ulica2 == "pobiec dalej":
                            print("biegniesz dalej, zawracasz na wąską ulicę, gdzie widzisz ścianę i kosz do śmieci")
                            print("pobiec do tyłu/skoczyć na kosz i przejść przez ścianę")
                            ulica3 = input().lower()
                            if ulica3 == "pobiec do tyłu":
                                print("wróg dogania cie, i strzela, zabił cię")
                                break
                            elif ulica3 == "skoczyć na kosz i przejść przez ścianę":
                                print("jaką nogą przeskoczysz pierwszą?P/L")
                                ulica4 = input().upper()
                                if ulica4 == noga:
                                    print("przeskoczyłeś przez ścianę i uciekłeś do domu")
                                    break
                                elif ulica4 != noga:
                                    print("wróg dogonił cie i zabił")
                                    break

                                
                                

