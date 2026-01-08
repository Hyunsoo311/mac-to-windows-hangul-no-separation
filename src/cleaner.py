import os
import time
import shutil
from .config import TEMP_DIR, RETENTION_PERIOD

def clean_old_files():
    """설정된 기간(24시간)이 지난 임시 파일 삭제"""
    now = time.time()
    deleted_count = 0
    
    if not os.path.exists(TEMP_DIR):
        return 0

    print("🧹 오래된 임시 파일 청소 시작...")

    for filename in os.listdir(TEMP_DIR):
        file_path = os.path.join(TEMP_DIR, filename)
        
        try:
            # 파일의 최종 수정 시간 확인
            file_mtime = os.path.getmtime(file_path)
            
            # 현재 시간 - 수정 시간 > 유지 기간(24시간)
            if now - file_mtime > RETENTION_PERIOD:
                if os.path.isdir(file_path):
                    shutil.rmtree(file_path)
                else:
                    os.remove(file_path)
                deleted_count += 1
                print(f"🗑 삭제됨: {filename}")
        except Exception as e:
            print(f"⚠️ 삭제 중 오류 발생 ({filename}): {e}")

    return deleted_count