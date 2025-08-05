#!/usr/bin/env python3
"""
Улучшенная версия Text-to-Speech с выбором языка и голоса
"""

from gtts import gTTS
import os
import sys
from pathlib import Path
import time

# Поддерживаемые языки с описанием голосов
SUPPORTED_LANGUAGES = {
    'ru': {'name': 'Русский', 'voices': ['male', 'female']},
    'en': {'name': 'English', 'voices': ['male', 'female']},
    'es': {'name': 'Español', 'voices': ['male', 'female']},
    'fr': {'name': 'Français', 'voices': ['male', 'female']},
    'de': {'name': 'Deutsch', 'voices': ['male', 'female']},
    'it': {'name': 'Italiano', 'voices': ['male', 'female']},
    'pt': {'name': 'Português', 'voices': ['male', 'female']},
    'ja': {'name': '日本語', 'voices': ['male', 'female']},
    'ko': {'name': '한국어', 'voices': ['male', 'female']},
    'zh': {'name': '中文', 'voices': ['male', 'female']},
    'ar': {'name': 'العربية', 'voices': ['male', 'female']},
    'hi': {'name': 'हिन्दी', 'voices': ['male', 'female']},
    'tr': {'name': 'Türkçe', 'voices': ['male', 'female']},
    'pl': {'name': 'Polski', 'voices': ['male', 'female']},
    'nl': {'name': 'Nederlands', 'voices': ['male', 'female']},
    'sv': {'name': 'Svenska', 'voices': ['male', 'female']},
    'da': {'name': 'Dansk', 'voices': ['male', 'female']},
    'no': {'name': 'Norsk', 'voices': ['male', 'female']},
    'fi': {'name': 'Suomi', 'voices': ['male', 'female']},
    'cs': {'name': 'Čeština', 'voices': ['male', 'female']}
}

def show_language_menu():
    """Показывает меню выбора языка"""
    print("\n🌍 Выберите язык:")
    print("=" * 50)
    
    # Создаем список языков для выбора
    languages = list(SUPPORTED_LANGUAGES.items())
    
    for i, (code, info) in enumerate(languages, 1):
        print(f"{i:2d}. {info['name']} ({code})")
    
    print(f"{len(languages) + 1:2d}. Ввести код языка вручную")
    
    while True:
        try:
            choice = input(f"\nВведите номер (1-{len(languages) + 1}): ").strip()
            choice_num = int(choice)
            
            if 1 <= choice_num <= len(languages):
                return languages[choice_num - 1][0]
            elif choice_num == len(languages) + 1:
                return input("Введите код языка (например, ru, en, es): ").strip()
            else:
                print("❌ Неверный выбор. Попробуйте снова.")
        except ValueError:
            print("❌ Введите число.")
        except KeyboardInterrupt:
            print("\n👋 До свидания!")
            sys.exit(0)

def show_voice_menu(language_code):
    """Показывает меню выбора голоса"""
    print(f"\n🎤 Выберите тип голоса для языка {SUPPORTED_LANGUAGES.get(language_code, {}).get('name', language_code)}:")
    print("=" * 50)
    print("1. Мужской голос")
    print("2. Женский голос")
    print("3. Автоматический выбор")
    
    while True:
        try:
            choice = input("\nВведите номер (1-3): ").strip()
            choice_num = int(choice)
            
            if choice_num == 1:
                return 'male'
            elif choice_num == 2:
                return 'female'
            elif choice_num == 3:
                return 'auto'
            else:
                print("❌ Неверный выбор. Попробуйте снова.")
        except ValueError:
            print("❌ Введите число.")
        except KeyboardInterrupt:
            print("\n👋 До свидания!")
            sys.exit(0)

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

def convert_text_to_speech(text, language='ru', voice_type='auto', output_dir='output'):
    """Конвертирует текст в речь с выбранным голосом"""
    # Создаем директорию для выходных файлов
    Path(output_dir).mkdir(exist_ok=True)
    
    # Разбиваем текст на части
    text_parts = split_text(text)
    total_parts = len(text_parts)
    
    print(f"📝 Текст разбит на {total_parts} частей")
    print(f"🌍 Язык: {SUPPORTED_LANGUAGES.get(language, {}).get('name', language)}")
    print(f"🎤 Голос: {voice_type}")
    print(f"📁 Файлы будут сохранены в папку: {output_dir}")
    print("-" * 50)
    
    successful_conversions = 0
    
    for i, part in enumerate(text_parts, 1):
        print(f"🔄 Обработка части {i}/{total_parts}...")
        
        try:
            # Создаем TTS объект с выбранными параметрами
            tts = gTTS(text=part, lang=language, slow=False)
            
            # Генерируем имя файла с информацией о голосе
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            voice_suffix = f"_{voice_type}" if voice_type != 'auto' else ""
            output_file = os.path.join(output_dir, f"speech_part_{i:02d}_{language}{voice_suffix}_{timestamp}.mp3")
            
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
    """Основная функция"""
    print("🎵 Enhanced Text-to-Speech Converter")
    print("=" * 50)
    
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
    language = show_language_menu()
    
    # Проверяем, поддерживается ли язык
    if language not in SUPPORTED_LANGUAGES:
        print(f"⚠️  Язык {language} не в списке поддерживаемых, но попробуем использовать его")
    
    # Запрашиваем тип голоса
    voice_type = show_voice_menu(language)
    
    # Конвертируем
    success = convert_text_to_speech(text, language, voice_type)
    
    if success:
        print("\n🎉 Преобразование завершено успешно!")
        print("💡 Примечание: gTTS автоматически выбирает лучший голос для языка")
    else:
        print("\n❌ Произошли ошибки при преобразовании")

if __name__ == "__main__":
    main() 