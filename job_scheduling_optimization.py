from random import randint
from random import shuffle
from random import choice
cost=0
total_time=0
duties=["A","B","C","D","E","F","G","J","K","L","M"]
complete=[4,3,5,7,9,12,1,3,6,8,7]
termin=[5,6,7,8,10,15,4,7,8,10,15]
penalty=[10,15,5,20,5,10,15,20,5,10,15]
num=[0,1,2,3,4,5,6,7,8,9,10]
shuffle(num)
y=[]

print("Is | Tamamlanma | Termin | Ceza")
print("-"*35)
for i in num:
    print(f"  {duties[i]}  |     {complete[i]}      |   {termin[i]}    |  {penalty[i]}")
print("-"*35)
min1=[]
min2=[]
numlist=[]
for i in range(0,4):
    numlist.append(list(num))
    shuffle(num)
    total_time=0
    for a in num:
        total_time+=complete[a]
        if total_time>termin[a]:
           cost=0
           cost=(total_time-termin[a])*penalty[a]

    y.append(cost)
    print(f"Opsiyon {i+1}: {[duties[x] for x in num]}  -->  toplam maliyet= {cost}")
    print("-------------------------------------------------------------------")
minpath=[]
x=[]
minindex=y.index(min(y))
x.append(min(y))
print("min1:", [duties[i] for i in numlist[minindex]])
min1=numlist[minindex]
minpath.append(list(min1))

y.remove(min(y))
x.append(min(y))

numlist.pop(minindex)
minindex2=y.index(min(y))
min2=numlist[minindex2]
print("min2:", [duties[i] for i in numlist[minindex2]])
minpath.append(list(min2))
numlist.pop(minindex2)


genlist=[]
genlist2=[]
RanGen=randint(3,7)
print("RanGen:",RanGen)


min1_yeni = min1.copy()
min2_yeni = min2.copy()

for i in range(0,RanGen):
    genlist.append(min1_yeni[i])
    min2_yeni.remove(genlist[i])
for i in range(0,11-(RanGen)):
    genlist.append(min2_yeni[i])
minpath.append(list(genlist))

for i in range(0,RanGen):
    genlist2.append(min2[i])
    min1.remove(genlist2[i])

for i in range(0,11-(RanGen)):
    genlist2.append(min1[i])
minpath.append(list(genlist2))


cost=0
total_time=0
for a in genlist:
    total_time+=complete[a]
    if total_time>termin[a]:
       cost=0
       cost=(total_time-termin[a])*penalty[a]


x.append(cost)

print("Gen List 1 cost=",cost)

cost=0
total_time=0
for a in genlist2:
    total_time+=complete[a]
    if total_time>termin[a]:
       cost=0
       cost=(total_time-termin[a])*penalty[a]

x.append(cost)

print(f"Gen List 1: {[duties[i] for i in genlist]}")
print(f"Gen List 2: {[duties[i] for i in genlist2]}")
print("Gen List 2 cost=",cost)
sonlist=minpath[x.index(min(x))]
print(f"Secilen liste: {[duties[i] for i in sonlist]}")
rassal1=randint(0,len(sonlist)-1)
rassal2=randint(0,len(sonlist)-1)
while rassal1==rassal2:
    rassal2=randint(0,len(sonlist)-1)

sonlist[rassal1], sonlist[rassal2] = sonlist[rassal2], sonlist[rassal1]
print(f"Mutasyon sonrasi liste: {[duties[i] for i in sonlist]}")


cost=0
total_time=0
for a in sonlist:
    total_time+=complete[a]
    if total_time>termin[a]:
       cost=0
       cost=(total_time-termin[a])*penalty[a]

print("son liste maliyeti:",cost)
if min(x)>cost:
    print("En dusuk maliyet: ",cost)
elif min(x)<cost:
    print("En dusuk maliyet: ",min(x))
else:
    print("Degerler esittir:",cost)
