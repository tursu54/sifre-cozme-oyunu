# Şifre Çözme Oyunu

Bu proje, Python ile geliştirilmiş; farklı zorluk seviyeleri, dinamik ipuçları, tekrar oynama döngüsü ve yerel skor/rekor kaydı sunan bir sayı tahmin oyunudur.

## Proje Ne Yapar?
- **Zorluk Seviyeleri ve Haklar:** Kolay (4 basamaklı sayı, 7 hak), Orta (6 basamaklı sayı, 9 hak) ve Zor (8 basamaklı sayı, 11 hak) seçenekleri sunar.
- **Sayı Bilgisi ve İpuçları:** Tur başında gizli sayının tek/çift durumunu, rakamları toplamını ile ilk ve son rakama dair ipuçlarını verir. Her tahminde büyük/küçük yönlendirmesi yapar ve aynı basamak sayısındaki tahminlerde doğru yerde bulunan rakam adedini gösterir.
- **Son 2 Hak İpuçları:** Kalan hak 2'ye indiğinde 4 basamaklı sayılarda özel ipuçları; 6 ve 8 basamaklı sayılarda ilk basamak bilgisinin yanı sıra son iki basamağın asal olup olmadığını veya bölünebildiği sayıyı belirtir.
- **Skor ve Rekor Kaydı:** En iyi deneme rekorlarını ve son oynanan turları ekranda gösterir; tüm geçmişi `skor_kaydi.txt` dosyasına kaydeder. Oyun sonunda tekrar oynama seçeneği sunar.

## Nasıl Çalıştırılır?
Bilgisayarınızda Python kurulu olmalıdır.

1. `main.py` dosyasının bulunduğu klasöre gidin.
2. Terminal/Komut İstemi üzerinden şu komutu çalıştırın:
   ```bash
   python main.py

## Geliştirme Sürecinde Yapay Zeka Kullanımı
Bu projenin geliştirme sürecinde **Gemini** yapay zeka asistanından destek alınmıştır. Oyun mekaniklerinin kurgulanması, ipucu ve rekor/dosya kayıt fonksiyonlarının yazılması, karşılaşılan hataların ayıklanması ve kullanıcı geri bildirimlerine göre zorluk/ipucu dengelerinin iyileştirilmesi aşamalarında yapay zeka ile birlikte çalışılmış; üretilen kodlar çalıştırılarak test edilmiş ve doğrulanmıştır.
