import time
import os
import threading
from AppKit import NSPasteboard, NSURL, NSFilenamesPboardType
from .utils import is_nfd, copy_file_as_nfc
from .config import TEMP_DIR

class ClipboardWatcher(threading.Thread):
    def __init__(self, callback_on_fix=None):
        super().__init__()
        self.running = True
        self.callback_on_fix = callback_on_fix # 변환 성공 시 GUI에 알릴 콜백 함수
        self.daemon = True # 메인 프로그램 종료 시 같이 종료됨

    def get_clipboard_files(self, pb):
        """클립보드에서 파일 URL 목록 읽기"""
        if not pb.types() or NSFilenamesPboardType not in pb.types():
            return []
        
        urls = pb.readObjectsForClasses_options_([NSURL], None)
        if not urls:
            return []
        
        return [url.path() for url in urls]

    def set_clipboard_files(self, pb, file_paths):
        """변환된 경로를 클립보드에 쓰기"""
        pb.clearContents()
        ns_urls = [NSURL.fileURLWithPath_(fp) for fp in file_paths]
        pb.writeObjects_(ns_urls)

    def stop(self):
        self.running = False

    def run(self):
        pb = NSPasteboard.generalPasteboard()
        last_change_count = pb.changeCount()

        while self.running:
            try:
                current_change_count = pb.changeCount()

                if current_change_count != last_change_count:
                    last_change_count = current_change_count
                    
                    files = self.get_clipboard_files(pb)
                    if not files:
                        continue

                    # 무한 루프 방지: 우리가 만든 임시 폴더의 파일이면 무시
                    if files[0].startswith(TEMP_DIR):
                        continue

                    new_files = []
                    fixed_something = False
                    fixed_names = []

                    for f in files:
                        filename = os.path.basename(f)
                        if is_nfd(filename):
                            # NFD 발견! 변환 및 복사 시작
                            success, new_path, nfc_name = copy_file_as_nfc(f)
                            if success:
                                new_files.append(new_path)
                                fixed_names.append(nfc_name)
                                fixed_something = True
                            else:
                                new_files.append(f) # 실패하면 원본 유지
                        else:
                            new_files.append(f)

                    if fixed_something:
                        self.set_clipboard_files(pb, new_files)
                        # 클립보드를 우리가 수정했으므로 changeCount 업데이트 반영 (다음 루프 무시)
                        last_change_count = pb.changeCount()
                        
                        # GUI에 알림
                        if self.callback_on_fix:
                            self.callback_on_fix(fixed_names)

                time.sleep(0.5) # CPU 점유율 조절
            except Exception as e:
                print(f"Watcher Error: {e}")
                time.sleep(1)