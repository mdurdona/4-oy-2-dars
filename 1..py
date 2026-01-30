# -------------------UYGA VAZIFA ------------
# ----------1.MISOL----------
# class Avto:
#     def __init__(self,n,r,q,p,t):
#         self.nom = n
#         self.rang = r
#         self.qancha = q
#         self.probegi = p
#         self.tezligi = t
#     def update_probeg(self,yangi_probeg):
#         self.probegi = yangi_probeg

#     def update_narx(self,yangi_narx):
#         self.qancha  = yangi_narx

# a = Avto("BMW","Qora ",30000,120000,240)
# a.update_probeg(130000)
# a.update_narx(26000)  
# print(a.nom,a.rang,a.qancha,a.probegi,a.tezligi)      

# ----------2.MISOL----------
# class Restoran:
#     def __init__(self,v,m):
#         self.ish_vaqt = v
#         self.menyu = m

#     def add_food(self,yangi_ovqat):
#         self.menyu.append( yangi_ovqat)

#     def get_work_time(self): 
#         return self.ish_vaqt   
# r = Restoran("09:00 - 23:00",["Osh","Manti","Shashlik"])
# r.add_food("Lag'mon")
# print("Ish vaqti:",r.get_work_time())
# print("Menyu:",r.menyu)        

# ----------3.MISOL----------
# class User:
#     def __init__(self,name,username):
#         self.name = name
#         self.username = username
#         self.followers = []
#         self.following = []

#     def follow(self,u):
#         self.following.append(u)

#     def unfollow(self,u):
#         if u in self.following:
#             self.following.remove(u)

#     def remove_follower(self,u):
#         if u in self.followers:
#             self.followers.remove(u)

# u = User("Durdona","mdurdona")

# u.follow("md_2")
# u.follow("dina 3")
# u.followers = ["ali 4","vali 05"]

# u.unfollow("md_2")
# u.remove_follower("ali 4")

# print("Following:",u.following)
# print("Followers: ", u.followers)

# ----------4.MISOL----------
# class Phone:
#     def __init__(self,brand,model,narx,yili):
#         self.brand = brand
#         self.model = model
#         self.narx = narx
#         self.yili = yili
#     def update_price(self,yangi_narx):
#         self.narx = yangi_narx

# p = Phone("Samsung", "S25",900,2025)

# p.update_price(980)

# print(p.brand,p.model,p.narx,p.yili)

# ----------5.MISOL----------
# class Employee:
#     def __init__(self,ismi,familiyasi,sana,lavozimi,maoshi):
#         self.ismi = ismi
#         self.familiyasi = familiyasi
#         self.sana = sana
#         self.lavozimi = lavozimi
#         self.maoshi = maoshi
#         self.bonusi = 0

#     def set_bonus(self):
#         if self.maoshi < 10_000_000:
#             self.bonusi = int(self.maoshi *0.25)

# e = Employee("Ali","Karimov","2026-01-21","Manager",8_000_000)     
# e.set_bonus()

# print("Maoshh:",e.maoshi)
# print("Bonus: ", e.bonusi)