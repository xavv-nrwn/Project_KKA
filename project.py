data_user = {}  

def register():
    print("\n===== REGISTER =====")
    username = input("Masukkan Username : ")
    if username in data_user:
        print("Username sudah digunakan!")
    else:
        password = input("Masukkan Password : ")
        data_user[username] = password
        print("Register berhasil!")
       

def login():
    print("\n===== LOGIN =====")
    percobaan = 0
    while percobaan < 3:
        username = input("Masukkan Username : ")
        password = input("Masukkan Password : ")
        if username in data_user and data_user[username] == password:
            print("Login berhasil!")
            return
        else:
            percobaan += 1
            print("Username atau Password salah!")
            print("Sisa percobaan :", 3 - percobaan)
    print("Login gagal 3x!")
    
def main():
    while True:
    
        print("\n==========================")
        print(" LOGIN & REGISTER ")
        print("==========================")
        print("1. Register")
        print("2. Login")
        print("3. Keluar")

        pilihan = input("Pilih Menu : ")
        if pilihan == "1": 
            register()
        elif pilihan == "2":
            login()
        elif pilihan == "3":
            print("Program selesai")
            break
        else:
            print("Menu tidak tersedia!")
            print("Menu tidak tersedia!")
            
main()