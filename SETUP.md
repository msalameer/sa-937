# 📋 دليل التثبيت والإعداد - sa-937

## المتطلبات الأساسية

### نظام التشغيل
- macOS 10.14 (Mojave) أو أحدث
- الإصدارات الموصى بها: Monterey أو أحدث

### البرامج المطلوبة
1. **Final Cut Pro** 10.4.1 أو أحدث
   - تنزيل من App Store
   - تأكد من تحديثه للإصدار الأخير

2. **Python** 3.8 أو أحدث
   ```bash
   # تحقق من الإصدار
   python3 --version
   
   # أو تثبيت من Homebrew
   brew install python3
   ```

3. **Xcode Command Line Tools**
   ```bash
   xcode-select --install
   ```

4. **Git** (للاستنساخ)
   ```bash
   brew install git
   ```

## خطوات التثبيت

### الخطوة 1: استنساخ المستودع
```bash
git clone https://github.com/msalameer/sa-937.git
cd sa-937
```

### الخطوة 2: إنشاء بيئة Python افتراضية (اختياري لكن موصى به)
```bash
python3 -m venv venv
source venv/bin/activate
```

### الخطوة 3: تثبيت المتطلبات
```bash
pip3 install -r requirements.txt
```

### الخطوة 4: جعل السكريبتات قابلة للتنفيذ
```bash
chmod +x scripts/bash/*.sh
chmod +x scripts/applescript/*.scpt
```

### الخطوة 5: الإعدادات الأولية
```bash
# نسخ ملف الإعدادات النموذجي
cp config/settings.json.example config/settings.json

# تحرير الإعدادات حسب احتياجاتك
nano config/settings.json
```

## إعدادات Final Cut Pro

### تفعيل AppleScript
1. افتح **System Preferences** → **Security & Privacy**
2. انقر على **Accessibility**
3. أضف Terminal و IDE المفضل لديك إلى القائمة
4. أضف **Final Cut Pro** إلى القائمة

### إنشاء مجلدات المشروع
```bash
# أنشئ هيكل المجلدات
mkdir -p ~/FCP_Workspace/footage
mkdir -p ~/FCP_Workspace/exports
mkdir -p ~/FCP_Workspace/projects
mkdir -p ~/FCP_Workspace/temp
```

## التحقق من التثبيت

```bash
# اختبر Python
python3 -c "import sys; print(f'Python {sys.version}')"

# اختبر المتطلبات
pip3 show pyyaml xmltodict

# اختبر الوصول إلى AppleScript
osascript -e 'tell application "Finder" to activate'
```

## حل المشاكل الشائعة

### مشكلة: "permission denied" عند تشغيل السكريبتات
**الحل:**
```bash
chmod +x scripts/bash/*.sh
```

### مشكلة: "AppleScript permission denied"
**الحل:**
1. افتح System Preferences → Security & Privacy → Accessibility
2. أضف Terminal و Final Cut Pro

### مشكلة: "Final Cut Pro not found"
**الحل:**
```bash
# تحقق من وجود Final Cut Pro
open -a "Final Cut Pro"
```

### مشكلة: "ModuleNotFoundError" عند تشغيل Python
**الحل:**
```bash
# تأكد من تثبيت المتطلبات
pip3 install -r requirements.txt

# أو في بيئة افتراضية
source venv/bin/activate
pip install -r requirements.txt
```

## الخطوة التالية

بعد إكمال التثبيت، انظر إلى:
- [QUICK_START.md](QUICK_START.md) - للبدء السريع
- [examples/](examples/) - للأمثلة العملية

---
**تم التحديث:** يوليو 2026