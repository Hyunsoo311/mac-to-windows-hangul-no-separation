🪄 MagicFixer: 맥북 한글 자소 분리(NFD) 해결사

"맥에서 보낸 파일, 윈도우에서 자음 모음이 다 깨져서 보인다면?" > 더 이상 스트레스 받지 마세요. Cmd+C 한 번이면 해결됩니다.

🧐 이게 뭔가요?

맥(macOS)은 파일을 저장할 때 NFD(자소 분리) 방식을 사용합니다. 반면 윈도우(Windows)는 NFC(완성형) 방식을 사용합니다.

이 차이 때문에 맥에서 작성한 보고서.hwp를 윈도우로 보내면 ㅂ ㅗ ㄱ ㅗ ㅅ ㅓ .hwp 처럼 깨져 보이는 현상이 발생합니다.

MagicFixer는 백그라운드에서 클립보드를 감시하다가, 한글 파일을 복사(Cmd+C)하는 순간 자동으로 윈도우 호환(NFC) 형식으로 변환해주는 메뉴바 앱입니다.

✨ 주요 기능

매직 클립보드 (자동 변환)

파일을 Cmd+C로 복사하기만 하면, 자동으로 이름을 교정해서 클립보드에 다시 넣어줍니다.

그대로 카카오톡, 메일, 슬랙 등에 Cmd+V 하면 깨지지 않은 파일이 전송됩니다.

방금 변환된 파일 보기 (업로드 지원)

웹사이트 업로드나 드래그 앤 드롭이 필요할 때, 메뉴바에서 클릭 한 번으로 변환된 파일의 위치를 띄워줍니다.

자동 청소 (Smart Cleaner)

변환된 임시 파일들은 /tmp 폴더에 저장되며, 24시간이 지나면 자동으로 삭제되어 용량을 차지하지 않습니다.

가벼운 메뉴바 앱

작업 표시줄(Dock)을 차지하지 않고 상단 메뉴바에 상주합니다.

🛠 설치 방법

이 프로그램은 Python 기반으로 동작합니다. 터미널(Terminal)을 열고 진행해 주세요.

1. 프로젝트 다운로드

이 저장소를 클론하거나 다운로드하여 적당한 위치에 압축을 풉니다.

2. 필수 라이브러리 설치

프로젝트 폴더로 이동한 뒤, 아래 명령어로 필요한 패키지를 설치합니다.

pip install -r requirements.txt


참고: rumps와 pyobjc-framework-Cocoa 라이브러리가 설치됩니다.

🚀 사용 방법

앱 실행하기

터미널에서 아래 명령어로 실행합니다.

python3 main.py


실행하면 상단 메뉴바에 **눈알 아이콘(👀)**이 나타납니다.

상황별 활용 가이드

1. 카카오톡/슬랙/메일로 바로 보낼 때 (가장 추천 👍)

Finder에서 보낼 한글 파일을 선택하고 **복사(Cmd+C)**합니다.

"한글 자소 교정됨 ✨" 알림이 뜨면 변환 성공!

메신저나 메일 작성 창에 **붙여넣기(Cmd+V)**합니다.

끝! 윈도우에서도 깨지지 않습니다.

2. 웹사이트에 업로드 해야 할 때 (드래그 필요)

Finder에서 파일을 **복사(Cmd+C)**합니다. (변환을 트리거하기 위함)

상단 메뉴바의 👀 아이콘을 클릭합니다.

[📂 방금 변환된 파일 보기] 메뉴를 클릭합니다.

새로운 Finder 창이 열리며 변환된 파일이 선택되어 있습니다.

이 파일을 웹사이트로 드래그 앤 드롭 하세요.

⚙️ 설정 및 관리

감시 끄기: 메뉴바에서 감시 중 (ON)을 클릭하면 감시가 중단되며 아이콘이 💤로 변합니다.

수동 청소: 지금 임시파일 청소하기를 누르면 오래된 파일을 즉시 삭제합니다.

저장 위치: 변환된 파일은 /tmp/korean_nfc_fixer 폴더에 저장됩니다.

⚠️ 트러블슈팅 (FAQ)

Q. ModuleNotFoundError: No module named 'rumps' 오류가 떠요.
A. 라이브러리가 설치되지 않은 것입니다. pip install -r requirements.txt를 다시 실행해 주세요.

Q. 복사했는데 아무 반응이 없어요.
A. 처음 실행 시 macOS가 "손쉬운 사용(Accessibility)" 또는 "파일 접근" 권한을 요청할 수 있습니다. 시스템 설정에서 터미널(또는 Python)에 권한을 허용해 주세요. 또한, 이미 이름이 정상(NFC)인 파일은 반응하지 않습니다.

Q. Finder에서 이름을 바꿨더니 다시 깨져요.
A. 변환된 파일을 Finder에서 직접 '이름 바꾸기'로 수정하면, 맥이 다시 자소를 분리해버릴 수 있습니다. 변환된 파일은 이름 수정 없이 그대로 전송하는 것이 가장 안전합니다.

📝 라이선스

MIT License. 자유롭게 수정하고 배포하셔도 됩니다.

🪄 MagicFixer: macOS Korean Hangul NFD Fixer

"Files sent from Mac appear with broken Hangul characters on Windows?"
No more stress. Just Cmd+C, and it's fixed.

🧐 What is this?

When saving files, macOS uses the NFD (Normalization Form Decomposition) format. On the other hand, Windows uses the NFC (Normalization Form Composition) format.

Due to this difference, a file named 보고서.hwp created on a Mac might appear as ㅂ ㅗ ㄱ ㅗ ㅅ ㅓ .hwp when sent to Windows.

MagicFixer is a menu bar app that monitors the clipboard in the background and automatically converts Korean filenames to the Windows-compatible (NFC) format the moment you copy them (Cmd+C).

✨ Key Features

Magic Clipboard (Auto-Conversion)

Simply copy a file with Cmd+C, and it automatically corrects the filename and places it back into the clipboard.

Just paste (Cmd+V) into KakaoTalk, Mail, Slack, etc., and the file will be sent without broken characters.

Reveal Converted File (Upload Support)

When you need to upload to a website or drag and drop, click the menu bar item to reveal the location of the converted file.

Smart Cleaner

Converted temporary files are stored in the /tmp folder and are automatically deleted after 24 hours to save space.

Lightweight Menu Bar App

It lives in the top menu bar without taking up space in the Dock.

🛠 Installation

This program runs on Python. Please proceed using the Terminal.

1. Download Project

Clone this repository or download and unzip it to a suitable location.

2. Install Required Libraries

Navigate to the project folder and install the required packages using the command below.

pip install -r requirements.txt


Note: rumps and pyobjc-framework-Cocoa libraries will be installed.

🚀 How to Use

Run the App

Run the following command in the terminal:

python3 main.py


When executed, an Eye Icon (👀) will appear in the top menu bar.

Usage Scenarios

1. Sending directly via KakaoTalk/Slack/Mail (Recommended 👍)

Select the Korean file in Finder and Copy (Cmd+C).

When the "Korean Hangul Fixed ✨" notification appears, conversion is successful!

Paste (Cmd+V) into the messenger or mail composition window.

Done! It will appear correctly on Windows.

2. Uploading to a Website (Drag & Drop required)

Copy (Cmd+C) the file in Finder (to trigger the conversion).

Click the 👀 icon in the top menu bar.

Click the [📂 Reveal Last Converted File] menu.

A new Finder window opens with the converted file selected.

Drag and drop this file to the website.

⚙️ Settings & Management

Toggle Watch: Click Watching (ON) in the menu bar to stop monitoring (icon changes to 💤).

Manual Clean: Click Clean Temp Files Now to immediately delete old files.

Storage Location: Converted files are stored in /tmp/korean_nfc_fixer.

⚠️ Troubleshooting (FAQ)

Q. I get a ModuleNotFoundError: No module named 'rumps' error.
A. The library is not installed. Please run pip install -r requirements.txt again.

Q. I copied a file, but nothing happens.
A. Upon first run, macOS may request "Accessibility" or "Full Disk Access" permissions. Please grant permissions to Terminal (or Python) in System Settings. Also, files that are already in the correct format (NFC) will not trigger a reaction.

Q. I renamed the file in Finder and it broke again.
A. If you manually rename the converted file in Finder, macOS might decompose the Hangul characters again. It is safest to send the converted file as is without renaming.

📝 License

MIT License. Feel free to modify and distribute.