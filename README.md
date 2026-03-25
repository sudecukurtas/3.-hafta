# Rastgele Veri Seti Üretimi ve Görselleştirme

Bu proje, 500 satırlık rastgele ancak **normal dağılıma** uygun (çan eğrisi) bir hayvan veri seti oluşturur ve bunu Python `matplotlib` kütüphanesi kullanarak görselleştirir. 

## Veri Setinin Kurgusu (Senaryo)
Bu veri seti, kurgusal bir veteriner kliniğinde veya barınakta kayıt altına alınan orta boyutlu bir hayvan popülasyonunu (örneğin orta boy bir köpek ırkı) temsil etmektedir. Analizlerde kullanılan değişkenler ve birimleri şunlardır:

* **Yaş (Yıl):** Hayvanların yaşını ifade eder. Popülasyonun yaş ortalaması yaklaşık 5 yıl olacak şekilde doğal bir çan eğrisi (normal dağılım) yapısıyla üretilmiştir.
* **Kilo (kg):** Hayvanların vücut ağırlığını kilogram cinsinden gösterir. Ortalama 20 kg civarında dağılım gösterir. Biyolojik gerçekçiliği yansıtması adına yaş ile kilo arasında simüle edilmiş hafif pozitif bir korelasyon mevcuttur (daha yaşlı hayvanların ortalamada çok hafif daha ağır olması eğilimi).

## Dosyalar:
- `veri_uretici.py`: Rastgele normal dağılımlı verileri kurgusal parametrelere göre baştan yaratan ve `data.csv` isimli bir tablo olarak kaydeden Python betiğidir.
- `data.csv`: Üretilen rastgele verileri içeren CSV dosyası. (Her `veri_uretici.py` çalıştırıldığında yeniden üretilir.)
- `gorsel.py`: Verileri CSV dosyasından okuyup 3 farklı referans tablosu (Dağılımlar ve Saçılım Grafiği) halinde ekrana çizdiren ve resim (.png) olarak kaydeden Python betiği.

## Nasıl Çalıştırılır?

Projeyi kendi bilgisayarınızdaki veya Github'a attıktan sonra başka bilgisayarlardaki Python ortamlarında çalıştırmak için:

1. Önce veri setini rastgele oluşturacak olan üretici kodu çalıştırın (isteğe bağlı):
   ```bash
   python veri_uretici.py
   ```
2. (Opsiyonel) Eğer bilgisayarda çizim kütüphanesi yüklü değilse yükleyin:
   ```bash
   pip install matplotlib
   ```
3. Daha sonra veriyi analiz edip görselleştirmek için çizim betiğini çalıştırın:
   ```bash
   python gorsel.py
   ```
