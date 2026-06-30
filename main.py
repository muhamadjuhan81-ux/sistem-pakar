from utils import input_data
from rule_engine import inference


def main():

    print("=" * 55)
    print(" SISTEM PAKAR PENJADWALAN PENGECORAN BETON ")
    print("=" * 55)

    # Ambil input dari user
    data = input_data()

    # Jalankan inference engine
    result = inference(data)

    print("\n================ HASIL ================")

    print("Rule Aktif :")
    for rule in result:
        print("-", rule["id"])

    print("\nKeputusan :", result[0]["decision"])

    print("\nAlasan :")
    for rule in result:
        print("-", rule["reason"])

    print("=======================================")


if __name__ == "__main__":
    main()