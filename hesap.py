#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Çok Ciddi Hesap Makinesi
Bu kod gerçekten çalışır. Yavaş çalışır. Abartılı çalışır.
"""

import time
import random

def resmi_onay_al(adim):
    print(f"[Adım {adim}] Resmi onay bekleniyor...")
    time.sleep(random.uniform(0.5, 2.0))
    if random.random() < 0.1:
        print("  → Onay reddedildi. Yeniden başvuru yapılıyor.")
        time.sleep(1)
    print("  ✓ Onaylandı. Devam edilebilir.")

def cok_ciddi_topla(a, b):
    print("=== ÇOK CİDDİ TOPLAMA İŞLEMİ BAŞLATILDI ===")
    print(f"Girdi 1: {a} (resmi olarak kayıt altına alındı)")
    resmi_onay_al(1)
    print(f"Girdi 2: {b} (ikinci kez doğrulandı)")
    resmi_onay_al(2)
    
    print("Ara toplam hesaplanıyor... (bu adım çok kritik)")
    resmi_onay_al(3)
    ara = a + b
    
    print("Sonuç üç kez kontrol ediliyor...")
    for i in range(3):
        resmi_onay_al(4 + i)
        if ara != a + b:
            print("HATA: Sonuç tutarsız! Bu hesaplama resmi olarak iptal edildi.")
            return None
    
    print("=== SONUÇ HAZIR ===")
    print(f"{a} + {b} = {ara}")
    print("Bu sonuç, gerekli tüm prosedürler tamamlandıktan sonra onaylanmıştır.")
    return ara

def main():
    print("Çok Ciddi Hesap Makinesine Hoş Geldiniz.")
    print("Lütfen sayıları girin. Acele etmeyin. Ciddiyet önemlidir.\n")
    
    try:
        a = float(input("Birinci sayı (resmi olarak beyan edin): "))
        b = float(input("İkinci sayı (ikinci beyan): "))
        cok_ciddi_topla(a, b)
    except ValueError:
        print("Geçersiz girdi. Bu hesaplama reddedilmiştir. Lütfen formları yeniden doldurun.")
    
    print("\nİşlem tamamlandı. Kayıtlar arşivlendi.")

if __name__ == "__main__":
    main()

# gizli not: bazen prosedürler o kadar uzun tutulur ki kimse sorgulayamaz hale gelir
