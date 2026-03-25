import csv
import random

def generate_data(filename='data.csv', num_rows=500):
    # Parametreler (Kurgusal veteriner kliniği senaryosuna uygun)
    age_mean = 5.0
    age_std_dev = 2.0
    
    weight_base_mean = 15.0  # Temel kilo
    weight_age_factor = 1.0  # Yaş başına kilo artışı (korelasyon)
    weight_std_dev = 3.0
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Yas', 'Kilo'])
        
        for i in range(1, num_rows + 1):
            # Yaş için normal dağılım
            age = round(random.gauss(age_mean, age_std_dev), 1)
            # Yaş 0 veya eksi olamayacağı için sınırlandırma
            if age < 0.1:
                age = 0.1
                
            # Kilo için normal dağılım (Yaş ile korelasyonlu)
            weight = round(random.gauss(weight_base_mean + (age * weight_age_factor), weight_std_dev), 1)
            if weight < 0.5:
                weight = 0.5
                
            writer.writerow([i, age, weight])

if __name__ == "__main__":
    generate_data('data.csv', 500)
    print("500 satırlık rastgele veri 'data.csv' dosyasına başarıyla üretildi.")
