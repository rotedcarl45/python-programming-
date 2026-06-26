list=[2,3,5,6,11,34,22,1,54]
list.sort(reverse=True)
print(list)
sec=list[1]
while sec==list[0]:
    list.remove(sec)
    sec=list[1]
print("second largest number is:",sec)