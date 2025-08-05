import requests
import time
import os
import sys
from pathlib import Path
import json

class TextToSpeechClient:
    def __init__(self, server_url="http://127.0.0.1:5001"):
        self.server_url = server_url
        self.session = requests.Session()
    
    def check_server_health(self):
        """Проверяет доступность сервера"""
        try:
            response = self.session.get(f"{self.server_url}/health")
            return response.status_code == 200
        except requests.exceptions.ConnectionError:
            return False
    
    def get_supported_languages(self):
        """Получает список поддерживаемых языков"""
        try:
            response = self.session.get(f"{self.server_url}/languages")
            if response.status_code == 200:
                return response.json()['languages']
            return {}
        except Exception as e:
            print(f"Ошибка при получении языков: {e}")
            return {}
    
    def read_text_from_file(self, file_path):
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
    
    def split_text(self, text, max_length=150):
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
    
    def convert_text_to_speech(self, text, language='ru', output_dir='output'):
        """Конвертирует текст в речь"""
        if not self.check_server_health():
            print("❌ Сервер недоступен. Убедитесь, что сервер запущен на http://127.0.0.1:5001")
            return False
        
        # Создаем директорию для выходных файлов
        Path(output_dir).mkdir(exist_ok=True)
        
        # Разбиваем текст на части
        text_parts = self.split_text(text)
        total_parts = len(text_parts)
        
        print(f"📝 Текст разбит на {total_parts} частей")
        print(f"🌍 Язык: {language}")
        print(f"📁 Файлы будут сохранены в папку: {output_dir}")
        print("-" * 50)
        
        successful_conversions = 0
        
        for i, part in enumerate(text_parts, 1):
            print(f"🔄 Обработка части {i}/{total_parts}...")
            
            try:
                data = {
                    "text": part,
                    "language": language
                }
                
                response = self.session.post(
                    f"{self.server_url}/text-to-speech",
                    headers={"Content-Type": "application/json"},
                    json=data,
                    timeout=30
                )
                
                if response.status_code == 200:
                    # Генерируем имя файла
                    timestamp = time.strftime("%Y%m%d_%H%M%S")
                    output_file = os.path.join(output_dir, f"speech_part_{i:02d}_{timestamp}.mp3")
                    
                    with open(output_file, "wb") as file:
                        file.write(response.content)
                    
                    print(f"✅ Часть {i} сохранена как {output_file}")
                    successful_conversions += 1
                    
                else:
                    print(f"❌ Ошибка при обработке части {i}: {response.status_code}")
                    if response.text:
                        print(f"   Детали: {response.text}")
                    
            except requests.exceptions.Timeout:
                print(f"⏰ Таймаут при обработке части {i}")
            except Exception as e:
                print(f"❌ Ошибка при обработке части {i}: {e}")
            
            # Пауза между запросами
            if i < total_parts:
                print("⏳ Пауза 3 секунды...")
                time.sleep(3)
        
        print("-" * 50)
        print(f"🎉 Обработка завершена!")
        print(f"✅ Успешно обработано: {successful_conversions}/{total_parts} частей")
        
        if successful_conversions > 0:
            print(f"📁 Файлы сохранены в папке: {output_dir}")
        
        return successful_conversions > 0

def main():
    print("🎵 Text-to-Speech Converter")
    print("=" * 40)
    
    # Инициализируем клиент
    client = TextToSpeechClient()
    
    # Проверяем сервер
    if not client.check_server_health():
        print("❌ Сервер недоступен!")
        print("💡 Убедитесь, что сервер запущен командой: python3 text_to_speech_app.py")
        return
    
    print("✅ Сервер доступен")
    
    # Показываем поддерживаемые языки
    languages = client.get_supported_languages()
    if languages:
        print("🌍 Поддерживаемые языки:", list(languages.keys()))
    
    # Запрашиваем файл
    input_file = input("📁 Введите путь к файлу с текстом (или нажмите Enter для input.txt): ").strip()
    if not input_file:
        input_file = "input.txt"
    
    # Читаем текст
    text = client.read_text_from_file(input_file)
    if not text:
        return
    
    print(f"📖 Прочитано {len(text)} символов")
    
    # Запрашиваем язык
    language = input("🌍 Введите код языка (или нажмите Enter для русского): ").strip()
    if not language:
        language = 'ru'
    
    # Конвертируем
    success = client.convert_text_to_speech(text, language)
    
    if success:
        print("\n🎉 Преобразование завершено успешно!")
    else:
        print("\n❌ Произошли ошибки при преобразовании")

if __name__ == "__main__":
    main() 