# try:
#     animals = input('Heyvanlari girin: ').split(',')

#     animals = [animal.strip() for animal in animals if animal.strip()]

#     prices = { 'inek': 500, 'toyuq': 50, 'qoyun': 120, 'at': 900, 'keci': 210 }

#     total = 0

#     for animal in animals:
#         try:
#             total += prices[animal]
#         except KeyError:
#             print(f"Xeta: '{animal}' tapilmadi, ignore edildi")

#     print('Umumi qiymet:', total)

# except Exception as e:
#     print('Gozlenilmeyen xeta bash verdi:', e)



# class AnimalCountError(Exception):
#     pass

# try:
#     animals = input('Heyvanlari girin: ').split(',')

#     animals = [animal.strip() for animal in animals if animal.strip()]

#     if len(animals) < 3 or len(animals) > 10:
#         raise AnimalCountError("Heyvan sayi 3-den az ve ya 10-dan cox ola bilmez!")

#     prices = { 'inek': 500, 'toyuq': 50, 'qoyun': 120, 'at': 900, 'keci': 210 }

#     total = 0
#     for animal in animals:
#         try:
#             total += prices[animal]
#         except KeyError:
#             print(f"Xeta: '{animal}' tapilmadi, ignore edildi")

#     print('Umumi qiymet:', total)

# except AnimalCountError as e:
#     print("Custom Error:", e)

# except Exception as e:
#     print("Gozlenilmeyen xeta:", e)