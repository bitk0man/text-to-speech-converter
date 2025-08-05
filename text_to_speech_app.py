from flask import Flask, request, jsonify, send_file
from gtts import gTTS
import os
import tempfile
import logging
from datetime import datetime

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Поддерживаемые языки
SUPPORTED_LANGUAGES = {
    'ru': 'russian',
    'en': 'english',
    'es': 'spanish',
    'fr': 'french',
    'de': 'german',
    'it': 'italian',
    'pt': 'portuguese',
    'ja': 'japanese',
    'ko': 'korean',
    'zh': 'chinese'
}

@app.route('/text-to-speech', methods=['POST'])
def text_to_speech():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        text = data.get('text', '')
        language = data.get('language', 'ru')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        if language not in SUPPORTED_LANGUAGES:
            return jsonify({'error': f'Unsupported language. Supported: {list(SUPPORTED_LANGUAGES.keys())}'}), 400
        
        # Создаем временный файл
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as temp_file:
            output_file = temp_file.name
        
        try:
            # Создаем TTS объект
            tts = gTTS(text=text, lang=language, slow=False)
            tts.save(output_file)
            
            logger.info(f"Successfully converted text to speech. Language: {language}, Text length: {len(text)}")
            
            return send_file(
                output_file,
                as_attachment=True,
                download_name=f"speech_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3",
                mimetype='audio/mpeg'
            )
            
        except Exception as e:
            logger.error(f"Error in TTS conversion: {str(e)}")
            return jsonify({'error': f'TTS conversion failed: {str(e)}'}), 500
            
        finally:
            # Удаляем временный файл после отправки
            if os.path.exists(output_file):
                os.unlink(output_file)
                
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'service': 'text-to-speech'})

@app.route('/languages', methods=['GET'])
def get_supported_languages():
    return jsonify({'languages': SUPPORTED_LANGUAGES})

if __name__ == "__main__":
    print("🚀 Запуск сервера Text-to-Speech...")
    print("📍 Сервер будет доступен по адресу: http://127.0.0.1:5001")
    print("📝 Поддерживаемые языки:", list(SUPPORTED_LANGUAGES.keys()))
    print("⏹️  Для остановки сервера нажмите Ctrl+C")
    print("-" * 50)
    
    app.run(host='127.0.0.1', port=5001, debug=True) 