"""Content for `updev help`.

Click's own `--help` lists flags; this covers the things flags can't explain —
what the classifications mean, which signature drives which verdict, why a
USB-C monitor shows up under `display` and not `usb`, and what is safe to run.

Topics are plain data so `updev --json help` can hand the whole thing to
something else.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Topic:
    name: str
    title: str
    blurb: str
    body: str = ""
    commands: list[tuple[str, str]] = field(default_factory=list)
    table: tuple[tuple[str, ...], list[tuple[str, ...]]] | None = None

    def as_dict(self) -> dict:
        return {
            "name": self.name,
            "title": self.title,
            "blurb": self.blurb,
            "body": self.body,
            "commands": [{"command": c, "description": d} for c, d in self.commands],
        }


QUICKSTART: list[tuple[str, str]] = [
    ("updev", "전체 스캔 — 뭐가 붙어있나"),
    ("updev doctor", "문제 진단 + 고치는 명령까지"),
    ("updev watch", "라이브 대시보드"),
    ("updev activity", "착탈 이벤트 실시간 로그"),
    ("updev usb zone", "USB 꽂으면 뭔지 판정하고 맞는 툴까지 주는 체험존"),
    ("updev fly sniff", "날파리 뇌가 보는 '이 보드의 평소 냄새'"),
    ("updev tools", "지금 붙어있는 걸로 뭘 할 수 있는지"),
    ("updev nfc wiring", "점퍼선 NFC 리더 배선표"),
    ("updev gui", "기기별 에디터 GUI"),
    ("updev tree", "물리적 연결 구조"),
    ("updev panel boot", "ST7735S에 부팅 상태 표시"),
]


TOPICS: list[Topic] = [
    Topic(
        name="overview",
        title="전체 구조",
        blurb="updev가 뭘 보고 어떻게 묶는지",
        body=(
            "updev는 보드에 붙은 모든 것을 하나의 모델(Device)로 통일한다. "
            "lsusb·i2cdetect·lsblk·ip·vcgencmd·pinctrl·v4l2-ctl를 따로 치고 "
            "머릿속에서 합치던 걸 대신 해준다.\n\n"
            "백엔드 13개가 각자 자기 영역을 훑고, 스레드 풀에서 개별 타임아웃을 "
            "갖고 병렬로 돈다. 하나가 죽어도 스캔 전체는 죽지 않는다 — "
            "`updev backends`로 누가 돌았고 누가 실패했는지 볼 수 있다.\n\n"
            "모든 명령에 --json이 붙는다."
        ),
        commands=[
            ("updev scan", "종류별로 묶어서 전부 나열"),
            ("updev scan -k usb -k i2c", "종류로 필터"),
            ("updev scan -t SUSB", "태그로 필터"),
            ("updev scan --deep", "느리지만 철저하게 (버스 스캔 + LAN 스윕)"),
            ("updev show <아무거나>", "uid·이름·주소·/dev 경로 아무거나로 조회"),
            ("updev tree", "물리적 토폴로지"),
            ("updev backends", "백엔드별 상태와 소요시간"),
            ("updev export out.json", "전체 인벤토리 파일로"),
        ],
    ),
    Topic(
        name="tools",
        title="판정 다음에 오는 것",
        blurb="뭔지 알아냈으면, 그걸로 뭘 하나",
        body=(
            "updev는 장치가 뭔지 판정하고 거기서 멈추지 않는다. 판정 결과마다 "
            "실제로 실행할 수 있는 명령이 붙는다. `updev usb zone`은 꽂는 순간 "
            "이 둘을 같이 보여주고, `updev tools`는 같은 걸 화면 안 잡고 "
            "출력한다.\n\n"
            "플로피 툴(`updev floppy`)은 1.44MB 이미지를 쓰는 물건이라 FUSB "
            "에서만 대표 툴이 된다. 나머지는 각자 맞는 게 따로 붙는다:\n\n"
            "  NUSB·HUSB·SUSB  실제 읽기 속도 + 랜덤 접근 지연 측정\n"
            "  ODD             디스크 상태\n"
            "  카메라           camtoy · v4l2 포맷 목록\n"
            "  키보드·마우스     evdev 이벤트 실시간\n"
            "  시리얼           포트 열어서 흘려보기\n"
            "  무선랜·유선랜     그 인터페이스로 서브넷 스윕\n"
            "  휴대폰           ADB 연결 확인\n"
            "  허브             아래쪽 속도·병목\n"
            "  I2C·SPI 칩       그 백엔드가 붙여둔 명령 + NFC 리더 확인\n\n"
            "★ 표시가 그 장치의 대표 툴이다. 설치가 필요한 명령은 목록에 "
            "남되 뭘 깔아야 하는지 같이 나온다. 매체를 덮어쓰는 명령은 "
            "'덮어씀'으로 표시되고 updev가 대신 실행하지 않는다."
        ),
        commands=[
            ("updev usb zone", "꽂으면 판정 + 툴 (라이브)"),
            ("updev tools", "붙어있는 것 전부"),
            ("updev tools 3-2", "하나만"),
            ("updev tools --brief", "한 줄씩"),
            ("updev --json tools", "그대로 파이프로"),
        ],
    ),
    Topic(
        name="gui",
        title="기기별 에디터 GUI",
        blurb="장치를 고르면 그 장치의 속을 여는 창",
        body=(
            "`updev gui` 는 왼쪽에 `updev scan` 과 같은 목록, 오른쪽에 그 장치의 "
            "에디터를 띄운다. 장치를 앞에 써도 된다 — `updev 3-2 gui`.\n\n"
            "  USB 플로피 (FUSB)   FAT12 에디터 — 파일·부트섹터 고쳐서 다시 굽기\n"
            "  NFC 리더            태그 에디터 — 전체 덤프·접근조건·NDEF·블록 쓰기\n"
            "  블록 장치            섹터 뷰어 (읽기 전용)\n"
            "  I2C 칩              레지스터 에디터\n"
            "  GPIO                핀 에디터 (출력은 잠금 해제 후)\n"
            "  키보드·마우스        evdev 이벤트 실시간\n"
            "  카메라               포맷 목록 + 한 장 찍기\n"
            "  USB 시리얼           터미널 (보기 + 한 줄 보내기)\n"
            "  무선랜·유선랜         링크 정보 + 서브넷 훑기\n"
            "  허브                 포트별로 뭐가 걸렸고 뭘 협상했는지\n"
            "  그 외 전부           장치 정보 + 실행할 수 있는 명령\n\n"
            "USB 장치에는 역할별 패널 뒤에 항상 세 개가 더 붙는다 — 정체(판정 "
            "근거), 디스크립터(장치가 말하는 그대로), 경로(병목). 자리를 못 잡는 "
            "장치야말로 디스크립터를 읽어봐야 하는 장치라서 조건부가 아니다.\n\n"
            "한 장치에 패널이 여러 개면 탭으로 다 준다. USB 플로피는 FAT12 "
            "디스크이면서 블록 장치라, 둘 다 열린다.\n\n"
            "쓰기 규칙은 터미널과 같다. CLI가 --yes를 요구하는 자리에서 창은 "
            "나가는 바이트를 전부 보여주는 확인 창을 띄우고, 기본값은 항상 "
            "'아니오'다. 마운트된 디스크의 섹터 쓰기처럼 고칠 방법이 없는 건 "
            "아예 만들지 않았다.\n\n"
            "tkinter만 쓴다 — 파이 OS에 이미 있고, 따로 깔 게 없다. 디스플레이가 "
            "없으면 이유를 말하고 `updev tools`를 안내한다."
        ),
        commands=[
            ("updev gui", "전부 훑어보기"),
            ("updev gui 3-2", "이 장치로 바로"),
            ("updev 3-2 gui", "장치를 앞에 써도 된다"),
            ("updev tools", "같은 걸 터미널에서"),
        ],
    ),
    Topic(
        name="usb",
        title="USB",
        blurb="장치 역할 인식, 저장장치 분류, 경로 추적",
        body=(
            "USB 장치는 자기가 뭔지 직접 말해주지 않는다. 그래서 두 가지를 본다.\n\n"
            "1) 커널이 실제로 무엇을 붙였는가 — 인터페이스 밑에 net/이 생기고 "
            "phy80211이 있으면 그건 해석의 여지 없이 Wi-Fi 어댑터다. "
            "video4linux/는 카메라, sound/는 오디오, tty/는 시리얼.\n\n"
            "2) 인터페이스 디스크립터 — 장치가 스스로 주장하는 것. "
            "0x0E는 UVC 카메라, 0x03/0x01/0x01은 부트 프로토콜 키보드, "
            "0xFF/0x42/0x01은 안드로이드 ADB, 0x11은 USB-C Billboard.\n\n"
            "복합 장치는 역할이 여러 개인 게 사실이라 전부 보여준다 — "
            "무선 리시버는 정말로 키보드이면서 마우스다."
        ),
        commands=[
            ("updev usb path <주소>", "루트허브→허브→장치 경로 + 병목 지점"),
            ("updev usb classify", "저장장치 분류 + 근거 전체"),
            ("updev usb zone", "체험존 — 꽂으면 즉시 판정"),
            ("updev usb signatures", "분류 규칙표"),
            ("updev scan -k usb", "USB 장치 목록"),
        ],
        table=(
            ("역할", "무엇으로 알아내나"),
            [
                ("키보드 / 마우스", "HID 부트 프로토콜 0x01 / 0x02"),
                ("카메라", "video4linux 바인딩, 또는 클래스 0x0E (UVC)"),
                ("오디오 / AUX 어댑터", "sound 바인딩, 또는 클래스 0x01"),
                ("무선랜", "net 바인딩 + phy80211 존재"),
                ("유선랜", "net 바인딩 (phy80211 없음)"),
                ("휴대폰", "ADB(0xFF/0x42/0x01), PTP(0x06), Apple(0xFF/0xFE/0x02)"),
                ("저장장치", "클래스 0x08 → 다시 NUSB/FUSB/HUSB/SUSB/ODD로 세분"),
                ("디스플레이 어댑터", "DisplayLink 등 벤더 ID"),
                ("Billboard", "클래스 0x11 — USB-C alt mode 협상 실패 알림"),
            ],
        ),
    ),
    Topic(
        name="storage",
        title="USB 저장장치 분류",
        blurb="NUSB · FUSB · HUSB · SUSB · ODD",
        body=(
            "썸드라이브와 외장SSD는 둘 다 USB 브릿지 뒤의 플래시라 겉보기로 "
            "똑같다. 그래서 규격이 강제하는 시그니처를 읽어 가중치를 매긴다.\n\n"
            "규격이 명확히 못박은 규칙(decisive)이 하나라도 걸리면 즉시 확정하고 "
            "나머지는 보지 않는다. 나머지는 점수를 합산해 최고점을 고르고, "
            "2위와의 격차로 신뢰도를 매긴다.\n\n"
            "판정은 항상 근거를 달고 나온다. 틀려도 어느 시그니처가 잘못 걸렸는지 "
            "따질 수 있게 하는 게 요점이다."
        ),
        commands=[
            ("updev usb classify", "지금 붙은 것 전부 판정"),
            ("updev usb classify sda", "블록 장치명으로도 지정 가능"),
            ("updev usb signatures", "규칙표 + 가중치"),
        ],
        table=(
            ("분류", "뜻", "결정적 시그니처"),
            [
                ("NUSB", "단순 USB 플래시", "RMB=1 + VPD 0xB1 미구현 + Bulk-Only"),
                ("FUSB", "플로피", "bInterfaceSubClass 0x04 = UFI"),
                ("HUSB", "외장 HDD", "VPD 0xB1 회전수 ≥ 0x0401 (실제 RPM)"),
                ("SUSB", "외장 SSD", "VPD 0xB1 회전수 = 0x0001 (비회전)"),
                ("ODD", "광학 드라이브", "SCSI peripheral type 0x05"),
            ],
        ),
    ),
    Topic(
        name="display",
        title="디스플레이 / 휴대용 모니터",
        blurb="USB-C 모니터가 USB가 아닌 이유",
        body=(
            "휴대용 USB-C 모니터를 찾는다면 `updev scan -k display`를 봐야 한다. "
            "usb 쪽이 아니다. 이유:\n\n"
            "· DisplayPort alt mode — 모니터가 USB 장치로 아예 안 나타난다. "
            "커넥터가 DP 레인을 직접 나른다. 그리고 라즈베리파이 5의 USB-C 포트는 "
            "전원 전용이라 alt mode가 없다. 그래서 파이에선 이 경우가 안 생긴다.\n\n"
            "· HDMI — 파이 5에 붙은 휴대용 모니터가 실제로 쓰는 방식이다. "
            "케이블 끝이 USB-C든 아니든 상관없다. DRM 커넥터로 잡힌다.\n\n"
            "· DisplayLink — 영상을 USB 3으로 인코딩해 보낸다. 이건 진짜 USB "
            "장치라서 usb 쪽에도 잡히고, 벤더 ID로 식별한다.\n\n"
            "alt mode를 원했는데 못 받은 장치는 USB Billboard(클래스 0x11)로 "
            "자기를 알린다. updev가 이걸 잡아서 왜 안 되는지 설명한다.\n\n"
            "연결된 모니터는 EDID를 파싱해 제조사·모델·제조연도·물리 크기·"
            "대각선 인치까지 보여준다."
        ),
        commands=[
            ("updev scan -k display", "모든 DRM 커넥터"),
            ("updev show display:HDMI-A-1", "EDID 전체 + 지원 모드"),
        ],
    ),
    Topic(
        name="buses",
        title="I2C · SPI · GPIO · 시리얼",
        blurb="40핀 헤더에 물린 것들",
        body=(
            "I2C 주소 스캔은 i2cdetect와 같은 전략을 쓰되, 결과가 물리적으로 "
            "가능한지 한 번 더 검증한다. 파이 5의 내부 HDMI DDC 버스는 아무것도 "
            "없는 주소에도 ACK를 돌려주기 때문에, i2cdetect는 존재하지 않는 장치 "
            "117개를 보고한다. updev는 이걸 감지해서 읽기 모드로 재검사한다.\n\n"
            "SPI는 탐지 프로토콜이 없다. 버스에 뭐가 있는지 물어볼 방법이 아예 "
            "없으므로, 설정을 정확히 보고하고 루프백 테스트를 제공한다.\n\n"
            "I2C나 SPI가 꺼져 있으면 장치가 안 보이는 게 아니라 왜 안 보이는지를 "
            "보고한다."
        ),
        commands=[
            ("updev i2c scan", "모든 버스 주소 스캔 (--deep 포함됨)"),
            ("updev i2c read 1 0x76 0xd0", "레지스터 읽기"),
            ("updev i2c dump 1 0x50", "레지스터 공간 헥스 덤프"),
            ("updev spi test 0.0", "MOSI-MISO 점퍼 물리고 루프백"),
            ("updev gpio pins", "40핀 헤더를 실물 배치대로"),
            ("updev serial ports", "USB-시리얼 + 온보드 UART"),
            ("updev serial monitor ttyUSB0 -b 115200", "수신 전용 모니터"),
        ],
    ),
    Topic(
        name="nfc",
        title="NFC 리더 (점퍼선)",
        blurb="RC522 · PN532를 40핀에 물려서 태그 읽기",
        body=(
            "USB NFC 리더는 자기가 뭔지 밝히지만, 점퍼선으로 무는 모듈은 "
            "아무것도 밝히지 않는다. SPI에는 열거라는 게 없고 I2C에는 고정 "
            "주소 하나뿐이다. 그래서 순서가 반대다 — 먼저 배선표를 보고, "
            "물리고, 그 다음에 물어본다.\n\n"
            "MFRC522는 SPI 전용이고 RST 선이 필수다. PN532는 DIP 스위치로 "
            "I2C·SPI·HSU 중 하나가 되는데, 스위치와 실제 배선이 다르면 "
            "조용히 아무 대답도 안 한다. PN532의 SPI는 LSB first라 파이 "
            "컨트롤러로는 못 맞추고, updev가 바이트를 뒤집어서 보낸다.\n\n"
            "CLI는 읽기만 한다 — UID·ATQA·SAK와 섹터 덤프. 쓰기는 GUI 태그 "
            "에디터에만 있고(`updev gui`), 거기서도 block 0과 섹터 트레일러는 "
            "막혀 있다. 트레일러의 접근 비트를 잘못 쓰면 그 섹터는 영구히 "
            "잠기기 때문이다.\n\n"
            "에디터는 섹터마다 접근 비트(C1/C2/C3)를 풀어서 어느 블록을 어느 "
            "키로 읽고 쓸 수 있는지 보여주고, NDEF 레코드를 해독하고, 덤프를 "
            ".mfd 파일로 저장하거나 연다.\n\n"
            "SPI는 주소가 없어서 CE0에 뭐가 물려있든 그 바이트를 본다. "
            "그래서 일반 스캔은 SPI를 건드리지 않고, --deep이나 "
            "`updev nfc detect`로 명시했을 때만 물어본다."
        ),
        commands=[
            ("updev nfc wiring", "모듈별 배선표 — 어느 핀에 뭘"),
            ("updev nfc wiring rc522", "하나만"),
            ("updev nfc detect -v", "붙었는지 확인 (조용한 버스까지)"),
            ("updev nfc read", "태그 하나 읽기"),
            ("updev nfc poll", "올릴 때마다 한 줄 — NFC판 체험존"),
            ("updev nfc dump --sector 1", "MIFARE Classic 섹터 덤프"),
            ("updev gui", "태그 에디터 — 전체 덤프·접근조건·NDEF·편집"),
        ],
    ),
    Topic(
        name="ir",
        title="IR 리모컨 (VS1838)",
        blurb="에어컨 리모컨이 마지막으로 보낸 값",
        body=(
            "VS1838B 수신기(38kHz, 출력 active-low)를 GPIO18에 물리고 jicsee1의 "
            "pixel_chinese_quiz/ir_lcd.py가 신호를 해독한다. 마이크로초 단위 엣지 "
            "타이밍이 필요해서 GPIO는 그 프로그램 하나만 잡는다 — updev는 핀을 "
            "건드리지 않고 /tmp/ir_ac.json 상태 파일만 읽는다($IR_AC_STATE로 변경).\n\n"
            "LG 에어컨 28비트 코드를 풀어서 온도뿐 아니라 모드·팬·체크섬까지 "
            "보여준다. 체크섬이 틀리면 거리·각도·햇빛 노이즈로 프레임이 깨진 것.\n\n"
            "배선: OUT→GPIO18, VCC→3V3(5V 아님), GND→GND."
        ),
        commands=[
            ("updev ir status", "마지막 설정 온도·모드·팬"),
            ("updev ir watch", "버튼 누를 때마다 실시간 출력"),
            ("updev ir decode 0x8808A46", "코드 직접 해독"),
            ("updev scan -k ir", "스캔 결과 중 IR만"),
        ],
    ),
    Topic(
        name="network",
        title="네트워크",
        blurb="인터페이스 + LAN 스윕",
        body=(
            "LAN 스윕은 권한 상승 없이 동작한다 — ping 바이너리로 병렬 스윕한 뒤 "
            "커널의 ARP 테이블에서 MAC을 읽는다. scapy도 root도 필요 없다. "
            "/24 기준 약 1.2초.\n\n"
            "MAC의 OUI로 제조사를 찾고, 로컬 관리 주소(랜덤화된 MAC)는 그렇다고 "
            "표시한다. --ports를 켜면 흔한 포트에 TCP connect를 시도한다.\n\n"
            "능동적으로 패킷을 보내는 동작이다. 본인이 책임지는 네트워크에서만 "
            "쓸 것."
        ),
        commands=[
            ("updev net scan", "기본 인터페이스의 서브넷 스윕"),
            ("updev net scan --cidr 192.168.0.0/24", "대상 지정"),
            ("updev net scan --no-ports", "포트 확인 생략"),
            ("updev scan -k net-iface", "인터페이스만"),
        ],
    ),
    Topic(
        name="floppy",
        title="플로피 — 이미지와 실물",
        blurb="아트 이미지를 만들고, 드라이브·디스켓 상태를 본다",
        body=(
            "1.44MB FAT12 이미지를 손으로 조립한다. 두 겹이다.\n\n"
            "부트섹터는 진짜 16비트 x86이다. BIOS INT 10h로 아스키 아트를 찍고 "
            "halt한다. 부팅시키면 OS 대신 아트가 나온다.\n\n"
            "파일시스템은 같은 아트를 텍스트 파일로 담고 있어서, 마운트해도 "
            "똑같이 보인다.\n\n"
            "실물 쪽은 질문이 셋이고, 서로 다른 질문이다. **드라이브**가 붙었나 — "
            "USB면 bInterfaceSubClass 0x04(UFI)로 확정 판정하고, 플로피 컨트롤러 "
            "직결이면 /sys/block/fd*로 찾는다(파이에는 컨트롤러가 없다). "
            "**디스켓**이 들었나 — 빈 드라이브는 사라지지 않고 용량 0을 보고하므로 "
            "용량이 존재 판정이다. **읽히나** — 이건 전부 읽어보는 수밖에 없다.\n\n"
            "마지막 질문이 중요한 이유: 죽어가는 플로피는 필요한 섹터에 닿기 "
            "직전까지 용량도 온라인 상태도 정상으로 보고한다. 부트섹터는 즉시 "
            "읽히고 데이터 영역에서 I/O 에러가 나는데 lsblk는 끝까지 정상이라고 "
            "한다. `floppy surface`는 2,880섹터를 다 읽고, 앞 33섹터(FAT·루트 "
            "디렉터리)가 깨진 경우는 따로 구분한다 — 거기가 깨지면 디스크 전체를 "
            "잃는다. 전부 읽기 전용이다."
        ),
        commands=[
            ("updev floppy show", "터미널에 아트만 출력 (파일 안 만듦)"),
            ("updev floppy show pi5", "특정 조각만"),
            ("updev floppy make -o disk.img", "이미지 생성"),
            ("updev floppy info disk.img", "BPB + 루트 디렉터리 읽어보기"),
            ("updev floppy drive", "붙은 드라이브 + 디스켓 유무 + 버스 종류"),
            ("updev floppy surface", "2,880섹터 전수 검사 (느림, 읽기 전용)"),
            ("updev fly floppy", "같은 정보 + 날파리 판정에 반영"),
            ("qemu-system-i386 -fda disk.img -boot a", "실제로 부팅해보기"),
        ],
    ),
    Topic(
        name="fly",
        title="날파리가 관리하는 보드",
        blurb="초파리 후각 학습 회로로 '이 보드의 평소 냄새'를 학습",
        body=(
            "임계값 규칙은 '카메라 붙은 이 파이는 원래 78°C'라는 걸 모른다. "
            "새벽 3시에 카메라도 없이 71°C인 쪽이 이상한 건데도 그렇다.\n\n"
            "초파리 버섯체(mushroom body)는 뉴런 2,000개로 정확히 그 질문에 "
            "답한다. 스캔 하나를 사구체 반응(스캔 특징당 하나)으로 바꾸고, 케니언세포 "
            "2,000개가 각자 사구체 6개를 무작위로 물어 투사한 뒤, APL 억제뉴런 "
            "하나가 상위 5%만 남긴다 — 100비트 희소 태그다. 비슷한 스캔은 비슷한 "
            "태그를 받으므로(지역성 민감 해싱), 스틱 하나 더 꽂았다고 학습이 "
            "날아가지 않는다.\n\n"
            "MBON 두 개가 그 태그를 읽는다. α'3는 낯섦, γ1pedc는 위험 — 문제가 "
            "있는 상태에서 학습하면 도파민이 '이 모양의 보드는 탈이 난다'를 "
            "따로 기억한다.\n\n"
            "버섯체는 기억이 하나가 아니다. 구획마다 도파민 뉴런과 출력 뉴런이 "
            "따로 있고 배운 게 남는 기간이 다르다 — γ는 분 단위(반감기 20분), "
            "α'β'는 시간 단위(12시간), αβ는 날 단위(30일). 같은 냄새가 셋에 "
            "동시에 쓰이고 서로 다른 속도로 빠진다. 하나만 있으면 '익숙하다/ "
            "아니다'밖에 못 말하지만 셋을 나란히 읽으면 구분이 생긴다:\n\n"
            "  γ 낯섦 + αβ 익숙  →  이 보드가 맞는데 요즘 모습은 아니다\n"
            "  γ 익숙 + αβ 낯섦  →  새로 생겼는데 한동안 이러고 있다\n\n"
            "단, γ는 관찰 여부와 무관하게 벽시계로 잊는다. 한 시간 안 보고 오면 "
            "단기 기억이 비어 있는데 그걸 '최근에 바뀌었다'로 읽으면 정반대다 — "
            "그래서 두 반감기 아래로 내려가면 판단을 보류한다.\n\n"
            "상태에 이름을 붙여 가르칠 수도 있다(--as). 같은 희소 태그에 "
            "지도학습을 얹는 것이라, 이후 지금이 어느 상태인지 말해준다. 다만 "
            "2위와의 격차가 좁으면 '확실치 않음'이라고 하지 억지로 고르지 "
            "않는다.\n\n"            "판정이 맞으면 `updev fly yes` 로 승인한다 — 이름을 다시 칠 "
            "필요가 없다. 틀렸으면 `updev fly yes <이름>` 으로 정정한다. "
            "애매한 판정은 승인을 거부하는데, 그게 요점이다: 두 상태를 못 "
            "가르는 중에 '맞다'고 하면 그 혼동이 그대로 학습되어 둘 다 더 "
            "나빠진다.\n\n"
            "보드를 직접 만지는 동안에는 `updev fly calm 10m` 으로 정비 창을 "
            "연다. 뽑고 꽂는 것 자체가 전부 낯선 변화라, 그게 없으면 정비하는 "
            "내내 자기가 한 일에 놀란다. 동물은 스스로 일으킨 자극을 억제한다 — "
            "자기를 간지럽힐 수 없는 이유다. 날파리는 손을 볼 수 없으니 말로 "
            "알려주는 것뿐이다.\n\n"
            "진정은 학습된 놀람과 반사만 멈춘다. 측면뿔은 건드리지 않는다 — "
            "디스크가 꽉 차거나 백엔드가 죽으면 정비 중이든 아니든 경보한다. "
            "그걸 끌 수 있으면 이 회로가 하는 유일한 보장이 무너진다.\n\n"
            "잘못 가르쳤으면 `updev fly undo` 로 직전 학습을 되돌린다. 한 "
            "단계만 보관한다 — 잘못된 학습은 바로 알아채거나 영영 모르거나 "
            "둘 중 하나고, 더 깊은 이력은 의도한 것보다 오래된 걸 되살리는 "
            "수단이 되기 쉽다.\n\n"
            "측면뿔(lateral horn)은 버섯체를 거치지 않는 선천적 경로다. 루트 "
            "파일시스템이 꽉 찼거나 백엔드가 죽었으면 몇 번을 학습시켰든 경보가 "
            "울린다. 학습으로 끌 수 없다는 것이 이걸 맡겨도 되는 이유다.\n\n"
            "전부 오프라인이다. 회로의 구조와 세포 수는 공개된 커넥톰에서 "
            "가져왔지만 시냅스 데이터를 받아오지는 않으며, 표준 라이브러리 말고는 "
            "의존성이 없다. 무작위 투사는 고정 시드라서 어느 보드에 설치하든 "
            "같은 뇌가 자라고, 학습 파일을 다른 보드로 옮겨도 뜻이 통한다."
        ),
        commands=[
            ("updev fly sniff", "지금 이 보드가 어떤 냄새인지 (학습 안 함)"),
            ("updev fly learn", "지금 상태를 정상으로 각인 — 대여섯 번이면 자리잡음"),
            ("updev fly learn -n 4", "한 번 스캔해서 네 번 각인"),
            ("updev fly watch --quiet", "낯선 변화가 생길 때만 알림"),
            ("updev fly learn --as idle", "지금 상태에 이름 붙여 가르치기"),
            ("updev fly states", "가르친 상태들 + 지금은 어느 쪽인지"),
            ("updev fly yes", "방금 판정이 맞다고 승인 — 이름 다시 안 쳐도 됨"),
            ("updev fly yes <이름>", "판정이 틀렸을 때 정정"),
            ("updev fly undo", "말실수 취소 — 직전 학습 되돌리기"),
            ("updev fly calm 10m", "정비 중 — 10분간 놀라지 않기 (경보는 그대로)"),
            ("updev fly floppy", "붙어있는 플로피 드라이브 관리"),
            ("updev fly reflex teach <상태> '<명령>'", "그 상태가 되면 실행할 명령"),
            ("updev fly watch --act", "tty에 상주하며 반사 실행"),
            ("updev fly brain", "회로 구성과 학습된 기억"),
            ("updev fly forget", "전부 잊고 갓 부화한 상태로"),
        ],
    ),
    Topic(
        name="reflex",
        title="반사 — 날파리가 직접 실행하기",
        blurb="상태를 알아보면, 배운 명령을 돌린다",
        body=(
            "알아보기만 하는 버섯체는 회로의 절반이다. 출력 뉴런(MBON)은 "
            "전운동 뉴런이다 — '이 냄새를 안다'를 '그러니 이걸 해라'로 바꾸는 "
            "게 원래 하는 일이다.\n\n"
            "반사는 상태 하나에 명령 하나를 묶는 것이다. 날파리가 계속 냄새를 "
            "맡다가 아는 상태에 들어서면 배운 명령을 실행한다. 명령을 짜주는 건 "
            "아니다 — 그건 사람이 한 번 쓴다. 날파리가 기여하는 건 자기가 실제로 "
            "잘하는 것, 즉 '언제'다.\n\n"
            "명령을 실행하는 일은 sysfs를 읽는 것과 다르므로 네 가지 규칙이 "
            "붙는다:\n\n"
            "  1. 선천이 학습을 이긴다. 측면뿔이 경보 중이면 인식이 뭐라 하든 "
            "어떤 반사도 실행하지 않는다. 보드가 탈난 때야말로 뭔가를 자동으로 "
            "돌릴 최악의 순간이다.\n"
            "  2. 확신이 필요하다. 두 상태를 못 가르는 인식은 행동의 근거가 "
            "못 된다. `fly states` 가 쓰는 것과 같은 격차 판정을 쓴다.\n"
            "  3. 수준이 아니라 경계에서 반응한다. 상태에 '들어설 때' 한 번이지 "
            "머무는 내내가 아니다. 안 그러면 watch 가 몇 초마다 다시 돌린다.\n"
            "  4. 기본은 비무장. 가르치는 것과 사람 없이 돌게 두는 것은 서로 "
            "다른 결정이라 명령도 따로다 (--yes 필요).\n\n"
            "명령이 안전한지는 판단하지 않는다. 사람이 쓴 그대로 셸로 실행된다 — "
            "파이프도 리다이렉션도 친 대로 동작한다. 다만 dd·rm -rf·reboot 같은 "
            "패턴이 보이면 무장 전에 소리내어 짚어준다. 막지는 않는다. 한 번 "
            "치는 것과 스스로 도는 것의 차이가 안 보이게 되는 지점이 거기라서다.\n\n"
            "반사는 뇌 파일 '옆에' 저장된다. 가중치는 사구체가 바뀌면 무효가 "
            "되지만 '상태→명령' 바인딩은 그대로 유효하다. 수용체 하나 추가했다고 "
            "남의 명령을 지우는 건 말이 안 된다.\n\n"
            "명령에는 UPDEV_REFLEX_STATE 환경변수로 어느 상태가 불렀는지 들어온다."
        ),
        commands=[
            ("updev fly reflex teach floppy-ejected 'logger 빠짐'", "상태에 명령 묶기"),
            ("updev fly reflex test <상태> --run", "무장 없이 지금 한 번 돌려보기"),
            ("updev fly reflex arm <상태> --yes", "무장 — 이후 스스로 실행"),
            ("updev fly reflex list", "가르친 반사와 실행 이력"),
            ("updev fly watch --act", "tty에 상주하며 반응"),
            ("updev fly reflex arm <상태> --off", "무장 해제"),
        ],
    ),
    Topic(
        name="fdd",
        title="플로피 드라이브 관리",
        blurb="디스켓이 들어있나, 아직 읽히나, 배드섹터는 어디인가",
        body=(
            "`updev floppy`가 이미지를 만드는 쪽이라면 이쪽은 실물 드라이브와 "
            "디스켓을 다룬다.\n\n"
            "플로피는 '장치는 멀쩡한데 데이터는 아닌' 일이 일상인 유일한 매체다. "
            "30년 된 디스켓도 부트섹터는 즉시 읽히고 lsblk는 1.4M·online이라고 "
            "말하지만, 정작 필요한 섹터에서 I/O 오류가 난다. 알아낼 방법은 전 "
            "섹터를 읽어보는 것뿐이고 그게 --surface다.\n\n"
            "배드섹터는 틀린 게 아니라 '느리다'. 드라이브가 재시도하고 USB "
            "브리지가 또 재시도해서 섹터 하나에 수 초가 든다. 그래서 스캔은 "
            "트랙 단위로 읽고 실패한 트랙 안에서만 섹터별로 좁힌다 — 멀쩡한 "
            "디스켓은 한 번만 훑고, 망가진 디스켓만 필요한 곳에서 정밀 검사한다. "
            "개수 예산(give_up_after)만으로는 시간이 안 잡혀서 벽시계 예산도 "
            "같이 둔다 (기본 90초).\n\n"
            "33번 섹터 앞은 부트섹터·FAT 2벌·루트 디렉터리다. 여기가 깨지면 "
            "디스켓 전체를 잃고, 그 뒤가 깨지면 해당 파일만 잃는다 — 그래서 "
            "둘을 구분해서 보고한다.\n\n"
            "전부 읽기 전용이다. 이 모듈은 디스켓에 쓰지 않는다. 마운트도 하지 "
            "않는데, 죽어가는 플로피를 FAT 드라이버에 넘기면 재시도하다 USB "
            "브리지째 먹통이 되기 때문이다.\n\n"
            "결과는 날파리의 측면뿔로 들어간다. 보드가 아무리 익숙해도(novelty "
            "0.09) 배드섹터가 있으면 판정은 alarmed가 된다."
        ),
        commands=[
            ("updev fly floppy", "드라이브·디스켓 상태와 루트 디렉터리"),
            ("updev fly floppy --surface", "2,880섹터 전수 검사 (읽기 전용)"),
            ("updev fly floppy --surface --budget 0", "시간 제한 없이 끝까지"),
            ("updev floppy make -o art.img", "쓸 이미지 만들기"),
            ("updev tools", "이 드라이브로 뭘 할 수 있는지"),
        ],
    ),
    Topic(
        name="safety",
        title="안전",
        blurb="뭐가 읽기 전용이고 뭐가 아닌지",
        body=(
            "기본은 읽기 전용이다. 버스에 쓰거나 송신하는 동작은 전부 별도 "
            "서브커맨드로 빼고, 잘못하면 하드웨어가 상할 수 있는 건 --yes를 "
            "명시적으로 요구한다.\n\n"
            "I2C 주소 스캔은 EEPROM 구간(0x30-0x37, 0x50-0x5F)에서 쓰기 대신 "
            "읽기로 탐지한다. HAT EEPROM에 실수로 쓰는 사고를 막기 위해서다.\n\n"
            "root 권한은 필요 없다. I2C 주소 스캔에는 i2c 그룹, SPI에는 spi 그룹 "
            "멤버십이 필요하고, 없으면 그 사실을 알려준다.\n\n"
            "능동적으로 뭔가 하는 명령: net scan(패킷 전송), bt scan(무선 탐색), "
            "spi test/xfer(버스 구동), i2c write(칩에 쓰기), cam capture(촬영)."
        ),
        commands=[
            ("updev i2c write ... --yes", "쓰기는 --yes 필수"),
            ("updev spi xfer ... --yes", "송신은 --yes 필수"),
        ],
    ),
    Topic(
        name="panel",
        title="ST7735S 프론트 패널",
        blurb="스캔 결과를 물리 디스플레이에 띄우기",
        body=(
            "128x160 ST7735S를 updev의 세 번째 프론트엔드로 쓴다. CLI는 터미널에, "
            "`updev gui`는 Tk에, `updev panel`은 유리 위에 같은 스캔을 그린다.\n\n"
            "`updev panel boot`는 화면 세 개를 순서대로 보여준다. 스플래시(스캔 "
            "전에 바로 뜬다), 백엔드별 진행 상황(리포트가 도착할 때마다 한 줄씩 "
            "채워진다), 그리고 요약. 진행 화면이 핵심이다 — 버스 하나가 멎으면 "
            "끝까지 채워지지 않는 줄이 범인을 지목한다.\n\n"
            "요약 화면은 프로세스가 끝나도 그대로 남는다. 부팅 때 한 번 돌려두면 "
            "아무것도 실행하지 않은 채로 상태판이 된다 — "
            "`./install.sh --panel-service` 가 systemd 유닛을 만들어 등록한다. "
            "updev 가 어디 설치돼 있는지(체크아웃이냐 --user 휠이냐)에 따라 "
            "실행 경로가 달라지므로 유닛은 설치 시점에 생성된다.\n\n"
            "배선: VCC→3V3, GND→GND, SCL→GPIO11, SDA→GPIO10, RES→GPIO25, "
            "DC→GPIO24, CS→GPIO8(CE0), BLK→3V3.\n\n"
            "주의: 패널은 SPI0 CE0에 물려 있고 그 SPI0는 updev가 보고하는 버스이기도 "
            "하다. 패널이 그리는 동안 SPI0는 패널 자신 때문에 바쁘다. 실제로 "
            "관찰하고 싶은 장치는 CE1이나 SPI1로 분리해야 한다."
        ),
        commands=[
            ("updev panel test", "컬러바 + 모서리 마크 — 배선/BGR 확인"),
            ("updev panel boot", "스플래시 → 진행 → 요약"),
            ("updev panel boot --capture ~/frames", "PNG로도 저장 (패널 없이 확인)"),
            ("updev panel boot --bgr", "빨강/파랑이 바뀌어 보이면"),
            ("updev panel off", "화면 지우고 놓아주기"),
            ("./install.sh --panel-service", "부팅 시 자동 실행 등록"),
        ],
    ),
    Topic(
        name="json",
        title="JSON / 자동화",
        blurb="파이프로 넘기기",
        body=(
            "모든 명령에 --json이 붙는다. activity는 이벤트당 JSON 한 줄을 "
            "흘려보내므로 그대로 파이프에 물릴 수 있다.\n\n"
            "doctor는 --fail-on으로 종료 코드를 제어한다. 기본은 error 이상일 때 "
            "1을 반환하므로 CI나 헬스체크에 그대로 쓸 수 있다."
        ),
        commands=[
            ("updev --json scan | jq '.devices[] | select(.status==\"degraded\")'",
             "상태로 거르기"),
            ("updev --json doctor | jq '.counts'", "문제 개수만"),
            ("updev --json usb classify | jq '.devices[].class'", "분류 결과만"),
            ("updev --json activity | jq -r '.kind + \" \" + .label'", "이벤트 스트림"),
            ("updev doctor --fail-on warn", "경고만 있어도 종료코드 1"),
        ],
    ),
]


def topic_names() -> list[str]:
    return [t.name for t in TOPICS]


def find_topic(name: str) -> Topic | None:
    want = name.strip().lower()
    exact = next((t for t in TOPICS if t.name == want), None)
    if exact:
        return exact
    return next((t for t in TOPICS if t.name.startswith(want)), None)
