#!/usr/bin/env python3
"""
Obsidian Memory Sync - Hermes için
Obsidian vault'undaki kritik bilgileri memory'e senkronize eder
"""

import os
import re
import sys

# Obsidian dosyası yolu
VAULT_PATH = r"C:\Users\EMRE\Documents\Obsidian-Hermes\kutuphane.md"

def read_obsidian_header(filepath):
    """Obsidian dosyasının başlıklarını okur"""
    if not os.path.exists(filepath):
        print(f"Hata: {filepath} bulunamıyor")
        return None
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    return content

def extract_sections(content):
    """Başlıklardan ilgili bölümleri çıkarır"""
    sections = {}
    
    # Kullanıcı Profili
    match = re.search(r'## KULLANICI.*?## (.*?)(?:\n## |\Z)', content, re.DOTALL)
    if match:
        sections['user'] = match.group(0)[:500]  # İlk 500 karakter
    
    # AI Konfigürasyonları  
    match = re.search(r'## DEEP AI.*?## (.*?)(?:\n## |\Z)', content, re.DOTALL)
    if match:
        sections['deepai'] = match.group(0)[:300]
    
    # Projeler
    match = re.search(r'## SAĞLAM PROJELER.*?## (.*?)(?:\n## |\Z)', content, re.DOTALL)
    if match:
        sections['projects'] = match.group(0)[:500]
    
    return sections

def build_memory_summary(sections):
    """Memory'e uygun kısa özet oluşturur"""
    lines = []
    
    lines.append("## Obsidian Sync")
    lines.append("- User: EMRE, AI ile ilgileniyor, 'cnm' kullanır")
    lines.append("- DeepAI: 358 karakter JWT (eyJ2Ij...), aktif")
    lines.append("- 9Router: ücretsiz (free mode), config.yaml provider: custom:omniroute")
    lines.append("- Projects: KOR, OYS, Otopilot, Nezha, Gelirler korunuyor")
    lines.append("- Obsidian: kutuphane.md - tüm detaylar")
    
    return "\n".join(lines)

def main():
    content = read_obsidian_header(VAULT_PATH)
    if not content:
        return 1
    
    sections = extract_sections(content)
    memory_text = build_memory_summary(sections)
    
    print("Obsidian Sync Output:")
    print(memory_text)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())