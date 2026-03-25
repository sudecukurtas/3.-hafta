import csv
import matplotlib.pyplot as plt

# Verileri okumak için listeler hazırlıyoruz
yas = []
kilo = []

try:
    with open('data.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            yas.append(float(row['Yas']))
            kilo.append(float(row['Kilo']))
except Exception as e:
    print(f"Dosya okuma hatası: {e}")
    print("data.csv dosyasının aynı klasörde olduğundan emin olun.")
    exit(1)

# 1 satır, 3 sütunluk bir figür oluşturuyoruz
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))

# Yaş için histogram (Normal Dağılım)
ax1.hist(yas, bins=20, color='skyblue', edgecolor='black')
ax1.set_title('Yaş Dağılımı')
ax1.set_xlabel('Yaş')
ax1.set_ylabel('Frekans')

# Kilo için histogram (Normal Dağılım)
ax2.hist(kilo, bins=20, color='lightgreen', edgecolor='black')
ax2.set_title('Kilo Dağılımı')
ax2.set_xlabel('Kilo')
ax2.set_ylabel('Frekans')

# Yaş ve Kilo ilişkisini gösteren saçılım grafiği
ax3.scatter(yas, kilo, alpha=0.6, color='coral')
ax3.set_title('Yaş - Kilo İlişkisi')
ax3.set_xlabel('Yaş')
ax3.set_ylabel('Kilo')

# Grafikleri düzenli yerleştirme
plt.tight_layout()

# Grafiği bir resim olarak kaydetme
plt.savefig('dagilim_grafikleri.png')
print("Grafikler başarıyla çizildi ve 'dagilim_grafikleri.png' olarak dosyaya kaydedildi.")

# Ekranda gösterme (çalıştırılan ortamda pencere açar)
plt.show()
