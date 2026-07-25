# 🚀 دليل البدء السريع - sa-937

## أول تشغيل

### 1. تشغيل سير العمل الكامل
```bash
cd sa-937
./scripts/bash/fcp-workflow.sh --help
```

### 2. تشغيل مثال بسيط
```bash
# أنشئ مجلد الاختبار
mkdir -p test-footage
# انسخ بعض مقاطع الفيديو إليه
# ثم اتبع أحد الأمثلة أدناه
```

## أمثلة عملية

### مثال 1: استيراد المقاطع
```bash
./scripts/bash/batch-import.sh \
  --input ./test-footage \
  --project "My Project" \
  --organize
```

### مثال 2: تصدير لـ YouTube
```bash
./scripts/bash/fcp-workflow.sh \
  --input ./footage \
  --output ./exports/youtube \
  --format youtube-1080p \
  --add-subtitles
```

### مثال 3: إنتاج إعلان 30 ثانية
```bash
./scripts/bash/fcp-workflow.sh \
  --input ./footage/ads \
  --output ./exports/ads-30s \
  --duration 30 \
  --template ads-30s
```

### مثال 4: معالجة دفعية
```bash
./scripts/bash/batch-processor.sh \
  --input ./bulk-footage \
  --output ./bulk-exports \
  --template instagram \
  --threads 4
```

## استخدام Python مباشرة

### البرنامج الرئيسي
```bash
python3 scripts/python/main.py \
  --input ./footage \
  --output ./exports \
  --format youtube
```

### منظم الملفات
```bash
python3 scripts/python/file_organizer.py \
  --folder ./footage \
  --organize-by date
```

## المتغيرات والإعدادات

### متغيرات البيئة
```bash
# تعيين المسارات
export FCP_INPUT=~/FCP_Workspace/footage
export FCP_OUTPUT=~/FCP_Workspace/exports
export FCP_PROJECTS=~/FCP_Workspace/projects

# ثم شغل السكريبتات
./scripts/bash/fcp-workflow.sh --auto
```

## الخطوات التفصيلية لـ YouTube

### 1️⃣ استيراد المقاطع
```bash
./scripts/bash/batch-import.sh \
  --input ./youtube-footage \
  --organize
```

### 2️⃣ تطبيق المؤثرات (عبر Final Cut Pro)
- افتح المشروع في Final Cut Pro
- طبق المؤثرات يدويا أو انتظر السكريبت التلقائي

### 3️⃣ إضافة الترجمات
```bash
python3 scripts/python/main.py \
  --action add-subtitles \
  --project "My Project" \
  --language ar
```

### 4️⃣ التصدير
```bash
./scripts/bash/batch-export.sh \
  --project "My Project" \
  --format youtube-1080p \
  --output ./exports/youtube
```

## الخطوات التفصيلية للإعلانات

### 1️⃣ إعداد القالب
```bash
./scripts/bash/fcp-workflow.sh \
  --template ads-30s \
  --duration 30
```

### 2️⃣ استيراد الأصول
```bash
./scripts/bash/batch-import.sh \
  --input ./ad-footage \
  --duration 30
```

### 3️⃣ إضافة الشعار والعلامة التجارية
```bash
python3 scripts/python/main.py \
  --action add-branding \
  --logo ./branding/logo.png \
  --position top-right
```

### 4️⃣ التصدير
```bash
./scripts/bash/batch-export.sh \
  --format ads-30s \
  --output ./exports/ads
```

## المراقبة والسجلات

### عرض السجلات الحية
```bash
tail -f logs/fcp-workflow.log
```

### مراقبة العمليات
```bash
./scripts/bash/monitor.sh --watch
```

## نصائح سريعة

✅ **أفضل الممارسات:**
- استخدم `--threads 4` للمعالجة الدفعية على أجهزة قوية
- احفظ الإعدادات في `config/settings.json` لعدم تكرارها
- استخدم `--dry-run` لاختبار قبل التنفيذ
- تحقق من السجلات عند حدوث أخطاء

⚠️ **ملاحظات مهمة:**
- تأكد من إغلاق Final Cut Pro قبل تشغيل بعض السكريبتات
- استخدم مسارات مطلقة بدلا من المسارات النسبية
- احفظ نسخة احتياطية من مشاريعك

## الخطوة التالية

- [examples/youtube-example.md](examples/youtube-example.md) - مثال YouTube مفصل
- [examples/ads-example.md](examples/ads-example.md) - مثال الإعلانات مفصل
- [docs/API.md](docs/API.md) - توثيق API كاملة

---
**آخر تحديث:** يوليو 2026