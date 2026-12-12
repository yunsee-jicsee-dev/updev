# 변경 이력

이 프로젝트는 [유의적 버전](https://semver.org/lang/ko/)을 따른다.

## [1.1.0] — 2026-12-12

브랜치 네 갈래를 하나로 모으고, 플로피 실물 판별을 완성했다.

### 추가
- **IR 리모컨 백엔드** — VS1838B 수신기, LG 에어컨 28비트 프레임 해독
  (모드·팬·체크섬), `updev ir status` / `watch` / `decode`
- **날파리 뇌** (`updev/flybrain.py`) — 초파리 후각 학습 회로를 임계값 규칙
  대신 쓴다. 이 보드의 평소 냄새를 배우고 달라지면 말한다. 전부 오프라인,
  표준 라이브러리만. `updev fly` 아래 10개 명령
- **플로피 실물 드라이브** (`updev/fdd.py`) — 드라이브·디스켓·버스를 각각
  판별한다. 2,880섹터 표면 검사, 앞 33섹터 손상 별도 구분. 전부 읽기 전용
- `updev floppy drive` / `updev floppy surface` — 날파리를 거치지 않고
  쓸 수 있는 독립 명령
- **버스 종류 판정** (`Transport`) — USB(UFI)와 플로피 컨트롤러 직결을
  구분한다. 전에는 USB만 찾았으므로 "이 드라이브는 USB"가 증거가 아니라
  구성상 참이었다. 컨트롤러 직결은 `/sys/block/fd*`로 찾는다
- NFC (RC522·PN532), camtoy, GUI 패널, ST7735S 전면 패널, reflex, algo,
  bench, hid, systemd 유닛
- README에 날파리·플로피 실물 절 (브랜치가 코드만 올리고 문서화하지 않았다)

### 고침
- `install.sh`가 PEP 668 환경에서 휠 설치에 실패하던 것. Debian 12 이후
  시스템 파이썬은 `pip install`을 거부하고 `--user`도 예외가 아니다
- 오래된 setuptools에서 휠 빌드가 죽던 것. `license = "MIT"`는 PEP 639라
  setuptools 77 이상이 필요한데 `requires`가 68로 적혀 있었다
- **수용체 순서가 `Kind` enum에 묶여 있던 것.** 발톱은 고정 슬롯 64개에
  배선되고 주석이 "append-only order"를 약속하는데, 순서를 enum에서
  끌어왔다. `Kind.IR`이 중간에 들어가면서 `state:empty-bay`가 슬롯 50→51로
  밀려 뒤쪽 수용체가 전부 재배선됐다 — `Kind`를 중간에 추가할 때마다 학습된
  기억이 조용히 무효화되는 상태였다. 순서를 `_FROZEN_GLOMERULI`로 데이터화
- `BOOT_BUDGET`이 두 곳에 정의돼 있던 것. `gui/floppy.py`가 `0x1FE - 0x3E`로
  중복 선언했고 tkinter 뒤에 숨어 있어서, 헤드리스 보드가 부트섹터 예산을
  보고할 수 없었다. `floppy.py` 한 곳으로 모았다
- 사구체 개수가 세 곳에서 서로 달랐다 (52 / 51 / 54). 프로즈에서 숫자를
  빼고 `updev fly brain`이 실시간 값을 보고하게 했다. 51은 실제 초파리의
  생물학적 상수이고 우리 수용체 수가 아니다

### 바뀜
- 버전 문자열을 1.1.0으로 통일 (`pyproject.toml`, `updev/__init__.py`,
  `updev -V`)
- `floppy` 명령 그룹이 이미지 생성뿐 아니라 실물 드라이브까지 다룬다

## [1.1.0-rc] — 2026-10-04

첫 번째 정식 태그 릴리스. 코드는 `rpi5` 태그(버전_1)에서 공개한 것과 같은 계보이고,
이번 릴리스에서 배포 가능한 형태로 정리했다.

### 추가
- MIT 라이선스 — 저장소를 오픈소스로 공개
- `PACKAGES.md` — 실제로 import·호출하는 것만 추린 의존성 목록
  (필수 2개 / 선택 하드웨어 7개 / 외부 CLI 도구), apt·pip 이름과 검증된 버전,
  각 패키지가 빠질 때 잃는 기능까지 명시
- `install.sh` — `--core` / `--tools` / `--dry-run` 옵션. 이미 설치된 apt 패키지는 건너뛴다
- `pyproject.toml` + `requirements.txt` / `requirements-hardware.txt` / `requirements-dev.txt`
  — 필수·하드웨어·개발 의존성 3분할, 휠과 sdist 빌드 가능
- `README.md` — 설치부터 USB 판정 근거, 플로피 VM 부팅, 안전 수칙, 구조까지 전체 설명서
- `CHANGELOG.md` — 이 문서

### 바뀜
- 버전 문자열을 1.1.0으로 통일 (`pyproject.toml`, `updev/__init__.py`, `updev -V`)

## [rpi5] — 2026-08-10

최초 공개. `upp_linux_rpi_only_maybe_sorry_v1.zip`로 배포.
