#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
وحدة السجلات - sa-937
"""

import logging
import sys
from pathlib import Path
from datetime import datetime


class Logger:
    """فئة إدارة السجلات"""
    
    def __init__(self, name: str, level=logging.INFO):
        """تهيئة المسجل"""
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        # إنشاء مجلد السجلات
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        # معالج الملف
        log_file = log_dir / f"fcp-workflow-{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        
        # معالج وحدة التحكم
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(level)
        
        # صيغة السجل
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def info(self, message: str):
        """تسجيل معلومات"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """تسجيل تحذير"""
        self.logger.warning(message)
    
    def error(self, message: str):
        """تسجيل خطأ"""
        self.logger.error(message)
    
    def debug(self, message: str):
        """تسجيل معلومات تصحيح"""
        self.logger.debug(message)