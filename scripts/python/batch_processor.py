#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
وحدة المعالجة الدفعية - sa-937
"""

from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from logger import Logger


class BatchProcessor:
    """فئة المعالجة الدفعية"""
    
    def __init__(self, config):
        """تهيئة معالج الدفعات"""
        self.config = config
        self.logger = Logger(__name__)
    
    def process(self, input_dir: str, output_dir: str, template: str = "youtube") -> list:
        """معالجة دفعية"""
        input_path = Path(input_dir)
        output_path = Path(output_dir)
        
        # إنشاء مجلد الإخراج
        output_path.mkdir(parents=True, exist_ok=True)
        
        # البحث عن الملفات
        files = list(input_path.glob("**/*"))
        video_files = [f for f in files if f.suffix.lower() in {".mp4", ".mov", ".mkv"}]
        
        self.logger.info(f"جاري معالجة {len(video_files)} ملف...")
        
        # معالجة متعددة الخيوط
        threads = self.config.get("processing.threads", 4)
        results = []
        
        with ThreadPoolExecutor(max_workers=threads) as executor:
            futures = {}
            
            for video_file in video_files:
                future = executor.submit(self._process_file, video_file, output_path, template)
                futures[future] = video_file.name
            
            for future in as_completed(futures):
                try:
                    result = future.result()
                    results.append(result)
                    self.logger.info(f"✓ تمت معالجة: {futures[future]}")
                except Exception as e:
                    self.logger.error(f"✗ خطأ في معالجة {futures[future]}: {e}")
        
        return results
    
    def _process_file(self, file_path: Path, output_dir: Path, template: str) -> str:
        """معالجة ملف واحد"""
        output_file = output_dir / f"{file_path.stem}_{template}.mp4"
        self.logger.debug(f"معالجة: {file_path.name}")
        return str(output_file)