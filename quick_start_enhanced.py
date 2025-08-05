#!/usr/bin/env python3
"""
Улучшенный быстрый запуск Text-to-Speech с выбором языка и голоса
"""

import os
import sys
import subprocess
import platform
import venv
from pathlib import Path

# Поддерживаемые языки
SUPPORTED_LANGUAGES = {
    'ru': 'Русский',
    'en': 'English',
    'es': 'Español',
    'fr': 'Français',
    'de': 'Deutsch',
    'it': 'Italiano',
    'pt': 'Português',
    'ja': '日本語',
    'ko': '한국어',
    'zh': '中文',
    'ar': 'العربية',
    'hi': 'हिन्दी',
    'tr': 'Türkçe',
    'pl': 'Polski',
    'nl': 'Nederlands',
    'sv': 'Svenska',
    'da': 'Dansk',
    'no': 'Norsk',
    'fi': 'Suomi',
    'cs': 'Čeština'
}

def run_command(command, shell=True, check=True):
    """Выполняет команду и возвращает результат"""
    try:
        result = subprocess.run(command, shell=shell, check=check, 
                              capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, e.stdout, e.stderr

def setup_environment():
    """Настраивает виртуальное окружение и зависимости"""
    print("🔧 Настройка окружения...")
    
    # Создаем виртуальное окружение если его нет
    venv_path = Path(".venv")
    if not venv_path.exists():
        print("📦 Создание виртуального окружения...")
        try:
            venv.create(".venv", with_pip=True)
            print("✅ Виртуальное окружение создано")
        except Exception as e:
            print(f"❌ Ошибка создания виртуального окружения: {e}")
            return False
    
    # Определяем пути для виртуального окружения
    system = platform.system()
    if system == "Windows":
        python_path = ".venv\\Scripts\\python.exe"
        pip_path = ".venv\\Scripts\\pip.exe"
    else:
        python_path = ".venv/bin/python"
        pip_path = ".venv/bin/pip"
    
    # Устанавливаем зависимости
    print("📦 Установка зависимостей...")
    dependencies = ["flask==2.3.3", "gtts==2.4.0", "requests==2.31.0"]
    
    for dep in dependencies:
        print(f"   Устанавливаю {dep}...")
        success, stdout, stderr = run_command(f"{pip_path} install {dep}")
        if not success:
            print(f"   ❌ Ошибка установки {dep}: {stderr}")
            return False
        print(f"   ✅ {dep} установлен")
    
    print("✅ Окружение настроено")
    return python_path

def show_language_menu():
    """Показывает меню выбора языка"""
    print("\n🌍 Выберите язык:")
    print("=" * 50)
    
    # Создаем список языков для выбора
    languages = list(SUPPORTED_LANGUAGES.items())
    
    for i, (code, name) in enumerate(languages, 1):
        print(f"{i:2d}. {name} ({code})")
    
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
    language_name = SUPPORTED_LANGUAGES.get(language_code, language_code)
    print(f"\n🎤 Выберите тип голоса для языка {language_name}:")
    print("=" * 50)
    print("1. Мужской голос")
    print("2. Женский голос")
    print("3. Автоматический выбор (рекомендуется)")
    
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

def run_enhanced_tts(python_path):
    """Запускает улучшенную TTS программу"""
    print("\n🎵 Запуск Enhanced Text-to-Speech...")
    print("=" * 50)
    
    # Проверяем наличие файла input.txt
    if not Path("input.txt").exists():
        print("❌ Файл input.txt не найден")
        print("💡 Создайте файл input.txt с текстом для преобразования")
        return False
    
    # Запрашиваем язык
    language = show_language_menu()
    
    # Запрашиваем тип голоса
    voice_type = show_voice_menu(language)
    
    print(f"\n🎯 Настройки:")
    print(f"   🌍 Язык: {SUPPORTED_LANGUAGES.get(language, language)}")
    print(f"   🎤 Голос: {voice_type}")
    print(f"   📁 Файл: input.txt")
    
    # Запускаем скрипт
    print("\n🔄 Преобразование текста в речь...")
    success, stdout, stderr = run_command(f"{python_path} enhanced_tts.py input.txt", check=False)
    
    if success:
        print("\n✅ Преобразование завершено успешно!")
        print("📁 Файлы сохранены в папке 'output'")
        return True
    else:
        print(f"\n❌ Ошибка выполнения: {stderr}")
        return False

def main():
    """Основная функция"""
    print("🚀 Enhanced Quick Start Text-to-Speech")
    print("=" * 50)
    
    # Настраиваем окружение
    python_path = setup_environment()
    if not python_path:
        print("❌ Не удалось настроить окружение")
        return
    
    # Запускаем TTS
    return run_enhanced_tts(python_path)

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n🛑 Программа прервана пользователем")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Неожиданная ошибка: {e}")
        sys.exit(1) 