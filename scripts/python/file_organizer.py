#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
وحدة تنظيم الملفات - sa-937
"""

from pathlib import Path
from datetime import datetime
from logger import Logger


class FileOrganizer:
    """فئة تنظيم الملفات"""
    
    VIDEO_EXTENSIONS = {".mp4", ".mov", ".mkv", ".avi", ".m4v", ".mts", ".m2ts"}
    
    def __init__(self, config):
        """تهيئة منظم الملفات"""
        self.config = config
        self.logger = Logger(__name__)
    
    def scan_clips(self, directory: str) -> list:
        """مسح المقاطع في المجلد"""
        path = Path(directory)
        clips = []
        
        if not path.exists():
            self.logger.error(f"المجلد غير موجود: {directory}")
            return clips
        
        for file in path.rglob("*"):
            if file.suffix.lower() in self.VIDEO_EXTENSIONS:
                clips.append(str(file))
                self.logger.debug(f"عثرت على: {file.name}")
        
        return clips
    
    def organize_clips(self, clips: list, organize_by: str = "date"):
        """تنظيم المقاطع"""
        if organize_by == "date":
            self._organize_by_date(clips)
        elif organize_by == "type":
            self._organize_by_type(clips)
        elif organize_by == "name":
            self._organize_by_name(clips)
    
    def _organize_by_date(self, clips: list):
        """تنظيم حسب التاريخ"""
        for clip in clips:
            clip_path = Path(clip)
            mod_date = datetime.fromtimestamp(clip_path.stat().st_mtime)
            date_folder = clip_path.parent / mod_date.strftime("%Y-%m-%d")
            date_folder.mkdir(exist_ok=True)
            self.logger.info(f"نقل {clip_path.name} إلى {date_folder.name}")
    
    def _organize_by_type(self, clips: list):
        """تنظيم حسب النوع"""
        for clip in clips:
            clip_path = Path(clip)
            type_folder = clip_path.parent / clip_path.suffix[1:].upper()
            type_folder.mkdir(exist_ok=True)
            self.logger.info(f"نقل {clip_path.name} إلى {type_folder.name}")
    
    def _organize_by_name(self, clips: list):
        """تنظيم حسب الاسم"""
        for clip in clips:
            clip_path = Path(clip)
            first_letter = clip_path.name[0].upper()
            letter_folder = clip_path.parent / first_letter
            letter_folder.mkdir(exist_ok=True)
            self.logger.info(f"نقل {clip_path.name} إلى {letter_folder.name}")