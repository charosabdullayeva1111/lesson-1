#1.11.2024
#mavzu:
#o'tilgan dars bo'yicha topshiriqlar
#topshiriq: ro'yhatda 2 ta yonma yon turgan elementlar soni aniqlansin
ruyhat = [2,5,3,7,3,5,6,6,7,8,8]
print(ruyhat)
n = 0
for x in range(len(ruyhat)):
    if ruyhat[x] == ruyhat[x]+1:
        n += ruyhat[x]
print("2 ta bir xil son:", n)
#topshiriq:ro'yhat elementlari teskari tartibda joylashtirilsin (ekranga chiqarilsin)
print("2-topshiriq:")
ruyhat = [2,5,3,5,7,3,5,6,6,7,8,8]
print(ruyhat)
ruyhat.reverse()
print(ruyhat)
print(ruyhat)


