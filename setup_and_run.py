#!/usr/bin/env python3
"""
Универсальный скрипт для настройки и запуска Text-to-Speech программы
Автоматически создает виртуальное окружение, устанавливает зависимости и запускает программу
"""

import os
import sys
import subprocess
import platform
import venv
from pathlib import Path

def run_command(command, shell=True, check=True):
    """Выполняет команду и возвращает результат"""
    try:
        result = subprocess.run(command, shell=shell, check=check, 
                              capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, e.stdout, e.stderr

def create_virtual_environment():
    """Создает виртуальное окружение если его нет"""
    venv_path = Path(".venv")
    
    if not venv_path.exists():
        print("🔧 Создание виртуального окружения...")
        try:
            venv.create(".venv", with_pip=True)
            print("✅ Виртуальное окружение создано")
            return True
        except Exception as e:
            print(f"❌ Ошибка создания виртуального окружения: {e}")
            return False
    else:
        print("✅ Виртуальное окружение уже существует")
        return True

def get_venv_python():
    """Возвращает путь к Python в виртуальном окружении"""
    system = platform.system()
    
    if system == "Windows":
        return ".venv\\Scripts\\python.exe"
    else:
        return ".venv/bin/python"

def get_venv_pip():
    """Возвращает путь к pip в виртуальном окружении"""
    system = platform.system()
    
    if system == "Windows":
        return ".venv\\Scripts\\pip.exe"
    else:
        return ".venv/bin/pip"

def install_dependencies():
    """Устанавливает необходимые зависимости"""
    pip_path = get_venv_pip()
    
    print("📦 Установка зависимостей...")
    
    dependencies = [
        "flask==2.3.3",
        "gtts==2.4.0", 
        "requests==2.31.0"
    ]
    
    for dep in dependencies:
        print(f"   Устанавливаю {dep}...")
        success, stdout, stderr = run_command(f"{pip_path} install {dep}")
        if success:
            print(f"   ✅ {dep} установлен")
        else:
            print(f"   ❌ Ошибка установки {dep}: {stderr}")
            return False
    
    print("✅ Все зависимости установлены")
    return True

def check_python_version():
    """Проверяет версию Python"""
    python_path = get_venv_python()
    success, stdout, stderr = run_command(f"{python_path} --version")
    
    if success:
        version = stdout.strip()
        print(f"🐍 {version}")
        return True
    else:
        print(f"❌ Ошибка проверки версии Python: {stderr}")
        return False

def run_simple_tts():
    """Запускает простую версию TTS"""
    python_path = get_venv_python()
    
    print("\n🎵 Запуск простой версии Text-to-Speech...")
    print("=" * 50)
    
    # Проверяем наличие файла input.txt
    if not Path("input.txt").exists():
        print("❌ Файл input.txt не найден")
        print("💡 Создайте файл input.txt с текстом для преобразования")
        return False
    
    # Запускаем скрипт
    success, stdout, stderr = run_command(f"{python_path} simple_tts.py input.txt ru", check=False)
    
    if success:
        print("✅ Программа завершена успешно")
        return True
    else:
        print(f"❌ Ошибка выполнения: {stderr}")
        return False

def run_server_mode():
    """Запускает серверную версию"""
    python_path = get_venv_python()
    
    print("\n🚀 Запуск серверной версии...")
    print("=" * 50)
    print("📍 Сервер будет доступен по адресу: http://127.0.0.1:5001")
    print("⏹️  Для остановки сервера нажмите Ctrl+C")
    print("-" * 50)
    
    try:
        # Запускаем сервер в интерактивном режиме
        subprocess.run(f"{python_path} text_to_speech_app.py", shell=True)
    except KeyboardInterrupt:
        print("\n🛑 Сервер остановлен")
        return True
    except Exception as e:
        print(f"❌ Ошибка запуска сервера: {e}")
        return False

def show_menu():
    """Показывает меню выбора режима"""
    print("\n🎵 Text-to-Speech Converter")
    print("=" * 40)
    print("Выберите режим работы:")
    print("1. Простая версия (без сервера)")
    print("2. Серверная версия")
    print("3. Только установка зависимостей")
    print("4. Выход")
    
    while True:
        choice = input("\nВведите номер (1-4): ").strip()
        
        if choice == "1":
            return run_simple_tts()
        elif choice == "2":
            return run_server_mode()
        elif choice == "3":
            return install_dependencies()
        elif choice == "4":
            print("👋 До свидания!")
            return True
        else:
            print("❌ Неверный выбор. Попробуйте снова.")

def main():
    """Основная функция"""
    print("🔧 Настройка Text-to-Speech программы...")
    print("=" * 50)
    
    # Проверяем наличие Python
    if not run_command("python3 --version", check=False)[0]:
        print("❌ Python3 не найден. Убедитесь, что Python установлен.")
        return False
    
    # Создаем виртуальное окружение
    if not create_virtual_environment():
        return False
    
    # Проверяем версию Python в виртуальном окружении
    if not check_python_version():
        return False
    
    # Устанавливаем зависимости
    if not install_dependencies():
        return False
    
    # Показываем меню
    return show_menu()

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