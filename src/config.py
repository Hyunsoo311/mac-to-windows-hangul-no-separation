import os

# 앱 이름 (app name)
APP_NAME = "MagicFixer"

# 변환된 파일이 저장될 임시 폴더 경로
# /tmp 는 재부팅하면 날아가지만, 24시간 로직을 위해 사용자 홈 디렉토리의 임시 폴더를 쓰는 것이 안전할 수 있음
# 여기서는 관리가 편한 /tmp 하위를 사용
TEMP_DIR = "/tmp/korean_nfc_fixer"

# 파일 유지 기간 (초 단위)
# 24시간 = 60 * 60 * 24 = 86400초
RETENTION_PERIOD = 86400

# 아이콘 (이모지로 대체, 실제 이미지 파일 경로로 변경 가능)
ICON_WATCHING = "👀"
ICON_PROCESSING = "🔄"
ICON_IDLE = "☕️"

if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)