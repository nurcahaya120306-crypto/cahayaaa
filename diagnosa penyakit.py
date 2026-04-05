def diagnosa_sistem_pakar ():
    print ("=== SISTEM DIAGNOSA SEDERHANA ===")
    print ("Ketik 'y' untuk ya, Ketik 'n' untuk no")
    
    # Input Gejala
    demam_tinggi = input("Apakah pasien mengalami demam tinggi? (y/n): ").lower() == 'y'
    demam_ringan = input("Apakah pasien mengalami demam ringan? (y/n): ").lower() == 'y'
    pilek = input("Apakah pasien mengalami pilek? (y/n): ").lower() == 'y'
    batuk = input("Apakah pasien mengalami batuk? (y/n): ").lower() == 'y'
    sesak_napas = input("Apakah pasien mengalami demam sesak napas? (y/n): ").lower() == 'y'
    sakit_kepala = input("Apakah pasien mengalami sakit kepala? (y/n): ").lower() == 'y'
    nyeri_otot = input("Apakah pasien demam mengalami nyeri otot? (y/n): ").lower() == 'y'

    print("\n---------------------------")
    print("-- Hasil Diagnosa --")
    print("---------------------------")

    # Proses Diagnosa

    # R1 : Flu
    if demam_ringan and pilek and batuk:
        print("Rule yang aktif : R1 (Flu)")
    
    # R2 : COVID
    elif demam_tinggi and batuk and sesak_napas:
        print("Rule yang aktif: R2 (COVID)")

    # R3 : COVID
    elif demam_tinggi and sakit_kepala and nyeri_otot:
        print("Rule yang aktif : R3 (COVID)")

    # R4 : Demam Biasa
    elif demam_tinggi and not (pilek or batuk or sesak_napas or sakit_kepala or nyeri_otot):
        print("Rule yang aktif : R4 (Demam Biasa)")

    # R5 :Tidak Sesuai
    else:
        print ("Rule yang aktif: R5 (Perlu Pemeriksaan Lanjut)")

if __name__ == "__main__":
    diagnosa_sistem_pakar()