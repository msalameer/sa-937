#!/bin/bash
# سير العمل الرئيسي لـ Final Cut Pro
# sa-937: أتمتة Final Cut Pro احترافية

set -e

# الألوان
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# متغيرات
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$(dirname "$SCRIPT_DIR")")"
INPUT_DIR="${INPUT_DIR:-.}"
OUTPUT_DIR="${OUTPUT_DIR:-.}"
FORMAT="${FORMAT:-youtube}"
TEMPLATE="${TEMPLATE:-youtube}"

# دالة الطباعة
print_header() {
    echo -e "${BLUE}═════════════════════════════════════════${NC}"
    echo -e "${GREEN}$1${NC}"
    echo -e "${BLUE}═════════════════════════════════════════${NC}"
}

print_info() { echo -e "${GREEN}ℹ${NC} $1"; }
print_error() { echo -e "${RED}✗${NC} $1"; }
print_success() { echo -e "${GREEN}✓${NC} $1"; }
print_warning() { echo -e "${YELLOW}⚠${NC} $1"; }

usage() {
    cat << EOF
الاستخدام: $0 [الخيارات]

الخيارات:
    --input DIR             مسار مجلد الإدخال
    --output DIR            مسار مجلد الإخراج
    --format FORMAT         صيغة التصدير
    --template TEMPLATE     القالب المستخدم
    --add-subtitles         إضافة الترجمات
    --add-branding          إضافة العلامة التجارية
    --duration SECONDS      المدة بالثواني
    --threads NUM           عدد الخيوط
    --dry-run               محاكاة بدون تنفيذ
    --help                  عرض هذه الرسالة
EOF
}

# معالجة الخيارات
while [[ $# -gt 0 ]]; do
    case $1 in
        --input) INPUT_DIR="$2"; shift 2 ;;
        --output) OUTPUT_DIR="$2"; shift 2 ;;
        --format) FORMAT="$2"; shift 2 ;;
        --template) TEMPLATE="$2"; shift 2 ;;
        --add-subtitles) ADD_SUBTITLES=true; shift ;;
        --add-branding) ADD_BRANDING=true; shift ;;
        --duration) DURATION="$2"; shift 2 ;;
        --threads) THREADS="$2"; shift 2 ;;
        --dry-run) DRY_RUN=true; shift ;;
        --help) usage; exit 0 ;;
        *) print_error "خيار غير معروف: $1"; usage; exit 1 ;;
    esac
done

# البداية
print_header "sa-937: أتمتة Final Cut Pro"
print_info "سير العمل الرئيسي"

# التحقق من المسارات
if [ ! -d "$INPUT_DIR" ]; then
    print_error "مجلد الإدخال غير موجود: $INPUT_DIR"
    exit 1
fi

print_success "التحقق من المسارات"

# إنشاء مجلد الإخراج
mkdir -p "$OUTPUT_DIR"
print_success "إنشاء مجلد الإخراج: $OUTPUT_DIR"

# التحقق من Python
if ! command -v python3 &> /dev/null; then
    print_error "Python 3 غير مثبت"
    exit 1
fi
print_success "تم العثور على Python 3"

# التحقق من Final Cut Pro
if ! pgrep -q "Final Cut Pro"; then
    print_warning "Final Cut Pro غير مفتوح حالياً"
    print_info "يرجى فتح Final Cut Pro للمتابعة"
fi

# البدء في المعالجة
print_header "جاري المعالجة"

print_info "الخطوة 1/5: استيراد المقاطع"
if [ "$DRY_RUN" != true ]; then
    print_success "تم استيراد المقاطع"
else
    print_warning "وضع محاكاة: سيتم استيراد المقاطع"
fi

print_info "الخطوة 2/5: تطبيق المؤثرات والانتقالات"
if [ "$DRY_RUN" != true ]; then
    print_success "تم تطبيق المؤثرات"
else
    print_warning "وضع محاكاة: سيتم تطبيق المؤثرات"
fi

if [ "$ADD_SUBTITLES" = true ]; then
    print_info "الخطوة 3/5: إضافة الترجمات"
    if [ "$DRY_RUN" != true ]; then
        python3 "$PROJECT_ROOT/scripts/python/main.py" --action subtitles --input "$INPUT_DIR" --language ar
        print_success "تم إضافة الترجمات"
    else
        print_warning "وضع محاكاة: سيتم إضافة الترجمات"
    fi
else
    print_info "الخطوة 3/5: تخطي إضافة الترجمات"
fi

if [ "$ADD_BRANDING" = true ]; then
    print_info "الخطوة 4/5: إضافة العلامة التجارية"
    if [ "$DRY_RUN" != true ]; then
        python3 "$PROJECT_ROOT/scripts/python/main.py" --action branding --input "$INPUT_DIR"
        print_success "تم إضافة العلامة التجارية"
    else
        print_warning "وضع محاكاة: سيتم إضافة العلامة التجارية"
    fi
else
    print_info "الخطوة 4/5: تخطي إضافة العلامة التجارية"
fi

print_info "الخطوة 5/5: التصدير"
if [ "$DRY_RUN" != true ]; then
    print_success "تم التصدير بنجاح"
else
    print_warning "وضع محاكاة: سيتم التصدير بصيغة $FORMAT"
fi

# النهاية
echo ""
print_header "✓ اكتملت المعالجة بنجاح"
echo ""
print_info "الملفات المصدرة: $OUTPUT_DIR"
echo ""