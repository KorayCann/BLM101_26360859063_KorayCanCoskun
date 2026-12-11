def komutlari_al():  #Kullanicidan HALT komutu gelene kadar komutlari kullanicidan alip hafizaya(memory) atan fonksiyon.
     mem = []
     while True:

        komut = input("Komutu giriniz: ").upper().strip() #Komutu kullanacagimiz hale getirmek icin upper ile buyutup strip ile kenar bosluklarini temizliyoruz.                                                   
        mem.append(komut)                              

        if komut == "HALT":  #Son komutumuz olan HALT'i kullanicidan alinca komut alma islemimizi bitiriyoruz.
            break
     return mem


    
def cpu_calistir(mem):  #Islemlerimizin yapilip yazdirilacagi fonksiyon.
    pc = 0
    acc = 0

    while pc < len(mem):  #pc 0 dan baslayacagi icin sayi degeri yazdigimiz komutun sayi adedinden (len(mem)) her zaman bir eksik olur .
                          #Bu eksiklik HALT yazilinca pc'yi son bir kez arttirmamizla pc ile len'in esit olmasina sebep olup donguyude bitirir.
       
       
        ir = mem[pc]  #FETCH: Komutun getirildigi kisim.
        
        
        parcalar = ir.split() #split bir liste olusturur ve o listeye parcalanmis ayri ayri stringleri yerlestirir.
        islem = parcalar[0]  #DECODE: Benden gelen komutun ne istedigini  bu sayiyla ne yapacagini kontrol eden kisim.

        if islem == "ADD":
            acc += int(parcalar[1]) #parcalar stringi splitledigimiz icin hala bir string sayiliyorlar o yuzden sayilari int'e donusturduk.
            pc += 1

        elif islem == "SUB":
            acc -= int(parcalar[1])
            pc += 1

        elif islem == "LOAD":
            acc = int(parcalar[1])   #EXECUTE: Anlasilan komutlarin yürütülme, ekrana yazdirilma kismi.
            pc += 1

        elif islem == "MUL":
            acc *= int(parcalar[1])
            pc += 1

        elif islem == "HALT":
            pc += 1
            print(f"PC: {pc} | Akumlator: {acc}")   #breakten sonra donguden cikacagi icin printide gececek bu yuzden HALT'in onune bir print daha koyulmali.
            break 

        print(f"PC: {pc} | Akumlator: {acc}") #Her islemde pc'yi ve acc'i yazdirir.  

         

cpu_calistir(komutlari_al())



