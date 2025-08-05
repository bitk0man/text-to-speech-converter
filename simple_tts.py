#!/usr/bin/env python3
"""
Простой скрипт для преобразования текста в речь
Использует Google Text-to-Speech API
"""

from gtts import gTTS
import os
import sys
from pathlib import Path

def read_text_from_file(file_path):
    """Читает текст из файла с поддержкой различных кодировок"""
    encodings = ['utf-8', 'cp1251', 'latin-1']
    
    for encoding in encodings:
        try:
            with open(file_path, 'r', encoding=encoding) as file:
                return file.read().strip()
        except UnicodeDecodeError:
            continue
        except FileNotFoundError:
            print(f"❌ Файл {file_path} не найден")
            return None
    
    print(f"❌ Не удалось прочитать файл {file_path} с любой из кодировок")
    return None

def split_text(text, max_length=150):
    """Делит текст на части, сохраняя целостность предложений"""
    if len(text) <= max_length:
        return [text]
    
    parts = []
    current_part = ""
    
    # Разбиваем по предложениям
    sentences = text.replace('!', '.\n').replace('?', '.\n').replace('.', '.\n').split('\n')
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
            
        # Если предложение слишком длинное, разбиваем по словам
        if len(sentence) > max_length:
            words = sentence.split()
            for word in words:
                if len(current_part) + len(word) + 1 <= max_length:
                    current_part += (word + " ")
                else:
                    if current_part:
                        parts.append(current_part.strip())
                    current_part = word + " "
        else:
            if len(current_part) + len(sentence) + 1 <= max_length:
                current_part += sentence + " "
            else:
                if current_part:
                    parts.append(current_part.strip())
                current_part = sentence + " "
    
    if current_part:
        parts.append(current_part.strip())
    
    return parts

def convert_text_to_speech(text, language='ru', output_dir='output'):
    """Конвертирует текст в речь"""
    # Создаем директорию для выходных файлов
    Path(output_dir).mkdir(exist_ok=True)
    
    # Разбиваем текст на части
    text_parts = split_text(text)
    total_parts = len(text_parts)
    
    print(f"📝 Текст разбит на {total_parts} частей")
    print(f"🌍 Язык: {language}")
    print(f"📁 Файлы будут сохранены в папку: {output_dir}")
    print("-" * 50)
    
    successful_conversions = 0
    
    for i, part in enumerate(text_parts, 1):
        print(f"🔄 Обработка части {i}/{total_parts}...")
        
        try:
            # Создаем TTS объект
            tts = gTTS(text=part, lang=language, slow=False)
            
            # Генерируем имя файла
            import time
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            output_file = os.path.join(output_dir, f"speech_part_{i:02d}_{timestamp}.mp3")
            
            # Сохраняем файл
            tts.save(output_file)
            
            print(f"✅ Часть {i} сохранена как {output_file}")
            successful_conversions += 1
            
        except Exception as e:
            print(f"❌ Ошибка при обработке части {i}: {e}")
    
    print("-" * 50)
    print(f"🎉 Обработка завершена!")
    print(f"✅ Успешно обработано: {successful_conversions}/{total_parts} частей")
    
    if successful_conversions > 0:
        print(f"📁 Файлы сохранены в папке: {output_dir}")
    
    return successful_conversions > 0

def main():
    print("🎵 Simple Text-to-Speech Converter")
    print("=" * 40)
    
    # Запрашиваем файл
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = input("📁 Введите путь к файлу с текстом (или нажмите Enter для input.txt): ").strip()
        if not input_file:
            input_file = "input.txt"
    
    # Читаем текст
    text = read_text_from_file(input_file)
    if not text:
        return
    
    print(f"📖 Прочитано {len(text)} символов")
    
    # Запрашиваем язык
    if len(sys.argv) > 2:
        language = sys.argv[2]
    else:
        language = input("🌍 Введите код языка (или нажмите Enter для русского): ").strip()
        if not language:
            language = 'ru'
    
    # Конвертируем
    success = convert_text_to_speech(text, language)
    
    if success:
        print("\n🎉 Преобразование завершено успешно!")
    else:
        print("\n❌ Произошли ошибки при преобразовании")

if __name__ == "__main__":
    main() 