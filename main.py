import rumps
import threading
import subprocess
import os
from src.watcher import ClipboardWatcher
from src.cleaner import clean_old_files
from src.config import APP_NAME, TEMP_DIR, ICON_WATCHING, ICON_IDLE

class MagicFixerApp(rumps.App):
    def __init__(self):
        # icon 매개변수는 실제 이미지 파일 경로를 요구하므로, 이모지를 쓰려면 title을 사용해야 합니다.
        super(MagicFixerApp, self).__init__(APP_NAME, title=ICON_WATCHING)
        
        self.last_fixed_file = None  # 방금 변환된 파일 경로 저장

        self.menu = [
            "감시 중 (ON)", 
            None,
            "📂 방금 변환된 파일 보기",  # [추가된 기능]
            "지금 임시파일 청소하기",
            "임시 폴더 열기",
            None,
            "종료"
        ]
        
        # 감시 스레드 시작
        self.watcher = ClipboardWatcher(callback_on_fix=self.notify_fix)
        self.watcher.start()
        
        # 앱 시작 시 자동 청소
        self.cleanup_background()

    def notify_fix(self, filenames):
        """파일 변환이 완료되면 알림을 띄우고 경로 저장"""
        count = len(filenames)
        
        # 가장 최근 파일 경로 저장 (Finder 열기용)
        if count > 0:
            self.last_fixed_file = filenames[0]

        if count == 1:
            msg = f"'{os.path.basename(filenames[0])}' 변환 완료!"
        else:
            msg = f"'{os.path.basename(filenames[0])}' 외 {count-1}개 변환 완료!"
            
        rumps.notification(
            title="한글 자소 교정됨 ✨",
            subtitle="메뉴에서 '방금 변환된 파일 보기'를 클릭하세요",
            message=msg
        )

    def cleanup_background(self):
        """청소 작업을 백그라운드에서 실행"""
        threading.Thread(target=self.run_cleaner, daemon=True).start()

    def run_cleaner(self):
        deleted = clean_old_files()
        if deleted > 0:
            print(f"🧹 {deleted}개의 오래된 파일이 자동 삭제되었습니다.")

    @rumps.clicked("감시 중 (ON)")
    def toggle_watch(self, sender):
        """감시 기능 켜고 끄기"""
        if sender.title == "감시 중 (ON)":
            self.watcher.stop()
            sender.title = "감시 중지됨 (OFF)"
            self.title = ICON_IDLE
        else:
            self.watcher = ClipboardWatcher(callback_on_fix=self.notify_fix)
            self.watcher.start()
            sender.title = "감시 중 (ON)"
            self.title = ICON_WATCHING

    @rumps.clicked("📂 방금 변환된 파일 보기")
    def reveal_last_file(self, _):
        """가장 최근에 변환된 파일을 Finder에서 선택된 상태로 엽니다"""
        if self.last_fixed_file and os.path.exists(self.last_fixed_file):
            # Mac의 'reveal in finder' 명령어 (-R 옵션)
            subprocess.run(["open", "-R", self.last_fixed_file])
        else:
            rumps.alert("아직 변환된 파일이 없거나 삭제되었습니다.")

    @rumps.clicked("지금 임시파일 청소하기")
    def clean_now(self, _):
        deleted = clean_old_files()
        rumps.notification("청소 완료 🧹", "", f"{deleted}개의 오래된 파일을 삭제했습니다.")

    @rumps.clicked("임시 폴더 열기")
    def open_temp_dir(self, _):
        subprocess.call(["open", TEMP_DIR])

if __name__ == "__main__":
    MagicFixerApp().run()