#!/usr/bin/env python3
"""
Тестовый скрипт для проверки всех возможностей Text-to-Speech программы
"""

import os
import sys
import subprocess
from pathlib import Path

def run_test(test_name, command, expected_files=None):
    """Запускает тест и проверяет результат"""
    print(f"\n🧪 Тест: {test_name}")
    print("-" * 40)
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
        
        if result.returncode == 0:
            print(f"✅ {test_name} - УСПЕШНО")
            
            if expected_files:
                for file_path in expected_files:
                    if Path(file_path).exists():
                        print(f"   ✅ Файл {file_path} создан")
                    else:
                        print(f"   ❌ Файл {file_path} не найден")
            
            return True
        else:
            print(f"❌ {test_name} - ОШИБКА")
            print(f"   Ошибка: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"⏰ {test_name} - ТАЙМАУТ")
        return False
    except Exception as e:
        print(f"❌ {test_name} - ИСКЛЮЧЕНИЕ: {e}")
        return False

def test_file_creation():
    """Тестирует создание файлов"""
    print("\n📁 Тестирование создания файлов:")
    
    files_to_check = [
        "quick_start.py",
        "setup_and_run.py", 
        "simple_tts.py",
        "text_to_speech_app.py",
        "text_to_speech_client.py",
        "input.txt",
        "demo.txt",
        "requirements.txt",
        "README.md"
    ]
    
    all_exist = True
    for file_path in files_to_check:
        if Path(file_path).exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path}")
            all_exist = False
    
    return all_exist

def test_virtual_environment():
    """Тестирует виртуальное окружение"""
    print("\n🐍 Тестирование виртуального окружения:")
    
    venv_path = Path(".venv")
    if venv_path.exists():
        print("✅ Виртуальное окружение существует")
        
        # Проверяем Python в виртуальном окружении
        python_path = venv_path / "bin" / "python"
        if python_path.exists():
            print("✅ Python в виртуальном окружении найден")
            return True
        else:
            print("❌ Python в виртуальном окружении не найден")
            return False
    else:
        print("❌ Виртуальное окружение не существует")
        return False

def test_dependencies():
    """Тестирует установку зависимостей"""
    print("\n📦 Тестирование зависимостей:")
    
    try:
        # Проверяем импорт основных модулей
        import flask
        print("✅ Flask установлен")
        
        import gtts
        print("✅ gTTS установлен")
        
        import requests
        print("✅ requests установлен")
        
        return True
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        return False

def test_simple_tts():
    """Тестирует простую версию TTS"""
    return run_test(
        "Простая версия TTS",
        "python3 simple_tts.py demo.txt ru",
        ["output/speech_part_01_*.mp3"]
    )

def test_quick_start():
    """Тестирует быстрый запуск"""
    return run_test(
        "Быстрый запуск",
        "python3 quick_start.py"
    )

def main():
    """Основная функция тестирования"""
    print("🧪 Тестирование Text-to-Speech программы")
    print("=" * 50)
    
    tests = [
        ("Создание файлов", test_file_creation),
        ("Виртуальное окружение", test_virtual_environment),
        ("Зависимости", test_dependencies),
        ("Простая версия TTS", test_simple_tts),
        ("Быстрый запуск", test_quick_start)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        if test_func():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Результаты тестирования:")
    print(f"✅ Пройдено: {passed}/{total}")
    print(f"❌ Провалено: {total - passed}/{total}")
    
    if passed == total:
        print("🎉 Все тесты пройдены успешно!")
        print("🚀 Программа готова к использованию")
    else:
        print("⚠️  Некоторые тесты провалены")
        print("💡 Проверьте настройку окружения")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 