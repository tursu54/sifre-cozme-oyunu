import os
import random

KLASOR_YOLU = os.path.dirname(os.path.abspath(__file__))
KAYIT_DOSYASI = os.path.join(KLASOR_YOLU, "skor_kaydi.txt")

OZEL_4_BASAMAK_IPUCLARI = {
    1071: "Bu yil Malazgirt Zaferi'nin yilidir.",
    1299: "Osmanli Devleti'nin kurulus yili aklinin bir kosesinde olsun.",
    1453: "Bu sayi Istanbul'un fetih tarihidir.",
    1881: "Ataturk'un dogum yiliyla karsi karsiyasin.",
    1919: "Milli Mucadele'nin basladigi yil bu sayida sakli.",
    1920: "TBMM'nin acildigi tarihi hatirla.",
    1923: "Cumhuriyetimizin ilan edildigi o ozel yil.",
}


def asal_mi(sayi):
    if sayi < 2:
        return False
    if sayi == 2:
        return True
    if sayi % 2 == 0:
        return False
    bolen = 3
    while bolen * bolen <= sayi:
        if sayi % bolen == 0:
            return False
        bolen += 2
    return True


def kucuk_bolen_bul(sayi):
    for b in [2, 3, 5, 7, 11]:
        if sayi != b and sayi % b == 0:
            return b
    return None


def rekorlari_yukle():
    rekorlar = {"Kolay": None, "Orta": None, "Zor": None}
    if not os.path.exists(KAYIT_DOSYASI):
        return rekorlar

    with open(KAYIT_DOSYASI, "r", encoding="utf-8") as f:
        for satir in f:
            if satir.startswith("REKOR|"):
                _, zorluk, deger = satir.strip().split("|")
                if zorluk in rekorlar and deger.isdigit():
                    rekorlar[zorluk] = int(deger)
    return rekorlar


def son_turlari_yukle(limit=5):
    if not os.path.exists(KAYIT_DOSYASI):
        return []

    tur_satirlari = []
    with open(KAYIT_DOSYASI, "r", encoding="utf-8") as f:
        for satir in f:
            if satir.startswith("TUR|"):
                tur_satirlari.append(satir.strip())

    return tur_satirlari[-limit:]


def gecmis_kaydet(satir_metni):
    with open(KAYIT_DOSYASI, "a", encoding="utf-8") as f:
        f.write(satir_metni + "\n")


def rekorlari_guncelle(rekorlar):
    mevcut_satirlar = []
    if os.path.exists(KAYIT_DOSYASI):
        with open(KAYIT_DOSYASI, "r", encoding="utf-8") as f:
            for satir in f:
                if not satir.startswith("REKOR|"):
                    mevcut_satirlar.append(satir)

    with open(KAYIT_DOSYASI, "w", encoding="utf-8") as f:
        for zorluk in ["Kolay", "Orta", "Zor"]:
            deger = rekorlar[zorluk] if rekorlar[zorluk] is not None else "-"
            f.write(f"REKOR|{zorluk}|{deger}\n")
        f.writelines(mevcut_satirlar)


def skor_panosunu_goster(rekorlar):
    print("\n--- EN IYI REKORLAR (AZ DENEME) ---")
    for zorluk in ["Kolay", "Orta", "Zor"]:
        deger = rekorlar[zorluk]
        durum = f"{deger} deneme" if deger is not None else "Henuz rekor yok"
        print(f"  * {zorluk:<6}: {durum}")

    son_turlar = son_turlari_yukle(limit=5)
    print("\n--- SON 5 TUR ---")
    if not son_turlar:
        print("  Henuz kayitli tur bulunmuyor.")
    else:
        for kayit in reversed(son_turlar):
            parcalar = kayit.split("|")
            if len(parcalar) == 5:
                _, zorluk, sonuc, deneme_kismi, sifre_kismi = parcalar
                deneme_no = deneme_kismi.split(":")[1]
                sifre_no = sifre_kismi.split(":")[1]
                print(f"  * [{zorluk}] {sonuc} | {deneme_no} deneme | Sifre: {sifre_no}")


def ayni_basamak_sayisi(tahmin_str, gizli_str):
    if len(tahmin_str) != len(gizli_str):
        return None
    return sum(1 for t, g in zip(tahmin_str, gizli_str) if t == g)


def sayi_bilgisi_ver(gizli_sifre):
    gizli_str = str(gizli_sifre)
    tek_cift = "CIFT" if gizli_sifre % 2 == 0 else "TEK"
    rakam_toplami = sum(int(r) for r in gizli_str)
    ilk_rakam = int(gizli_str[0])
    son_rakam = int(gizli_str[-1])

    print(f"Sayi Bilgisi: Gizli sayi {tek_cift} bir sayidir ve rakamlari toplami {rakam_toplami}'dir.")
    ilk_rakam_ifadesi = (
        "1 ile 4 arasi (1 ve 4 dahil)"
        if ilk_rakam <= 4
        else "5 ile 9 arasi (5 ve 9 dahil)"
    )
    print(
        f"Ek Ipucu: Ilk rakam {ilk_rakam_ifadesi}, "
        f"son rakam {'cift' if son_rakam % 2 == 0 else 'tek'}."
    )


def son_iki_hak_ipucu(gizli_sifre):
    gizli_str = str(gizli_sifre)
    if len(gizli_str) == 4:
        if gizli_sifre in OZEL_4_BASAMAK_IPUCLARI:
            print(f"Ozel 4 Basamak Ipucu (Son 2 Hak): {OZEL_4_BASAMAK_IPUCLARI[gizli_sifre]}")
        else:
            ilk_iki_toplam = int(gizli_str[0]) + int(gizli_str[1])
            son_iki_toplam = int(gizli_str[2]) + int(gizli_str[3])
            print(
                f"Ozel 4 Basamak Ipucu (Son 2 Hak): Ilk iki rakamin toplami {ilk_iki_toplam}, "
                f"son iki rakamin toplami {son_iki_toplam}."
            )
    else:
        print(f"Kritik Ipucu (Son 2 Hak): Sayinin ilk basamagi '{gizli_str[0]}' ile basliyor.")
        if len(gizli_str) in (6, 8):
            son_iki_sayi = int(gizli_str[-2:])
            if asal_mi(son_iki_sayi):
                print(
                    f"Ek Son 2 Hak Ipucu ({len(gizli_str)} Basamak): "
                    "Son iki basamagin olusturdugu sayi ASAL SAYIDIR."
                )
            else:
                bolen = kucuk_bolen_bul(son_iki_sayi)
                if bolen is not None:
                    print(
                        f"Ek Son 2 Hak Ipucu ({len(gizli_str)} Basamak): "
                        f"Son iki basamagin olusturdugu sayi ASAL DEGILDIR ve {bolen} sayisina tam bolunur."
                    )
                else:
                    print(
                        f"Ek Son 2 Hak Ipucu ({len(gizli_str)} Basamak): "
                        "Son iki basamagin olusturdugu sayi ASAL DEGILDIR."
                    )


def zorluk_sec():
    print("\n=== ZORLUK SEVIYELERI ===")
    print("1 - Kolay (4 basamakli sayi - 7 hak)")
    print("2 - Orta  (6 basamakli sayi - 9 hak)")
    print("3 - Zor   (8 basamakli sayi - 11 hak)")

    while True:
        secim = input("Secimin (1 / 2 / 3): ").strip()
        if secim == "1":
            return "Kolay", 1000, 9999, 7
        elif secim == "2":
            return "Orta", 100000, 999999, 9
        elif secim == "3":
            return "Zor", 10000000, 99999999, 11
        else:
            print("Gecersiz secim! Lutfen 1, 2 veya 3 gir.")


def bir_tur_oyna(rekorlar):
    zorluk_adi, min_sayi, max_sayi, kalan_hak = zorluk_sec()
    gizli_sifre = random.randint(min_sayi, max_sayi)
    gizli_str = str(gizli_sifre)
    basamak_adedi = len(gizli_str)
    yapilan_deneme = 0

    rekor_metni = f"{rekorlar[zorluk_adi]}. deneme" if rekorlar[zorluk_adi] is not None else "Henuz yok"
    print(f"\n[{zorluk_adi}] seviyesi basladi! ({basamak_adedi} basamakli | En iyi rekor: {rekor_metni})")
    sayi_bilgisi_ver(gizli_sifre)

    while kalan_hak > 0:
        girdi = input(f"\nKalan hak: {kalan_hak} | Tahminin: ").strip()

        if not girdi.isdigit():
            print("Lutfen sadece rakamlardan olusan bir sayi gir (hakkin dusmedi).")
            continue

        tahmin = int(girdi)
        yapilan_deneme += 1
        kalan_hak -= 1

        if tahmin == gizli_sifre:
            print(f"\nTebrikler! {yapilan_deneme}. denemede gizli sifreyi ({gizli_sifre}) buldun!")
            eski_rekor = rekorlar[zorluk_adi]
            if eski_rekor is None or yapilan_deneme < eski_rekor:
                rekorlar[zorluk_adi] = yapilan_deneme
                rekorlari_guncelle(rekorlar)
                print(f"YENI REKOR! [{zorluk_adi}] seviyesinde en iyi skorun artik {yapilan_deneme} deneme.")
            gecmis_kaydet(f"TUR|{zorluk_adi}|KAZANDI|Deneme:{yapilan_deneme}|Sifre:{gizli_sifre}")
            return

        yon = "BUYUK" if tahmin < gizli_sifre else "KUCUK"
        eslesme = ayni_basamak_sayisi(girdi, gizli_str)

        if eslesme is not None:
            print(f"Ipucu: Daha {yon} bir sayi dene | Ayni basamakta {eslesme}/{basamak_adedi} rakam dogru yerde.")
        else:
            print(
                f"Ipucu: Daha {yon} bir sayi dene "
                f"(Not: Gizli sifre {basamak_adedi} basamakli, sen {len(girdi)} basamak girdin)."
            )

        if kalan_hak == 2:
            son_iki_hak_ipucu(gizli_sifre)

    print(f"\nHakkin bitti! Gizli sifre {gizli_sifre} idi.")
    gecmis_kaydet(f"TUR|{zorluk_adi}|KAYBETTI|Deneme:{yapilan_deneme}|Sifre:{gizli_sifre}")


def main():
    print("=== SIFRE COZME OYUNUNA HOS GELDIN ===")
    rekorlar = rekorlari_yukle()
    skor_panosunu_goster(rekorlar)

    while True:
        bir_tur_oyna(rekorlar)
        while True:
            tekrar = input("\nTekrar oynamak ister misin? (e/h): ").strip().lower()
            if tekrar in ["e", "evet"]:
                skor_panosunu_goster(rekorlar)
                break
            elif tekrar in ["h", "hayir", "hayır"]:
                skor_panosunu_goster(rekorlar)
                print(f"\nGorusmek uzere! Kayitlarin '{KAYIT_DOSYASI}' dosyasina kaydedildi.")
                return
            else:
                print("Lutfen 'e' veya 'h' yaz.")


if __name__ == "__main__":
    main()
