#1
sonlar = []

son = int(input("Son kiriting: "))
sonlar.append(son)

print(sonlar)


#2
mevalar = []

mevalar.append("Olma")
mevalar.append("Banan")
mevalar.append("Uzum")

print(mevalar)



#3
mevalar = ["Olma", "Banan", "Uzum"]

mevalar.insert(2, "Anor")

print(mevalar)




#4
mevalar = ["Olma", "Banan", "Uzum"]

mevalar.insert(0, "Nok")

print(mevalar)


#5
royxat1 = [1, 2, 3]
royxat2 = [4, 5, 6]

royxat1.extend(royxat2)

print(royxat1)

#6
sonlar = [1, 2, 3]

sonlar.extend([4, 5, 6])

print(sonlar)


#7

mevalar = ["Olma", "Banan", "Anor", "Uzum"]

del mevalar[2]

print(mevalar)

#8
mevalar = ["Olma", "Banan", "Anor", "Uzum"]

mevalar.pop()

print(mevalar)


#9
mevalar = ["Olma", "Banan", "Anor", "Uzum"]

mevalar.remove("Banan")

print(mevalar)


#10

sonlar = [10, 20, 30, 40]

son = int(input("O'chiriladigan sonni kiriting: "))

if son in sonlar:
    sonlar.remove(son)

print(sonlar)


#11
mevalar = ["Olma", "Banan", "Anor", "Uzum"]

oxirgi = mevalar.pop()

print("O'chirilgan element:", oxirgi)
print(mevalar)

#12mevalar = ["Olma", "Banan", "Anor", "Uzum"]

element = mevalar.pop(1)

print("Olingan element:", element)
print(mevalar)

#13
sonlar = [45, 12, 8, 90, 23]

sonlar.sort()

print(sonlar)

#14
ismlar = ["Zafar", "Ali", "Bekzod", "Dilshod"]

ismlar.sort()

print(ismlar)