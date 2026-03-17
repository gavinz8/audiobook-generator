# 🎙️ AI 有声书生成器

> 用自然语言指挥 AI，30 分钟从想法到产品！

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-3.0+-cyan.svg)](https://tailwindcss.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## ✨ 项目亮点

**核心特色**：全程用自然语言指挥 AI 开发，零代码手写，30 分钟完成现代化 Web 应用！

**开发方式对比**：

| 方式 | 开发时间 | 代码量 | 工作量 |
|------|---------|--------|--------|
| 传统开发 | 5-7 天 | 1300+ 行 | 查文档、写代码、调试 |
| **OpenClaw + AI** | **30 分钟** | **1300+ 行** | **说 3 句话** |

---

## 🚀 功能特性

### 📖 双输入方式
- 📝 **直接输入** - 粘贴或输入文本
- 📁 **文件上传** - 支持 TXT 格式，拖拽上传

### 🎙️ 6 种中文语音

| 名称 | 性别 | 风格 | 适用场景 |
|------|------|------|----------|
| 晓晓 | 女声 | 温柔自然 | 小说、散文 |
| 晓伊 | 女声 | 活泼轻快 | 儿童读物 |
| 云健 | 男声 | 沉稳大气 | 商业书籍 |
| 云希 | 男声 | 年轻活力 | 科技文章 |
| 晓晨 | 女声 | 成熟知性 | 文学作品 |
| 晓涵 | 女声 | 知性优雅 | 教育内容 |

### 🎭 6 种感情风格
- **通用** - 标准朗读
- **助手** - 亲切友好
- **聊天** - 轻松自然
- **客服** - 专业礼貌
- **专业讲述** - 权威稳重
- **新闻播报** - 清晰正式

### ⚙️ 高级设置
- **语速调节** - -50% 到 +50%
- **音调调节** - -50Hz 到 +50Hz

### 📊 实时反馈
- 进度条显示生成进度
- 在线预览播放
- 一键下载 MP3

---

## 📸 界面预览

![界面预览](https://via.placeholder.com/800x500/667eea/ffffff?text=AI+Audiobook+Generator+Preview)

**设计特点**：
- 🎨 紫色渐变主题（#d946ef → #a21caf）
- 💎 玻璃拟态 Header
- 📱 响应式布局（移动端友好）
- ✨ 微交互动画（hover、点击反馈）

---

## 🛠️ 技术栈

### 后端
- **Flask** - Python Web 框架
- **Edge TTS** - 微软 Edge 浏览器 TTS 服务
- **FFmpeg** - 音频合并处理

### 前端
- **Tailwind CSS** - 实用类优先 CSS 框架
- **Lucide Icons** - 现代图标库
- **Inter + Noto Sans SC** - 优化字体组合

### 设计
- **SuperDesign** - 设计系统

---

## 📦 快速开始

### 环境要求
- Python 3.8+
- FFmpeg

### 1. 克隆仓库

```bash
git clone https://github.com/gavinz8/audiobook-generator.git
cd audiobook-generator
```

### 2. 创建虚拟环境

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 运行应用

```bash
python app.py
```

访问 http://127.0.0.1:5000

---

## 💻 命令行工具

项目还包含命令行版本，位于 `scripts/` 目录（需单独下载）：

```bash
# 查看可用语音
python scripts/audiobook.py --list-voices

# 生成有声书
python scripts/audiobook.py input.txt -v xiaoxiao -o ./output

# 指定语音和语速
python scripts/audiobook.py input.txt -v yunjian -r "+10%"
```

---

## 🎯 使用场景

- 📚 **读书学习** - 把电子书变成有声书，通勤时听
- 🎓 **教育内容** - 制作课程音频，方便学生复习
- 📰 **新闻资讯** - 将文章转换为语音，解放双眼
- ♿ **无障碍阅读** - 帮助视障人士获取文字内容
- 🎨 **内容创作** - 为视频配音，制作播客

---

## 🔮 未来规划

- [ ] 支持 PDF、EPUB 格式
- [ ] 长文本分章节下载
- [ ] 历史记录功能
- [ ] 更多语言支持（英文、日文等）
- [ ] 云存储和分享功能
- [ ] 部署到云服务器

---

## 🤝 贡献指南

欢迎提交 Issue 和 PR！

1. Fork 本仓库
2. 创建分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

---

## 📄 许可证

MIT License

---

## 🙏 致谢

- [Edge TTS](https://github.com/rany2/edge-tts) - 提供高质量 TTS 服务
- [Tailwind CSS](https://tailwindcss.com) - 优秀的 CSS 框架
- [Lucide Icons](https://lucide.dev) - 精美的图标库

---

## 💬 关于这个项目

这个项目展示了 **AI 辅助开发** 的强大能力：

> 开发者只需要用自然语言描述需求，AI 就能自动完成技术选型、代码编写、调试优化、界面设计等全部工作。

**传统开发 vs AI 辅助开发**：
- 传统：查文档 → 写代码 → 调试 → 修 bug → 设计 UI（5-7 天）
- AI 辅助：说 3 句话 → AI 自动完成（30 分钟）

这就是未来的开发方式！

---

**Made with ❤️ by [gavinz8](https://github.com/gavinz8)**

如果这个项目对你有帮助，请给个 ⭐ Star！
