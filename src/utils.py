import os
import shutil
import unicodedata
from .config import TEMP_DIR

def is_nfd(text):
    """문자열이 NFD(자소분리) 상태인지 확인"""
    # NFC로 정규화했을 때 바이트가 다르면 NFD로 간주
    return text != unicodedata.normalize('NFC', text)

def convert_filename(filename):
    """파일 이름을 NFC로 변환"""
    return unicodedata.normalize('NFC', filename)

def copy_file_as_nfc(source_path):
    """
    파일을 임시 폴더로 복사하면서 이름을 NFC로 변경
    return: (성공 여부, 새로운 파일 경로, 변환된 이름)
    """
    if not os.path.exists(source_path):
        return False, None, None

    filename = os.path.basename(source_path)
    nfc_name = convert_filename(filename)
    
    # 임시 폴더 내의 새로운 경로
    destination_path = os.path.join(TEMP_DIR, nfc_name)
    
    try:
        # 폴더인 경우 copytree, 파일인 경우 copy2 사용
        if os.path.isdir(source_path):
            # 이미 존재하면 지우고 다시 복사 (최신본 유지)
            if os.path.exists(destination_path):
                shutil.rmtree(destination_path)
            shutil.copytree(source_path, destination_path)
        else:
            shutil.copy2(source_path, destination_path)
            
        return True, destination_path, nfc_name
    except Exception as e:
        print(f"파일 복사 실패: {e}")
        return False, None, None