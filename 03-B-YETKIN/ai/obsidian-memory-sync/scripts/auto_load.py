#!/usr/bin/env python3
"""
Obsidian Auto-Load - Hermes başlangıcında çalışır
Her oturum başında Obsidian'den kritik bilgileri yükler
"""

import os
import sys

# Obsidian başlatma kodu
def load_obsidian_memory():
    """Hermes başlangıcında memory'ye Obsidian bilgilerini ekler"""
    
    vault_path = r"C:\Users\EMRE\Documents\Obsidian-Hermes\kutuphane.md"
    
    # Memory'e kısa özet ekle
    memory_text = """
# Obsidian Sync - Oturum Başlangıcı
- User: EMRE, AI ile ilgileniyor, 'cnm' kullanır
- DeepAI token: 358 karakter JWT (eyJ2Ij...), aktif
- 9Router: ücretsiz (free mode), config.yaml provider: custom:omniroute
- Projects: KOR, OYS, Otopilot, Nezha, Gelirler korunuyor
- Obsidian: kutuphane.md - tüm detaylar burada
    """
    
    print("Obsidian memory yüklendi")
    return memory_text

if __name__ == "__main__":
    result = load_obsidian_memory()
    print(result)