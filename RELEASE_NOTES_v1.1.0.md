# updev 1.1.0

라즈베리파이(그리고 웬만한 리눅스 보드) 하나에 물린 **모든 것**을 한 곳에서 보는 장치관리자.
LAN · USB · I2C · SPI · Serial/UART · IR · 카메라 · GPIO · 스토리지 · 블루투스 · NFC,
그리고 보드 자신까지.

```bash
updev                # 전체 스캔
updev watch          # 라이브 대시보드
updev doctor         # 뭐가 잘못됐는지 + 고치는 명령어까지
```

`rpi5`(버전_1) 이후 흩어져 있던 작업 네 갈래를 하나로 모은 릴리스다.

## 새로 생긴 것

**날파리가 보드를 관리한다** (`updev fly`) — 초파리 후각 학습 회로를 임계값 규칙 대신
쓴다. "80°C 넘으면 경고"는 *카메라 꽂은 이 파이는 원래 78°C*라는 걸 모르고, 새벽 3시에
카메라도 없이 71°C인 게 이상하다는 것도 모른다. 버섯체는 뉴런 2,000개로 바로 그 질문에
답한다 — 이 보드의 평소 냄새를 배우고, 달라지면 말한다. 측각(선천 경보)은 버섯체를
우회하므로 아무리 훈련시켜도 루트 파일시스템 꽉 찬 걸 무시하게 만들 수는 없다.
전부 오프라인, 표준 라이브러리만.

**플로피 실물 판별** (`updev floppy drive` / `surface`) — 서로 다른 세 질문을 따로
답한다. 드라이브가 붙었나(USB면 `bInterfaceSubClass 0x04` = UFI, 규격 강제), 어느
버스인가(UFI면 USB, `/sys/block/fd*`면 컨트롤러 직결), 디스켓이 들었나(빈 드라이브는
사라지지 않고 용량 0을 보고하므로 용량이 존재 판정). 그리고 네 번째 — 읽히나. 죽어가는
플로피는 필요한 섹터 직전까지 용량도 상태도 정상으로 보고하고 `lsblk`는 끝까지 문제
없다고 하므로, 2,880섹터를 다 읽는 수밖에 없다. 불량 섹터는 틀린 게 아니라 느리기
때문에 트랙 단위로 읽고 실패한 트랙에서만 섹터 단위로 내려간다. 전부 읽기 전용.

**IR 리모컨** (`updev ir`) — VS1838B 수신기, LG 에어컨 28비트 프레임을 풀어서 온도·모드·팬·체크섬까지.

**NFC** (`updev nfc`) — RC522 · PN532를 점퍼선으로. 배선표부터 주고, 물리고, 그 다음에
물어본다. CLI는 읽기만 하고 쓰기는 GUI 태그 에디터에만 있다.

그 외 — camtoy(카메라 + 신경망), `updev gui` 기기별 에디터, ST7735S 전면 패널,
`updev disk bench`, `updev hid watch`, reflex, algo, systemd 유닛.

## 고친 것

- **`install.sh`가 PEP 668 환경에서 설치에 실패하던 것.** Debian 12 이후 시스템
  파이썬은 `pip install`을 거부하고 `--user`도 예외가 아니다 — 이게 `rpi5` 받아서
  설치하면 바로 만나는 오류였다
- **오래된 setuptools에서 휠 빌드가 죽던 것.** `license = "MIT"`는 PEP 639라
  setuptools 77 이상이 필요한데 `requires`가 68로 적혀 있었다. 이제 격리 빌드로
  폴백한다
- **수용체 순서가 `Kind` enum에 묶여 있던 것.** 날파리의 발톱은 고정 슬롯 64개에
  배선되고 "추가 전용"을 약속하는데, 순서를 enum에서 끌어왔다. `Kind.IR`이 중간에
  들어가면서 뒤쪽 수용체가 전부 재배선됐다 — `Kind`를 추가할 때마다 학습된 기억이
  조용히 무효화되는 상태였다
- `BOOT_BUDGET` 중복 정의. tkinter 뒤에 숨어 있어서 헤드리스 보드가 부트섹터 예산을
  보고할 수 없었다
- 사구체 개수가 세 곳에서 52 / 51 / 54로 갈라져 있던 것

## 설치

```bash
git clone https://github.com/yunsee-jicsee-dev/updev && cd updev
sudo apt install python3-rich python3-click
./bin/updev                  # 설치 없이 바로

./install.sh                 # 백엔드 전부 + updev 명령 등록
pip install --user --no-deps --break-system-packages updev-1.1.0-py3-none-any.whl
```

기준 환경: Raspberry Pi 5 · Debian 13 (trixie) · Python 3.13.5
테스트 504개 통과, 17개 건너뜀(하드웨어·tkinter 필요).
