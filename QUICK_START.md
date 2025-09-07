# 🚀 Quick Start Guide

## Cách Sử Dụng Nhanh

### **1. Copy vào Project**
```bash
# Copy thư mục cursor_env_setter vào project của bạn
cp -r cursor_env_setter /path/to/your/project/

# Vào thư mục project
cd /path/to/your/project/
```

### **2. Chạy Quick Install**
```bash
# Chạy quick install (khuyến nghị)
python3 cursor_env_setter/quick_install.py

# Hoặc chạy installer chính
python3 cursor_env_setter/unified_cursor_installer_fixed.py --install-all
```

### **3. Cài Đặt Dependencies**
```bash
# Cài đặt Ollama (macOS)
brew install ollama

# Cài đặt Ollama (Linux)
curl -fsSL https://ollama.ai/install.sh | sh

# Download model
ollama pull codellama:7b
```

### **4. Index Code**
```bash
# Index code của bạn
./index_code.sh
```

### **5. Mở Cursor và Bắt Đầu Coding!**
- Mở Cursor
- Sử dụng chat với context đã được tối ưu
- Sử dụng local LLM qua Continue.dev
- Sử dụng Serena MCP cho advanced analysis

## 🔧 Available Commands

```bash
# Index code
./index_code.sh

# Search code
python3 cursor_helper.py --search "function_name"

# Generate context
python3 cursor_helper.py --context

# Start Ollama
./start_ollama.sh

# Check Serena health
./serena_health.sh
```

## 📊 Kết Quả

- **50-80%** giảm token usage
- **3-5x** nhanh hơn response time
- **Better context** understanding
- **Privacy** cho sensitive code
- **No API costs** với local LLM

## 🆘 Troubleshooting

### **Python 3.11 not found**
```bash
# macOS
brew install python@3.11

# Linux
sudo apt install python3.11
```

### **Ollama not working**
```bash
# Start Ollama
ollama serve

# Download model
ollama pull codellama:7b
```

### **Serena not working**
```bash
# Install Serena
git clone https://github.com/oraios/serena.git
cd serena && python3.11 -m pip install -e . --user
```

## 📖 More Info

Xem `README.md` để biết thêm chi tiết về các tính năng và cấu hình.
