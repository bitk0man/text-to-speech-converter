#!/usr/bin/env python3
"""
Демонстрационный скрипт для Text-to-Speech программы
Показывает все возможности и создает примеры
"""

import os
import sys
from pathlib import Path

def create_demo_text():
    """Создает демонстрационный текст"""
    demo_text = """Привет! Это демонстрация программы Text-to-Speech.

Программа может преобразовывать любой текст в речь на разных языках. 
Она автоматически разбивает длинные тексты на части для лучшего качества.

Поддерживаемые языки:
- Русский (ru)
- Английский (en) 
- Испанский (es)
- Французский (fr)
- Немецкий (de)
- Итальянский (it)
- Португальский (pt)
- Японский (ja)
- Корейский (ko)
- Китайский (zh)

Вы можете использовать эту программу для:
• Создания аудиокниг
• Озвучивания презентаций
• Помощи людям с нарушениями зрения
• Изучения языков
• Создания подкастов

Наслаждайтесь использованием!"""
    
    with open("demo.txt", "w", encoding="utf-8") as f:
        f.write(demo_text)
    
    print("📝 Создан демонстрационный файл demo.txt")

def show_features():
    """Показывает возможности программы"""
    print("\n🎵 Возможности Text-to-Speech программы:")
    print("=" * 50)
    print("✅ Автоматическая настройка виртуального окружения")
    print("✅ Установка всех зависимостей")
    print("✅ Поддержка множества языков")
    print("✅ Автоматическое разбиение длинных текстов")
    print("✅ Сохранение целостности предложений")
    print("✅ Поддержка различных кодировок файлов")
    print("✅ Прогресс-индикатор обработки")
    print("✅ Обработка ошибок и таймаутов")
    print("✅ Автоматическая очистка временных файлов")
    print("✅ Простой и серверный режимы работы")

def show_usage_examples():
    """Показывает примеры использования"""
    print("\n📚 Примеры использования:")
    print("=" * 50)
    
    print("1. Быстрый запуск:")
    print("   python3 quick_start.py")
    
    print("\n2. Интерактивный режим:")
    print("   python3 setup_and_run.py")
    
    print("\n3. Простая версия:")
    print("   python3 simple_tts.py input.txt ru")
    
    print("\n4. Серверная версия:")
    print("   python3 text_to_speech_app.py")
    print("   python3 text_to_speech_client.py")

def show_file_structure():
    """Показывает структуру файлов"""
    print("\n📁 Структура проекта:")
    print("=" * 50)
    
    files = [
        ("quick_start.py", "🚀 Быстрый запуск (рекомендуется)"),
        ("setup_and_run.py", "⚙️ Интерактивная настройка"),
        ("simple_tts.py", "🎵 Простая версия без сервера"),
        ("text_to_speech_app.py", "🌐 Flask сервер"),
        ("text_to_speech_client.py", "📡 Клиент для сервера"),
        ("input.txt", "📝 Пример текста"),
        ("demo.txt", "🎭 Демонстрационный текст"),
        ("requirements.txt", "📦 Зависимости"),
        ("README.md", "📖 Документация"),
        ("output/", "📁 Папка с результатами")
    ]
    
    for file_name, description in files:
        if Path(file_name).exists():
            print(f"✅ {file_name:<25} - {description}")
        else:
            print(f"❌ {file_name:<25} - {description}")

def main():
    """Основная функция демонстрации"""
    print("🎭 Демонстрация Text-to-Speech программы")
    print("=" * 50)
    
    # Создаем демонстрационный текст
    create_demo_text()
    
    # Показываем возможности
    show_features()
    
    # Показываем примеры использования
    show_usage_examples()
    
    # Показываем структуру файлов
    show_file_structure()
    
    print("\n🎉 Демонстрация завершена!")
    print("💡 Для запуска используйте: python3 quick_start.py")

if __name__ == "__main__":
    main() 