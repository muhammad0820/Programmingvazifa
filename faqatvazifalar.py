# vaifa 1-dars
# 1,2
# p = int(input("a"))
# o = int(input("b"))
# l = p+o
# g = p*o
# print(l,g)


# 3
# b = int(input("b:"))
# print(b%7)


# 4
# p = int(input("2xonali son:"))
# l = p//10
# k = p % 10
# i = k * 10 + l
# print(i)




# 5
# A = int(input("A kesmani kiriting: "))
# B = int(input("B kesmani kiriting: "))
# marta = A // B
# print( marta)



# 6
# p = input("Ismingizni kiriting>>>")
# print(f"Salom {p}")




# 7
# p = str(input("Soz kiriting>>>"))
# l = "a"+p+"a"
# print(l)


# 8
# p = str(input("Soz kiriting>>>"))
# l = p+"siz"
# print(l)



# 9
# b = int(input("b>>>"))
# q = int(input("q>>>"))
# h = int(input("h>>>"))
# s = int(input("s>>>"))
# l =  b * q * h * s
# print(l)



# 10
# b = int(input("b>>>"))
# l = b**2
# print(l)




# 11
# a = int(input("A>>>"))
# P = 4 * a
# S = a * a
# print(P , S)





# 12
# r = float(input("R: "))
# d = 2 * r
# uzunlik = 2 * 3.14 * r
# yuzasi = 3.14 * r * r
# print(d)
# print(uzunlik)
# print(yuzasi)


# 13
# gradus = int(input("Gradus:"))
# radian = gradus * 3.14 / 180
# print(radian)




# 14
# l = int(input("Metrni kiriting:"))
# santimetr = l * 100
# milimetr = l * 1000
# kilometr = l / 100
# print("kilometr" , kilometr)
# print(santimetr , "santimetr")
# print(milimetr , "milimetr")




# 15

# son = int(input("3 xonali sonni kiriting: "))
# yuzlar = son // 100
# onlar = (son // 10) % 10
# birlar = son % 10
# yuzlar -= 1
# onlar -= 1
# birlar -= 1
# l = yuzlar * 100 + onlar * 10 + birlar
# print(l)


# list

# 1
# fruits = ["apple", "banana", "cherry", "date", "elderberry"]
# del fruits[1]
# del fruits[2]
# print(fruits)


# 3
# my_list = [10, 20, 30, 40, 50, 60, 70, 80]
# del my_list[3:6]
# print(my_list)



# 4
# cities = ["New York", "London", "Tokyo", "Moscow", "Paris"]
# del cities[2]
# print(cities)


# 5
# numbers = [5, 10, 15, 20, 25]
# del numbers[0]
# del numbers[-1]
# print(numbers)






# 6
# fruits = ["apple", "banana", "cherry", "date", "elderberry"]
# fruits[:] = fruits[1:2]
# print(fruits)

# 7
# items = [1, 2, 3, 4, 5]
# items.clear()
# print(items)

# 8
# cars = ["Toyota", "Ford", "BMW", "Audi"]
# cars.append(cars.pop(1))
# print(cars)

# 9
# numbers = [1, 2, 3, 4, 5]
# numbers.reverse()
# print(numbers)



# TUPLE

# Task 1
# fruits = ('apple', 'banana', 'cherry', 'orange', 'kiwi')
# print(fruits[0], fruits[-1], fruits[2])





# Task 2
# numbers = (1, 2, 3, 4, 2, 5, 6, 2)
# print(numbers.count(2), numbers.index(5))







# Task 3
# colors = ('red', 'green', 'blue')
# lst = list(colors)
# lst.append('yellow')
# colors = tuple(lst)
# print(colors)




# Task 4

# letters = ('a', 'b', 'c', 'd', 'e')
# print(letters[::-1])





# Task 5

# nested_tuple = (1, 2, (3, 4, 5), 6, 7)
# print(nested_tuple[2][1])
# for x in nested_tuple:
#     print(x)




# Task 6
# my_tuple = (10, 20, 30, 40, 50)
# lst = list(my_tuple)
# lst.append(60)
# my_tuple = tuple(lst)
# print(my_tuple)





# Task 7
# tuple1 = (1, 2, 3)
# tuple2 = (4, 5, 6)
# new_tuple = tuple1 + tuple2
# print(new_tuple)







# Task 1
# numbers = [10, 20, 30, 40, 50]
# numbers[0] = 100
# numbers.append(60)
# print(len(numbers))





# Task 2
# fruits = ['apple', 'banana', 'cherry']
# fruits.extend(['orange', 'kiwi'])
# fruits[1] = 'mango'
# fruits.sort()
# print(fruits)





# Task 3
# students = ['Ali', 'Olim', 'Zarina', 'Jasur', 'Sabina']
# print(students.index('Zarina'))
# print(students[0], students[-1])





# Task 4
# my_tuple = (5, 10, 15, 20, 25)
# print(my_tuple[2])
# print(len(my_tuple))






# Task 5
# my_tuple = (1, 2, 3)
# my_list = [1, 2, 3]
# my_list.append(4)
# print(my_list)
# print("Tuple o'zgarmaydi, unga element qo'shib bo'lmaydi.")
# print("List mutable, tuple immutable; list tahrirlanadi, tuple tahrirlanmaydi.")






# Task 6
# colors = ('red', 'green', 'blue')
# lst = list(colors)
# lst.append('yellow')
# colors = tuple(lst)
# print(colors)





# Task 7
# numbers = [5, 10, 15, 20, 25]
# numbers.append(30)
# numbers.reverse()
# print(numbers)
# my_tuple = (10, 20, 30, 40)
# print(my_tuple[::-1])





# Task 8
# num_list = [10, 20, 30, 40]
# num_tuple = (50, 60, 70, 80)
# combined = num_list + list(num_tuple)
# print(combined)
# print(max(combined), min(combined))



# Task 9
# nested_tuple = (1, 2, (3, 4, 5), 6, 7)
# print(nested_tuple[2])
# for x in nested_tuple:
#     print(x)






# Task 10
# numbers = [2, 4, 6, 8, 10]
# new_list = [n * 2 for n in numbers]
# print(new_list)




# Task 11
# my_list = ['apple', 'banana', 'cherry', 'date', 'fig']
# my_list.remove('cherry')
# my_list.pop()
# print(my_list)





# Task 13
# numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]
# unique_numbers = list(set(numbers))
# print(unique_numbers)




# Task 14
# numbers = (10, 50, 25, 5, 100, 75)
# print(max(numbers), min(numbers))




# Task 15
# my_list = [10, 20, 30, 40, 50, 60]
# pairs = [(my_list[i], my_list[i+1]) for i in range(0, len(my_list), 2)]
# print(pairs)










# Task 16
# alphabet = ('a', 'b', 'c', 'd', 'e', 'f', 'g')
# first_three = alphabet[:3]
# last_three = alphabet[-3:]
# print(first_three)
# print(last_three)




# Task 17
# names = ['Ali', 'Olim', 'Zarina', 'Jasur']
# for name in names:
#     print(name + " - talaba")



# Task 18
# temperatures = (22, 25, 28, 30, 27, 23)
# for temp in temperatures:
#     print(temp)



# Task 19
# my_list = [1, 5, 'banana', 10, 'apple', 20]
# total = sum(x for x in my_list if isinstance(x, (int, float)))
# print(total)




# Task 20
# my_list = [10, 20, 30]
# my_tuple = (40, 50, 60)
# my_list[0], first_tuple_elem = my_tuple[0], my_list[0]
# my_tuple = (first_tuple_elem,) + my_tuple[1:]
# print(my_list)
# print(my_tuple)







# topshiriq1
# my_list = [1,2,3,4,5,6,7,8,9,10]
# my_list.append(123)
# my_list.append(32453245)
# eng_kotta = my_list[0]
# print(my_list)
# for x in my_list:
#     if x > eng_kotta:
#         eng_kotta = x
# print(eng_kotta)


# topshiriq2
# my_list = [1,2,3,4,5,6,7,8,9,10]
# my_list.append(123)
# my_list.append(32453245)
# eng_kotta = my_list[0]
# print(my_list)
# for x in my_list:
#     if x < eng_kotta:
#         eng_kotta = x
# print(eng_kotta)



# topshiriq3

# my_list = [1,2,3,4,5,6,7,8,9,10]
# l = int(input("l: "))
# c = len(my_list)
# if c % 2 == 0:
#     orta = c // 2
# else:
#     orta = c // 2 - 1
# my_list.insert(orta, l)
# print(my_list)



# topshiriq4
# my_list = [6, 25, 91, 23, 72, 9, 18, 6]
# p = int(input("p: "))
# my_list.append(p)
# print(my_list)


# topshiriq5
# my_list = [6, 25, 91, 23, 72, 9, 18, 6]
# p = int(input("p: "))
# my_list.insert(0, p)
# print(my_list)




# topshiriq6
# my_list = [6, 25, 91, 23, 72, 9, 18, 6]
# p = int(input("p: "))
# l = int(input("l: "))
# my_list.append(p)
# my_list.insert(0 ,l)
# print(my_list)







# toposhiriq2
# lst = [1, 2, 3, 4, 5, 7, 8, 9]
#
# for i in range(1, 10):
#     if i not in lst:
#         print(i)
#         break








# integer1
# l = int(input("santimetrni kiriting : "))
# if l // 100:
#     p = int(l // 100)
# print(f"{p} metr bor!")





# integer2
# l = int(input("Kilogramni kiritin:  : "))
# if l // 1000:
#     p = int(l // 1000)
# print(f"{p} tonna!")



# intrger3
# l = float(input("baytni kiriting:  "))
# if l / 1024:
#     p = float(l / 1024)
# print(f"{p} kb!")

# integer4
# a = int(input("a :"))
# b = int(input("b: "))
# p = a // b
# print(f"a kesmaga b kesmadan {p} marotaba joylashtirsa boladi!")



# integer5
# a = int(input("a :"))
# b = int(input("b: "))
# p = a % b
# print(f"{p} ortib qoladi!")



# integer6
# p = int(input("2xonali son kiriting:"))
# l = p // 10
# h = p % 10
# print("birlik",h)
# print("onlik",l)



# integer7
# p = int(input("2xonali son kiriting:"))
# l = p // 10
# h = p % 10
# k = l + h
# print("yigindi", k)



# integer8
# p = int(input("2xonali son kiriting:"))
# l = p // 10
# h = p % 10
# g = h*10 + l
# print(g)


# integer9
# p = int(input("3 xonali son kiriting: "))
# l = p // 100
# print(f"{l} yuzlar xonasidagi son")


# integer10
# p = int(input("3 xonali son kiriting: "))
# l = (p // 10)%10
# g = (p % 100)%10
# print(f"{l} onliklar xonasidagi son!")
# print(f"{g} birliklar xonasidagi son!")


# integer11
# p = int(input("3 xonali son kiriting: "))
# k = p // 100
# l = (p // 10)%10
# g = (p % 100)%10
# print(f"{k+ l + g} raqamlari yigindisi!")



# integer12
# p = int(input("3 xonali son kiriting: "))
# k = p // 100
# l = (p // 10)%10
# g = (p % 100)%10
# d = g * 100 + l * 10 + k
# print(d)



# integer13
# p = int(input("3 xonali son kiriting: "))
# k = p // 100
# l = (p // 10)%10
# g = (p % 100)%10
# f = l * 100 + g * 10 + k
# print(f)


# integer14
# p = int(input("3 xonali son kiriting: "))
# k = p // 100
# l = (p // 10)%10
# g = (p % 100)%10
# f = l * 100 + k * 10 + g
# print(f)




# integer15
# p = int(input("3 xonali son kiriting: "))
# k = p // 100
# l = (p // 10)%10
# g = (p % 100)%10
# f = k * 100 + g * 10 + l
# print(f)




# integer17
# p = int(input("999 kotta son kiriting: "))
# k = (p // 100)%10
# print(k)



# integer18
# p = int(input("999 kotta son kiriting: "))
# k = (p // 1000)
# print(k)





# boolen1
# a = int(input("A:"))
# if a > 0:
#     print(True)
# else:
#     print(False)



# boolen2
# a = int(input("A:"))
# if a % 2 != 0:
#     print(True)
# else:
#     print(False)










# boolen3
# a = int(input("A:"))
# if a % 2 == 0:
#     print(True)
# else:
#     print(False)




# boolen4

# a = int(input("A: "))
# b = int(input("B: "))
# if a > 2 and b <= 3:
#     print(True)
# else:
#     print(False)



# boolen5
# a = int(input("A: "))
# b = int(input("B: "))
# if a >= 0 or b < -2:
#     print(True)
# else:
#     print(False)




# # bboolen6
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# if a <= b <= c:
#     print(True)
# else:
#     print(False)




# boolen7
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# if a >= b <= c:
#     print(True)
# else:
#     print(False)



# boolen8
# a = int(input("A: "))
# b = int(input("B: "))
# if a and b % 2 != 0:
#     print(True)
# else:
#     print(False)


# boolen9
# a = int(input("A: "))
# b = int(input("B: "))
# if a or b % 2 != 0:
#     print(True)
# else:
#     print(False)




# boolen11
# a = int(input("A: "))
# b = int(input("B: "))
# if a and b % 2 != 0 or a and b % 2 == 0:
#     print(True)
# else:
#     print(False)



# boolen12
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# if a and b and c > 0 :
#     print(True)
# else:
#     print(False)




# boolen16
# p = int(input("2 xonali son kiriting: "))
# if 9 < p < 99:
#     print(True)
# else:
#     print(False)



# boolen17
# a = int(input("3 xonali son kiriting: "))
# if 100 <= a <= 999:
#     print(True)
# else:
#     print(False)




# boolen18
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# if a == b or a == c or b == c:
#     print(True)
# else:
#     print(False)




# boolen19
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# if a == -b or a == -c or b == -c:
#     print(True)
# else:
#     print(False)



# boolen20
# a = int(input("A: "))
# k = a // 100
# l = (a // 10)%10
# g = (a % 100)%10
# if k != l and k != g and l != g:
#     print(True)
# else:
#     print(False)



# boolen21 22
# n = int(input("N: "))
#
# a = n // 100
# b = (n // 10) % 10
# c = n % 10
#
# if (a < b and b < c) or (a > b and b > c):
#     print(True)
# else:
#     print(False)




# boolen23
# n = int(input("N: "))
# a = n // 100
# c = n % 10
# if a == c:
#     print(True)
# else:
#     print(False)




# boolen24
# a = int(input())
# b = int(input())
# c = int(input())
# D = b**2 - 4*a*c
# if a != 0 and D >= 0:
#     print(True)
# else:
#     print(False)



# boolen25
# x = int(input("x: "))
# y = int(input("y: "))
# if x < 0 and y > 0:
#     print(True)
# else:
#     print(False)



# boolen26
# x = int(input("x: "))
# y = int(input("y: "))
# if x > 0 and y < 0:
#     print(True)
# else:
#     print(False)


# boolen27
# x = int(input("x: "))
# y = int(input("y: "))
# if x < 0 and y != 0:
#     print(True)
# else:
#     print(False)



# boolen28
# x = int(input("x: "))
# y = int(input("y: "))
# if (x > 0 and y > 0) or (x < 0 and y < 0):
#     print(True)
# else:
#     print(False)



# if1
# n = int(input("N: "))
# if n > 0 :
#     n += 1
#     print(n)
# else:
#     print(n)




# if2
# n = int(input("N: "))
# if n > 0 :
#     n += 1
#     print(n)
# else:
#     n -= 2
#     print(n)



# if3
# n = int(input("N: "))
# if n > 0 :
#     n += 1
#     print(n)
# elif n < 0 :
#     n -= 2
#     print(n)
# else:
#     print(10)




# if4 5
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# musbat = 0
# manfiy = 0
# if a > 0:
#     musbat += 1
# if a < 0:
#     manfiy += 1
# if b > 0:
#     musbat += 1
# if b < 0:
#     manfiy += 1
# if c > 0:
#     musbat += 1
# if c < 0:
#     manfiy += 1
# print(f"{musbat} musbat son")
# print(f"{manfiy} manfiy son")




# if6
# a = int(input("A: "))
# b = int(input("B: "))
# if a > b:
#     print(f"{a} soni kotta")
# else:
#     print(f"{b} soni kotta")




# if7
# a = int(input("A: "))
# b = int(input("B: "))
# if a > b:
#     print(2)
# else:
#     print(1)


# if8
# a = int(input("A: "))
# b = int(input("B: "))
# if a > b:
#     print(a and b)
# else:
#     print(b and a)






# if9
# a = int(input("A: "))
# b = int(input("B: "))
# if a < b:
#     a = a + b
#     b = a - b
#     a = a - b
# if a == b:
#     a += 1
# print(f"A: {a}")
# print(f"B: {b}")




# if10
# A = int(input("A: "))
# B = int(input("B: "))
# if A != B:
#     yigindi = A + B
#     A = yigindi
#     B = yigindi
# else:
#     A = 0
#     B = 0
# print("A:", A)
# print("B:", B)




# if11
# b = int(input("A: "))
# a = int(input("B : "))
# if a != b:
#     if a > b:
#         a = a
#         b = a
#     else:
#         a = b
#         b = b
# else:
#     a = 0
#     b = 0
# print(a)
# print(b)




# if12
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# eng_kichik = a
# if b < eng_kichik:
#     eng_kichik = b
# if c < eng_kichik:
#     eng_kichik = c
# print(f"{eng_kichik} eng kichuk son!")




# if13
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# eng_kichik = a
# if b < eng_kichik:
#     eng_kichik = b
# if c < eng_kichik:
#     eng_kichik = c
# eng_katta = a
# if b > eng_katta:
#     eng_katta = b
# if c > eng_katta:
#     eng_katta = c
# if a != eng_kichik and a != eng_katta:
#     ortacha = a
# elif b != eng_kichik and b != eng_katta:
#     ortacha = b
# else:
#     ortacha = c
# print(f"{ortacha} ortadacha son")






# if14
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# eng_kichik = a
# if b < eng_kichik:
#     eng_kichik = b
# if c < eng_kichik:
#     eng_kichik = c
#
# eng_kotta = a
# if b > eng_kotta:
#     eng_kotta = b
# if c > eng_kotta:
#     eng_kotta = c
# print(f"{eng_kichik} eng kichigi")
# print(f"{eng_kotta} eng kottasi")





# if 16 17
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# if (a < b < c) or (a > b > c):
#     a = a * 2
#     b = b * 2
#     c = c * 2
# else:
#     a = -a
#     b = -b
#     c = -c
#
# print(a, b, c)


# if 18
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# if a == b:
#     print(3)
# elif a == c:
#     print(2)
# else:
#     print(1)


# if 19
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# d = int(input("d: "))
# if b == c and c == d:
#     print(1)
# elif a == c and c == d:
#     print(2)
# elif a == b and b == d:
#     print(3)
# else:
#     print(4)


# if 20
# A = float(input("a:"))
# B = float(input("b:"))
# C = float(input("c:"))
# if abs(A - B) < abs(A - C):
#     print("B", abs(A - B))
# else:
#     print("C", abs(A - C))


# if 21
# x = int(input("x: "))
# y = int(input("y: "))
# if x == 0 and y == 0:
#     print(0)
# elif y == 0:
#     print(1)
# elif x == 0:
#     print(2)
# else:
#     print(3)






# if22
# x = int(input("x: "))
# y = int(input("y: "))
# if x > 0 and y > 0:
#     print(1)
# elif x < 0 and y > 0:
#     print(2)
# elif x < 0 and y < 0:
#     print(3)
# else:
#     print(4)






# if23
# x1 = int(input("x1: "))
# y1 = int(input("y1: "))
# x2 = int(input("x2: "))
# y2 = int(input("y2: "))
# x3 = int(input("x3: "))
# y3 = int(input("y3: "))
# if x1 == x2:
#     x4 = x3
# elif x1 == x3:
#     x4 = x2
# else:
#     x4 = x1
# if y1 == y2:
#     y4 = y3
# elif y1 == y3:
#     y4 = y2
# else:
#     y4 = y1
# print(x4, y4)








# while  1
# A = int(input("A: "))
# B = int(input("B: "))
# while A >= B:
#     A -= B
# print("A kesma:", A)








# while1 2
# a = int(input("A : "))
# b = int(input("B : "))
#
# soni = 0
# qolgan = a
#
# while qolgan >= b:
#     qolgan -= b
#     soni += 1
#
# print(f"{soni} ta joylashtirsa boladi")
# print(f"{qolgan} ta qolgan")



# while3
# n = int(input("n: "))
# k = int(input("k: "))
# butun_qism = 0
# qoldiq = n
# while qoldiq >= k:
#     qoldiq = qoldiq - k
#     butun_qism += 1
# print(f"{butun_qism} butun qism")
# print(f"{qoldiq} qoldiq qism")




# while4
# n = int(input("n : "))
# x = 1
# while x < n:
#     x = x * 3
# if x == n:
#     print("3 - ning darajasi")
# else:
#     print("3 - ning darajasi emas")





# while5
# n = int(input("n : "))
# k = 0
# temp = 1
# while temp < n:
#     temp *= 2
#     k += 1
# print(f"{n} soni 2 ning {k}-darajasi")



# while6
# n = int(input("n: "))
# natija = 1
# while n > 0:
#     natija *= n
#     n -= 2
# print("n=", natija)


# while7
# n = int(input("n: "))
# k = 1
# while k * k <= n:
#     k += 1
# print("kningkichik qiymati:", k)



# WHILE8
# n = int(input("n: "))
# k = 1
# while (k + 1) * (k + 1) <= n:
#     k += 1
# print("kning katta qiymati:", k)


# while9
# n = int(input("n: "))
# k = 0
# daraja = 1
# while daraja <= n:
#     daraja *= 3
#     k += 1
# print(f"{k} eng kichigi")



# while10
# n = int(input("n: "))
# k = 0
# daraja = 1
# while daraja * 3 <= n:
#     daraja *= 3
#     k += 1
# print(f"{k} eng kotta qiymati")





















# for1
# k = int(input("k: "))
# n = int(input("n: "))
# for i in range(k ,n + 1):
#     print(i)




#for2
# a = int(input("a: "))
# b = int(input("b: "))
# for i in range(a , b+1):
#     print(i)

# for3
# a = int(input("a: "))
# b = int(input("b: "))
# for i in range(a-1 , b, -1 ):
#     print(i)





# for4
# k = int(input("Konfet: "))
# for i in range(k):
#     l = i * 30
#     print(f"{i}kgram qand  {l} ming som ")


# for5
# p = float(input("p: "))
#
# for i in range(1, 10):
#     l = i/ 10
#     k = (i/10)*p
#     print(f"{l}kg qand {k} mimg som")




# for6
# p = float(input("p: "))
#
# for i in range(6, 11):
#     kg = i / 5
#     print(kg, "kg =", kg * p)





# for7
# a = int(input("a : "))
# b = int(input("b : "))
# s = 0
# for i in range(a, b + 1):
#     s += i
# print("Yig‘indi ", s)



# for8
# a = int(input("a: "))
# b = int(input("b: "))
# p = 1
# for i in range(a, b + 1):
#     p *= i
# print("Ko‘paytma =", p)



# for9
# a = int(input("a : "))
# b = int(input("b: "))
# s = 0
# for i in range(a, b + 1):
#     s += i ** 2
# print("Kvadrati", s)
#


# for10
# n = int(input("n : "))
# s = 0
# for i in range(1, n + 1):
#     s += 1 / i
# print("S =", s)




# for11
# ishlolmadim





# for12
# n = int(input("n ni kiriting: "))
# s = 1
# for i in range(1, n + 1):
#     s *= 1 + i / 10
# print(f"S={s}")




# for13
# l= int(input("n ni kiriting: "))
# s = 0
# k = 1
# for i in range(1, l + 1):
#     s += k * (1 + i / 10)
#     k *= -1
# print(f"S={s}")



# for15
# n = int(input("n: "))
# a = float(input("a: "))
# p = 1
# for i in range(n):
#     p *= a
# print( p)




# for16
# n = int(input("n: "))
# a = float(input("a : "))
# p = 1
# for i in range(1, n + 1):
#     p *= a
#     print( i,  p)




# for17
# n = int(input("n: "))
# a = float(input("a: "))
# s = 1
# p = 1
# print("a**0 = 1")
# for i in range(1, n + 1):
#     p *= a
#     print("a**", i, "=", p)
#     s += p
# print(s)



# for18
# ishlolmadim





# for19
# p = int(input("p: "))
# f = 1
# for i in range(1, p + 1):
#     f *= i
# print("n! =", f)



# for20
# k = int(input("k: "))
# s = 0
# f = 1
# for i in range(1, k + 1):
#     f *= i
#     s += f
# print("Yig‘indi", s)






# Bankomat


# password = 1
# Balance = 5000000
# sms_status = False
#
# menu = ["Balance", "Naqt pul olish", "Tolovlar", "SMS xabarnoma", "Parolni o'zgartirish"]
#
# inputPass = int(input("Parol kiriting: "))
#
# if inputPass == password:
#     while True:
#         print("Menyular:")
#         index = 1
#         for x in menu:
#             print(f"{index}-{x}")
#             index += 1
#
#         tanlovMenu = int(input("Menu dan birini tanang: "))
#
#         if tanlovMenu == 1:
#             print(f"Sizning xisobingizda {Balance} so'm bor")
#
#         elif tanlovMenu == 2:
#             sum = float(input("summa kiriting: "))
#             if Balance >= sum:
#                 Balance -= sum
#                 print(f"Siz {sum} so'm yechib oldingiz")
#                 print(f"Sizning xisobingizda {Balance} so'm qoldi")
#             else:
#                 print("Mablag' yetarli emas")
#                 print(f"Sizning xisobingizda {Balance} so'm bor")
#
#         elif tanlovMenu == 3:
#             while True:
#                 print("To'lovlar bo'limi:")
#                 print("1-Kredit")
#                 print("2-Kommunal")
#                 print("3-Mobil aloqa")
#                 print("0-Orqaga qaytish")
#
#                 t = int(input("Bo'limni tanlang: "))
#
#                 if t == 0:
#                     break
#
#                 if t == 1 or t == 2 or t == 3:
#                     summa = float(input("Mablag'ni kiriting (0 - orqaga): "))
#                     if summa == 0:
#                         continue
#                     if Balance >= summa:
#                         Balance -= summa
#                         print(f"To'lov amalga oshirildi. Hisobingizdan {summa} so'm yechildi.")
#                         print(f"Hisobingizda {Balance} so'm qoldi.")
#                     else:
#                         print("Kartada pul yetarli emas")
#
#                     print("1 - To'lovlarga qaytish")
#                     print("2 - Asosiy menyuga qaytish")
#                     after = int(input("Tanlang: "))
#
#                     if after == 1:
#                         continue
#                     else:
#                         break
#                 else:
#                     print("Noto'g'ri tanlov")
#
#         elif tanlovMenu == 4:
#             print("SMS xabarnoma:")
#             print("1 - Yoqish")
#             print("2 - O'chirish")
#             print(f"Hozirgi holat: {'Yoqilgan' if sms_status else 'O‘chirilgan'}")
#
#             sms = int(input("Tanlang: "))
#
#             if sms == 1:
#                 sms_status = True
#                 print("SMS xabarnoma yoqildi.")
#             elif sms == 2:
#                 sms_status = False
#                 print("SMS xabarnoma o'chirildi.")
#             else:
#                 print("Noto‘g‘ri tanlov")
#
#             print("1 - Menyu")
#             print("2 - Chiqish")
#             after = int(input("Tanlang: "))
#             if after == 1:
#                 continue
#             else:
#                 print("Dastur tugadi.")
#                 break
#         else:
#             print("Bunday menyu yo'q")
#
# else:
#     print("Parol xato")



# def show_menu(menu):
#     print("Menyular:")
#     index = 1
#     for x in menu:
#         print(f"{index}-{x}")
#         index += 1
#
# def balance_menu(Balance):
#     print(f"Sizning xisobingizda {Balance} so'm bor")
#     return Balance
#
#
#
#
# def cash_out(Balance):
#     sum = float(input("summa kiriting: "))
#     if Balance >= sum:
#         Balance -= sum
#         print(f"Siz {sum} so'm yechib oldingiz")
#         print(f"Sizning xisobingizda {Balance} so'm qoldi")
#     else:
#         print("Mablag' yetarli emas")
#         print(f"Sizning xisobingizda {Balance} so'm bor")
#     return Balance
#
#
# def payment_menu(Balance):
#     while True:
#         print("To'lovlar bo'limi:")
#         print("1-Kredit")
#         print("2-Kommunal")
#         print("3-Mobil aloqa")
#         print("0-Orqaga qaytish")
#         t = int(input("Bo'limni tanlang: "))
#         if t == 0:
#             break
#         if t == 1 or t == 2 or t == 3:
#             summa = float(input("Mablag'ni kiriting (0 - orqaga): "))
#             if summa == 0:
#                 continue
#             if Balance >= summa:
#                 Balance -= summa
#                 print(f"To'lov amalga oshirildi. Hisobingizdan {summa} so'm yechildi.")
#                 print(f"Hisobingizda {Balance} so'm qoldi.")
#             else:
#                 print("Kartada pul yetarli emas")
#
#             print("1 - To'lovlarga qaytish")
#             print("2 - Asosiy menyuga qaytish")
#             after = int(input("Tanlang: "))
#
#             if after == 1:
#                 continue
#             else:
#                 break
#         else:
#             print("Noto'g'ri tanlov")
#     return Balance
#
#
# def sms_menu(sms_status):
#     print("SMS xabarnoma:")
#     print("1 - Yoqish")
#     print("2 - O'chirish")
#     print(f"Hozirgi holat: {'Yoqilgan' if sms_status else 'O‘chirilgan'}")
#
#     sms = int(input("Tanlang: "))
#
#     if sms == 1:
#         sms_status = True
#         print("SMS xabarnoma yoqildi.")
#     elif sms == 2:
#         sms_status = False
#         print("SMS xabarnoma o'chirildi.")
#     else:
#         print("Noto‘g‘ri tanlov")
#
#     print("1 - Menyu")
#     print("2 - Chiqish")
#     after = int(input("Tanlang: "))
#     if after == 1:
#         return sms_status, True
#     else:
#         print("Dastur tugadi.")
#         return sms_status, False
#
#
# password = 1
# Balance = 5000000
# sms_status = False
#
# menu = ["Balance", "Naqt pul olish", "Tolovlar", "SMS xabarnoma", "Parolni o'zgartirish"]
#
# inputPass = int(input("Parol kiriting: "))
#
# if inputPass == password:
#     while True:
#         show_menu(menu)
#         tanlovMenu = int(input("Menu dan birini tanang: "))
#
#         if tanlovMenu == 1:
#             Balance = balance_menu(Balance)
#
#         elif tanlovMenu == 2:
#             Balance = cash_out(Balance)
#
#         elif tanlovMenu == 3:
#             Balance = payment_menu(Balance)
#
#         elif tanlovMenu == 4:
#             sms_status, back = sms_menu(sms_status)
#             if not back:
#                 break
#
#         else:
#             print("Bunday menyu yo'q")
#
# else:
#     print("Parol xato")













# def print_letter(ch):
#     for i in range(1, 6):
#         for j in range(1, 6):
#
#             if ch == "M":
#                 if (j == 1 or j == 5 or (i == j and i <= 3) or (i + j == 6 and i <= 3)):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "A":
#                 if (i == 1 and 2 <= j <= 4) or (j == 1 or j == 5) and i >= 2 or (i == 3):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "N":
#                 if j == 1 or j == 5 or i == j:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "S":
#                 if i == 1 or i == 3 or i == 5 or (i == 2 and j == 1) or (i == 4 and j == 5):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "U":
#                 if (j == 1 or j == 5) and i < 5 or i == 5:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "R":
#                 if j == 1 or (i == 1 and j <= 4) or (i == 3 and j <= 4) or (j == 5 and i in [2]) or (i - j == 1 and i >= 4):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "O":
#                 if (i == 1 or i == 5) and 2 <= j <= 4 or (j == 1 or j == 5) and 2 <= i <= 4:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "V":
#                 if (j == 1 and i <= 3) or (j == 5 and i <= 3) or (j == 2 and i == 4) or (j == 4 and i == 4) or (j == 3 and i == 5):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == " ":
#                 print(" ", end=" ")
#
#             elif ch == "M":
#                 if (j == 1 or j == 5 or (i == j and i <= 3) or (i + j == 6 and i <= 3)):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "U":
#                 if (j == 1 or j == 5) and i < 5 or i == 5:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "H":
#                 if j == 1 or j == 5 or i == 3:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "A":
#                 if (i == 1 and 2 <= j <= 4) or (j == 1 or j == 5) and i >= 2 or (i == 3):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "M":
#                 if (j == 1 or j == 5 or (i == j and i <= 3) or (i + j == 6 and i <= 3)):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "M":
#                 if (j == 1 or j == 5 or (i == j and i <= 3) or (i + j == 6 and i <= 3)):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "A":
#                 if (i == 1 and 2 <= j <= 4) or (j == 1 or j == 5) and i >= 2 or (i == 3):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "D":
#                 if j == 1 or (i == 1 or i == 5) and j <= 4 or j == 5 and 2 <= i <= 4:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "B":
#                 if j == 1 or (i == 1 or i == 3 or i == 5) and j <= 4 or j == 5 and i in [2, 4]:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "O":
#                 if (i == 1 or i == 5) and 2 <= j <= 4 or (j == 1 or j == 5) and 2 <= i <= 4:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "B":
#                 if j == 1 or (i == 1 or i == 3 or i == 5) and j <= 4 or j == 5 and i in [2, 4]:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "U":
#                 if (j == 1 or j == 5) and i < 5 or i == 5:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "R":
#                 if j == 1 or (i == 1 and j <= 4) or (i == 3 and j <= 4) or (j == 5 and i in [2]) or (i - j == 1 and i >= 4):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "A":
#                 if (i == 1 and 2 <= j <= 4) or (j == 1 or j == 5) and i >= 2 or (i == 3):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "L":
#                 if j == 1 or i == 5:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "I":
#                 if i == 1 or i == 5 or j == 3:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "S":
#                 if i == 1 or i == 3 or i == 5 or (i == 2 and j == 1) or (i == 4 and j == 5):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "H":
#                 if j == 1 or j == 5 or i == 3:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "E":
#                 if j == 1 or i == 1 or i == 3 or i == 5:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "R":
#                 if j == 1 or (i == 1 and j <= 4) or (i == 3 and j <= 4) or (j == 5 and i in [2]) or (i - j == 1 and i >= 4):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "O":
#                 if (i == 1 or i == 5) and 2 <= j <= 4 or (j == 1 or j == 5) and 2 <= i <= 4:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "G":
#                 if (i == 1 or i == 5) and 2 <= j <= 4 or j == 1 or (j == 5 and i >= 3) or (i == 3 and j >= 3):
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "L":
#                 if j == 1 or i == 5:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#             elif ch == "I":
#                 if i == 1 or i == 5 or j == 3:
#                     print("*", end=" ")
#                 else:
#                     print(" ", end=" ")
#
#         print()
#     print()
#
#
# text = "MANSUROV MUHAMMADBOBUR ALISHER OGLI"
#
# for c in text:
#     print_letter(c)




# parking = []
# 
# qator = int(input("qator: "))
# ustun = int(input("ustun: "))
#
# for i in range(qator):
#     parking.append([0] * ustun)
#
# print("Boshiu:")
# for i in range(qator):
#     for j in range(ustun):
#         print(parking[i][j], end=", ")
#     print()
#
# qanchasi = int(input("PARKING: "))
#
# while qanchasi > 0:
#     print(f"\nQolgan mashina soni: {qanchasi}")
#     row = int(input("row: "))
#     col = int(input("col: "))
#     if row < 0 or row >= qator or col < 0 or col >= ustun:
#         print("Xato joy. Qayta kiriting.")
#         continue
#     if parking[row][col] != 0:
#         print("Bu joyda mashina bor. Boshqa joy tanlang.")
#         continue
#
#     car_name = input("car name: ")
#     parking[row][col] = car_name
#     qanchasi -= 1
#
# print("\nYakuniy holat:")
# for i in range(qator):
#     for j in range(ustun):
#         print(parking[i][j], end=", ")
#     print()




# p = []
# sonlar = [1, 23 , 123 ,1234]
# index = int(input("Son kirit:"))
# print(sonlar[index])
# for son in sonlar:
#     if son == index:
#         continue
#     if son // 10:
#         p.append(son // 10)









# Dostsonlar


# a = int(input("A: "))
# b = int(input("B: "))
# yig_a = 0
# yig_b = 0
# for i in range(1, max(a, b)):
#     if i < a and a % i == 0:
#         yig_a += i
#     if i < b and b % i == 0:
#         yig_b += i
# if yig_a == b and yig_b == a:
#     print("Dost sonlar")
# else:
#     print("Dost emas")





#
#
# import random
# kursdoshlar = [
#     "Abdulloh Nozimov",
#     "Azizbek Tulegenov",
#     "Behruz Bozorov",
#     "Behruz Ilhomov",
#     "Behruz Kurbonov",
#     "Bobur Ikromjonov",
#     "Darmanbek Shamuratov",
#     "Foziljon Mo'minov",
#     "Farrux G'aniboyev",
#     "Jamoliddin Murodullayev",
#     "Muhammadbobur Mansurov",
#     "Muhammadali Xoshimov",
#     "Muhammadmuso Qodirov",
#     "Madinaxon Maxmudova",
#     "Madinabonu Axmadjonova",
#     "Mohinur Nosirjonova",
#     "Og'abek Hasanov",
#     "Rano Yo'ldasheva",
#     "Umidjon Murotov",
#     "Xusan Sunnatov",
#     "Yahyo Ikromov",
#     "Zamir Tuygunov",
#     "Shamsiddin Xusanov",
#     "Shohjahon Soatov",
#     "Sherxon Sunnatov"
# ]
# def randomTanlash():
#     if not kursdoshlar:
#         print("Hamma tanlab bo‘lindi!")
#         return
#     tanlangan = random.choice(kursdoshlar)
#     kursdoshlar.remove(tanlangan)
#     print("Tanlangan:", tanlangan)
# while True:
#     l = input("ENTER bosing chiqish uchun 'q' yozing: ")
#     if l.lower() == 'q':
#         break
#     randomTanlash()





