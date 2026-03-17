#!/usr/bin/env python3
"""
有声书网站 - Web 版
支持上传文件、输入文本、选择声音和感情配置
"""

import asyncio
import edge_tts
import os
import re
import uuid
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import threading

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = './uploads'
app.config['OUTPUT_FOLDER'] = './outputs'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB

# 确保目录存在
Path(app.config['UPLOAD_FOLDER']).mkdir(parents=True, exist_ok=True)
Path(app.config['OUTPUT_FOLDER']).mkdir(parents=True, exist_ok=True)

# 语音配置
VOICES = {
    "xiaoxiao": {
        "id": "zh-CN-XiaoxiaoNeural",
        "name": "晓晓",
        "gender": "女声",
        "style": "温柔自然",
        "styles": ["general", "assistant", "chat", "customerservice", "narration-professional", "newscast"]
    },
    "xiaoyi": {
        "id": "zh-CN-XiaoyiNeural",
        "name": "晓伊",
        "gender": "女声",
        "style": "活泼轻快",
        "styles": ["general", "assistant"]
    },
    "yunjian": {
        "id": "zh-CN-YunjianNeural",
        "name": "云健",
        "gender": "男声",
        "style": "沉稳大气",
        "styles": ["general", "narration-professional"]
    },
    "yunxi": {
        "id": "zh-CN-YunxiNeural",
        "name": "云希",
        "gender": "男声",
        "style": "年轻活力",
        "styles": ["general", "assistant", "narration-relaxed"]
    },
    "xiaochen": {
        "id": "zh-CN-XiaochenNeural",
        "name": "晓晨",
        "gender": "女声",
        "style": "成熟知性",
        "styles": ["general"]
    },
    "xiaohan": {
        "id": "zh-CN-XiaohanNeural",
        "name": "晓涵",
        "gender": "女声",
        "style": "知性优雅",
        "styles": ["general", "assistant"]
    }
}

# 感情风格映射
STYLE_DESCRIPTIONS = {
    "general": "通用",
    "assistant": "助手",
    "chat": "聊天",
    "customerservice": "客服",
    "narration-professional": "专业讲述",
    "narration-relaxed": "轻松讲述",
    "newscast": "新闻播报"
}

# 任务状态存储
tasks = {}


def clean_text(text: str) -> str:
    """清理文本"""
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', text)
    return text.strip()


def split_text(text: str, max_chars: int = 1000) -> list[str]:
    """分割长文本"""
    sentences = re.split(r'([。！？.!?])', text)
    chunks = []
    current_chunk = ""
    
    for i in range(0, len(sentences), 2):
        sentence = sentences[i]
        if i + 1 < len(sentences):
            sentence += sentences[i + 1]
        
        if len(current_chunk) + len(sentence) <= max_chars:
            current_chunk += sentence
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = sentence
    
    if current_chunk:
        chunks.append(current_chunk.strip())
    
    return chunks


async def generate_speech(text: str, output_path: str, voice_id: str, style: str = "general", rate: str = "+0%", pitch: str = "+0Hz"):
    """生成语音"""
    # 构建 SSML（支持感情风格）
    if style and style != "general":
        ssml = f'''<speak xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" version="1.0">
            <voice name="{voice_id}">
                <mstts:express-as style="{style}">
                    {text}
                </mstts:express-as>
            </voice>
        </speak>'''
        communicate = edge_tts.Communicate(ssml, voice_id, rate=rate, pitch=pitch)
    else:
        communicate = edge_tts.Communicate(text, voice_id, rate=rate, pitch=pitch)
    
    await communicate.save(output_path)


async def process_audiobook(task_id: str, text: str, voice_key: str, style: str, rate: str, pitch: str):
    """处理有声书生成"""
    try:
        tasks[task_id]['status'] = 'processing'
        tasks[task_id]['progress'] = 0
        
        voice_id = VOICES[voice_key]['id']
        chunks = split_text(text)
        total = len(chunks)
        
        output_dir = Path(app.config['OUTPUT_FOLDER']) / task_id
        output_dir.mkdir(parents=True, exist_ok=True)
        
        chunk_files = []
        for i, chunk in enumerate(chunks):
            chunk_file = output_dir / f"chunk_{i:04d}.mp3"
            await generate_speech(chunk, str(chunk_file), voice_id, style, rate, pitch)
            chunk_files.append(chunk_file)
            tasks[task_id]['progress'] = int((i + 1) / total * 100)
        
        # 合并音频
        if len(chunk_files) > 1:
            import subprocess
            combined_file = Path(app.config['OUTPUT_FOLDER']) / f"{task_id}.mp3"
            list_file = output_dir / "filelist.txt"
            
            with open(list_file, "w") as f:
                for file in chunk_files:
                    f.write(f"file '{file.absolute()}'\n")
            
            cmd = [
                "ffmpeg", "-y", "-f", "concat", "-safe", "0",
                "-i", str(list_file),
                "-acodec", "copy",
                str(combined_file)
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            
            # 清理临时文件
            for f in output_dir.iterdir():
                f.unlink()
            output_dir.rmdir()
            
            tasks[task_id]['output'] = str(combined_file)
        else:
            # 单段直接移动
            final_file = Path(app.config['OUTPUT_FOLDER']) / f"{task_id}.mp3"
            chunk_files[0].rename(final_file)
            tasks[task_id]['output'] = str(final_file)
        
        tasks[task_id]['status'] = 'completed'
        tasks[task_id]['progress'] = 100
        
    except Exception as e:
        tasks[task_id]['status'] = 'failed'
        tasks[task_id]['error'] = str(e)


@app.route('/')
def index():
    return render_template('index.html', voices=VOICES, styles=STYLE_DESCRIPTIONS)


@app.route('/api/voices')
def get_voices():
    return jsonify(VOICES)


@app.route('/api/generate', methods=['POST'])
def generate():
    data = request.json
    text = data.get('text', '').strip()
    voice_key = data.get('voice', 'xiaoxiao')
    style = data.get('style', 'general')
    rate = data.get('rate', '+0%')
    pitch = data.get('pitch', '+0Hz')
    
    if not text:
        return jsonify({'error': '文本不能为空'}), 400
    
    if voice_key not in VOICES:
        return jsonify({'error': '无效的语音选择'}), 400
    
    task_id = str(uuid.uuid4())
    tasks[task_id] = {
        'id': task_id,
        'status': 'pending',
        'progress': 0,
        'created_at': threading.current_thread().name
    }
    
    # 异步处理
    def run_async():
        asyncio.run(process_audiobook(task_id, text, voice_key, style, rate, pitch))
    
    thread = threading.Thread(target=run_async)
    thread.start()
    
    return jsonify({'task_id': task_id})


@app.route('/api/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({'error': '没有文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '文件名为空'}), 400
    
    if file:
        filename = secure_filename(file.filename)
        filepath = Path(app.config['UPLOAD_FOLDER']) / filename
        file.save(filepath)
        
        # 读取文本内容
        try:
            text = filepath.read_text(encoding='utf-8')
            # 删除上传的文件
            filepath.unlink()
            return jsonify({'text': text})
        except Exception as e:
            return jsonify({'error': f'读取文件失败: {str(e)}'}), 400


@app.route('/api/status/<task_id>')
def get_status(task_id):
    if task_id not in tasks:
        return jsonify({'error': '任务不存在'}), 404
    return jsonify(tasks[task_id])


@app.route('/api/download/<task_id>')
def download(task_id):
    if task_id not in tasks:
        return jsonify({'error': '任务不存在'}), 404
    
    task = tasks[task_id]
    if task['status'] != 'completed':
        return jsonify({'error': '任务尚未完成'}), 400
    
    if 'output' not in task:
        return jsonify({'error': '输出文件不存在'}), 404
    
    return send_file(task['output'], as_attachment=True, download_name=f"audiobook_{task_id}.mp3")


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)