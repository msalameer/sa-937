# 📢 مثال عملي: إنتاج إعلان احترافي 30 ثانية

## الهدف
إنتاج إعلان احترافي مدته 30 ثانية بدقة 1080p مع شعار العلامة التجارية.

## المتطلبات
- مقاطع فيديو للإعلان
- شعار العلامة التجارية (PNG/SVG)
- موسيقى الإعلان
- نص الإعلان/الرسالة

## الخطوات

### 1️⃣ التحضير
```bash
mkdir -p ~/Ad-Campaign/footage
mkdir -p ~/Ad-Campaign/exports
mkdir -p ~/Ad-Campaign/branding

cp ~/Videos/ad_clips/*.mp4 ~/Ad-Campaign/footage/
cp ~/Assets/logo.png ~/Ad-Campaign/branding/
```

### 2️⃣ الاستيراد
```bash
cd ~/sa-937

./scripts/bash/batch-import.sh \
  --input ~/Ad-Campaign/footage \
  --project "Product Ad 30s" \
  --duration 30
```

### 3️⃣ اختيار الأفضل
في Final Cut Pro:
1. اختر أفضل المقاطع
2. احتفظ بـ 30-40 ثانية فقط
3. رتبها بترتيب منطقي

### 4️⃣ تطبيق المؤثرات السريعة
في Final Cut Pro:
1. أضف transitions سريعة (0.5-1 ثانية)
2. أضف color correction موحدة
3. أضف background music

### 5️⃣ إضافة العلامة التجارية
```bash
python3 scripts/python/main.py \
  --action add-branding \
  --logo ~/Ad-Campaign/branding/logo.png \
  --position top-right \
  --duration 2 \
  --fade-in 0.5 \
  --fade-out 0.5
```

### 6️⃣ إضافة النصوص
في Final Cut Pro:
- **البداية:** "Product Name - Your Solution" (2-3 ثواني)
- **النهاية:** "Order Now at www.example.com" (3-5 ثواني)

### 7️⃣ القص والتحديد للمدة الدقيقة
تأكد أن الفيديو:
- بدقة 30 ثانية تماماً
- بدون تقطيع مفاجئ
- مع موسيقى وصوت متوازن

```bash
# تحقق من المدة الدقيقة
ffmpeg -i "~/Ad-Campaign/project.mov" 2>&1 | grep Duration
```

### 8️⃣ التصدير متعدد الصيغ
```bash
./scripts/bash/batch-export.sh \
  --input ~/Ad-Campaign \
  --output ~/Ad-Campaign/exports \
  --format ads-30s \
  --variants youtube,facebook,instagram,tiktok
```

## إعدادات التصدير

### YouTube
- الدقة: 1920x1080
- معدل البت: 6000 kbps
- الصيغة: MP4

### Facebook
- الدقة: 1080x1080 (مربع)
- معدل البت: 4000 kbps
- الصيغة: MP4

### Instagram
- الدقة: 1080x1920 (عمودي)
- معدل البت: 5000 kbps
- الصيغة: MP4

### TikTok
- الدقة: 1080x1920 (عمودي)
- معدل البت: 4500 kbps
- الصيغة: MP4

## معالجة دفعية
```bash
./scripts/bash/batch-processor.sh \
  --input ~/Ad-Campaign/footage \
  --output ~/Ad-Campaign/exports \
  --template ads-30s \
  --threads 4 \
  --variants youtube,facebook,instagram,tiktok
```

## النصائح الفعالة

✅ **النقاط الأساسية:**
1. أول 3 ثواني: اجعلها مشوقة وجاذبة
2. الرسالة الرئيسية: واضحة وقصيرة
3. Call to Action: واضح وملح
4. الموسيقى: مناسبة وذات تأثير
5. العلامة التجارية: ظاهرة لكن غير مزعجة

✅ **النصوص:**
- قصيرة وقابلة للقراءة
- 20-24pt على الأقل
- بألوان متناقضة

✅ **المؤثرات:**
- استخدمها بحذر
- لا تبالغ في الحركة
- حافظ على التركيز على الرسالة

## الفحص النهائي

✓ تشغيل الفيديو بالكامل
✓ التحقق من الصوت والفيديو
✓ التحقق من المدة الدقيقة (30 ثانية)
✓ التحقق من الشعار والعنوان
✓ حفظ نسخة احتياطية

## المخرجات النهائية
```
~/Ad-Campaign/exports/
├── ads-30s_youtube.mp4
├── ads-30s_facebook.mp4
├── ads-30s_instagram.mp4
├── ads-30s_tiktok.mp4
└── export_report.txt
```

---
**الوقت المتوقع:** 1-2 ساعة
**عدد الإعلانات:** 4 صيغ مختلفة
**معدل النجاح:** 98%
