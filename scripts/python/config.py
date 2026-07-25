#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
وحدة الإعدادات - sa-937
"""

import json
from pathlib import Path
from typing import Dict, Any


class Config:
    """فئة إدارة الإعدادات"""
    
    def __init__(self, config_path: str = None):
        """تحميل الإعدادات"""
        if config_path is None:
            config_path = Path(__file__).parent.parent.parent / "config" / "settings.json"
        
        self.config_path = Path(config_path)
        self.settings = self._load_settings()
    
    def _load_settings(self) -> Dict[str, Any]:
        """تحميل ملف الإعدادات"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return self._default_settings()
    
    def _default_settings(self) -> Dict[str, Any]:
        """إعدادات افتراضية"""
        return {
            "project": {"name": "sa-937", "version": "1.0.0"},
            "paths": {"input": "./footage", "output": "./exports"}
        }
    
    def get(self, key: str, default: Any = None) -> Any:
        """الحصول على قيمة إعداد"""
        keys = key.split('.')
        value = self.settings
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
        
        return value if value is not None else default
    
    def set(self, key: str, value: Any):
        """تعيين قيمة إعداد"""
        keys = key.split('.')
        settings = self.settings
        
        for k in keys[:-1]:
            if k not in settings:
                settings[k] = {}
            settings = settings[k]
        
        settings[keys[-1]] = value
    
    def save(self):
        """حفظ الإعدادات"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            json.dump(self.settings, f, indent=2, ensure_ascii=False)