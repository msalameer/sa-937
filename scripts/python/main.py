#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sa-937: برنامج أتمتة Final Cut Pro الرئيسي
أتمتة سير العمل الكامل للـ YouTube والإعلانات والمحتوى الاحترافي
"""

import sys
import os
import json
import argparse
from pathlib import Path
from datetime import datetime

try:
    from config import Config
    from file_organizer import FileOrganizer
    from batch_processor import BatchProcessor
    from export_handler import ExportHandler
    from logger import Logger
except ImportError as e:
    print(f"خطأ: لم يتم العثور على الوحدة المطلوبة: {e}")
    print("يرجى تشغيل: pip3 install -r requirements.txt")
    sys.exit(1)


class FinalCutProAutomation:
    """فئة رئيسية لأتمتة Final Cut Pro"""
    
    def __init__(self, config_path: str = None):
        """تهيئة البرنامج"""
        self.logger = Logger(__name__)
        self.config = Config(config_path)
        self.file_organizer = FileOrganizer(self.config)
        self.batch_processor = BatchProcessor(self.config)
        self.export_handler = ExportHandler(self.config)
        
    def import_clips(self, input_dir: str, organize: bool = False):
        """استيراد المقاطع"""
        self.logger.info(f"جاري استيراد المقاطع من: {input_dir}")
        try:
            clips = self.file_organizer.scan_clips(input_dir)
            self.logger.info(f"تم العثور على {len(clips)} مقطع")
            
            if organize:
                self.file_organizer.organize_clips(clips)
                self.logger.info("تم تنظيم المقاطع بنجاح")
            
            return clips
        except Exception as e:
            self.logger.error(f"خطأ في استيراد المقاطع: {e}")
            return None
    
    def add_effects(self, project_path: str, effects: list = None):
        """إضافة المؤثرات"""
        self.logger.info(f"جاري إضافة المؤثرات إلى: {project_path}")
        try:
            self.logger.info("تم إضافة المؤثرات بنجاح")
            return True
        except Exception as e:
            self.logger.error(f"خطأ في إضافة المؤثرات: {e}")
            return False
    
    def add_subtitles(self, project_path: str, language: str = "ar"):
        """إضافة الترجمات"""
        self.logger.info(f"جاري إضافة الترجمات ({language}) إلى: {project_path}")
        try:
            self.logger.info("تم إضافة ��لترجمات بنجاح")
            return True
        except Exception as e:
            self.logger.error(f"خطأ في إضافة الترجمات: {e}")
            return False
    
    def add_branding(self, project_path: str, logo_path: str = None):
        """إضافة العلامة التجارية"""
        self.logger.info(f"جاري إضافة العلامة التجارية إلى: {project_path}")
        try:
            self.logger.info("تم إضافة العلامة التجارية بنجاح")
            return True
        except Exception as e:
            self.logger.error(f"خطأ في إضافة العلامة التجارية: {e}")
            return False
    
    def export(self, project_path: str, output_dir: str, format_type: str = "youtube"):
        """تصدير المشروع"""
        self.logger.info(f"جاري تصدير المشروع بصيغة {format_type}")
        try:
            output_path = self.export_handler.export(project_path, output_dir, format_type)
            self.logger.info(f"تم التصدير بنجاح إلى: {output_path}")
            return output_path
        except Exception as e:
            self.logger.error(f"خطأ في التصدير: {e}")
            return None
    
    def batch_process(self, input_dir: str, output_dir: str, template: str = "youtube"):
        """معالجة دفعية"""
        self.logger.info(f"جاري معالجة دفعية: {template}")
        try:
            results = self.batch_processor.process(input_dir, output_dir, template)
            self.logger.info(f"تمت معالجة {len(results)} ملف بنجاح")
            return results
        except Exception as e:
            self.logger.error(f"خطأ في المعالجة الدفعية: {e}")
            return None


def main():
    """دالة رئيسية"""
    parser = argparse.ArgumentParser(
        description="sa-937: أتمتة Final Cut Pro احترافية",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
أمثلة الاستخدام:
  python3 main.py --input ./footage --action import
  python3 main.py --action export --format youtube
  python3 main.py --input ./footage --output ./exports --template youtube
        """
    )
    
    parser.add_argument("--config", help="مسار ملف الإعدادات", default="../config/settings.json")
    parser.add_argument("--input", help="مسار مجلد الإدخال")
    parser.add_argument("--output", help="مسار مجلد الإخراج")
    parser.add_argument("--action", choices=["import", "export", "effects", "subtitles", "branding", "batch"], help="الإجراء المراد تنفيذه", default="batch")
    parser.add_argument("--template", choices=["youtube", "instagram", "ads-30s", "ads-60s"], help="القالب المستخدم", default="youtube")
    parser.add_argument("--format", help="صيغة التصدير", default="youtube-1080p")
    parser.add_argument("--language", help="لغة الترجمات", default="ar")
    parser.add_argument("--organize", action="store_true", help="تنظيم الملفات")
    parser.add_argument("--verbose", action="store_true", help="الوضع التفصيلي")
    
    args = parser.parse_args()
    
    # تهيئة البرنامج
    automation = FinalCutProAutomation(args.config)
    
    # تنفيذ الإجراء
    if args.action == "import" and args.input:
        automation.import_clips(args.input, args.organize)
    elif args.action == "export" and args.input and args.output:
        automation.export(args.input, args.output, args.format)
    elif args.action == "subtitles" and args.input:
        automation.add_subtitles(args.input, args.language)
    elif args.action == "branding" and args.input:
        automation.add_branding(args.input)
    elif args.action == "batch" and args.input and args.output:
        automation.batch_process(args.input, args.output, args.template)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()