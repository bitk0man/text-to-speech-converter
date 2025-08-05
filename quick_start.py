#!/usr/bin/env python3
"""
Быстрый запуск Text-to-Speech программы
Автоматически настраивает окружение и запускает простую версию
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

def run_tts(python_path):
    """Запускает TTS программу"""
    print("\n🎵 Запуск Text-to-Speech...")
    print("=" * 40)
    
    # Проверяем наличие файла input.txt
    if not Path("input.txt").exists():
        print("❌ Файл input.txt не найден")
        print("💡 Создайте файл input.txt с текстом для преобразования")
        return False
    
    # Запускаем скрипт
    print("🔄 Преобразование текста в речь...")
    success, stdout, stderr = run_command(f"{python_path} simple_tts.py input.txt ru", check=False)
    
    if success:
        print("\n✅ Преобразование завершено успешно!")
        print("📁 Файлы сохранены в папке 'output'")
        return True
    else:
        print(f"\n❌ Ошибка выполнения: {stderr}")
        return False

def main():
    """Основная функция"""
    print("🚀 Quick Start Text-to-Speech")
    print("=" * 40)
    
    # Настраиваем окружение
    python_path = setup_environment()
    if not python_path:
        print("❌ Не удалось настроить окружение")
        return False
    
    # Запускаем TTS
    return run_tts(python_path)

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