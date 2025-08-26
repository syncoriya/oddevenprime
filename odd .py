def genap(num):
    return num % 2 == 0


def ganjil(num):
    return num % 2 != 0

def main():
    while True:
        try:
            num = int(input("Nomer berapa ('exit' buat keluar king): "))
        except ValueError:
            print("cik atuh lah!")
            continue

        if num == -1:
            print("bai")
            break

        if ganjil(num):
            print(num, "ganjil anjay")
        else:
            print(num, "genap anjay")

if __name__ == "__main__":
    main()