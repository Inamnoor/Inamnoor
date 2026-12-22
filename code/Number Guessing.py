
Sawal=[
    {
        "Sawal":"Balochistan ay Mastere Shahr Kujme ent?",
        "option":["A. Gwader B.Turbat C.Quetta D. Sibi"],
        "Answer":"C"
    },
    {
       "Sawal": "Balochistan Pakistan Chencho Pi Sadd Zameen ay Geft?",
       "option":["A.25% B.44% C.58% D.32"],
       "Answer": "B"
    },
    {
        "Sawal": "CPEC ay Masteren o Karmarz Bohoki Port Kujm ent?",
        "option":["A. Gwader Port b.Pasni C.Ormara D. Jiwani"],
        "Answer": "A"
    },
    {
        "Sawal":"Balochistan Kujm Shoke Jaaha Qado a Wati Akiri Wahd Gwazentg",
        "option":["A.Hanna Lake B.Mehrgarh C.Miri Fort D.Ziarat Residancy"],
        "Answer":"D"
    },
    {
        "Sawal": "Balochistan Kujm wahd a Pakistan a zor wati bahr e jod kotg?",
        "option":["A.1947 B.1955 C.1970 D.1973"],
        "Answer": "C"
    }
]
sarjamy_Zarr=500000

for item in Sawal:
    print(item["Sawal"])
    for option in item["option"]:
        print(option)

    user_answer=input("Wati Jawab bedy:")
    if user_answer == item["Answer"]:
        print("/n Correct Answer")
        i=0
        while True:
            i+=100000
            print("kategy zarr=",i)
    elif user_answer != item["Answer"]:
        i=0
        while i <= 200000:
              i=sarjamy_Zarr-100000
        print("Paskaptgy zarr:",i)
        print("Arch Ghalat Jawab che Lakh Kaldar Katet! HAYAL BKN DOST")

        # # i=100000
        # for i in item:
        #     i=sarjamy_Zarr-100000
        # print("Tai Sarjamy Zarr=",i)
    else:
        print("You Won ", sarjamy_Zarr)

    

