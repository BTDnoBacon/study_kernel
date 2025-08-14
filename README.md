# 리눅스 학습 환경

Ubuntu 기반 도커 환경에서 Go와 Python을 사용하여 리눅스 시스템을 학습하고 코드를 실행해볼 수 있는 환경입니다.

## 구성 요소

- **Dockerfile**: Ubuntu 22.04 기반, Go 1.21.5 및 Python 3 환경
- **Go 테스트**: 시스템 정보 수집 및 기능 테스트
- **Python 테스트**: 시스템 모니터링 및 기능 테스트
- **Docker Compose**: 편리한 컨테이너 관리

## 파일 구조

```
.
├── Dockerfile                 # 도커 이미지 정의
├── docker-compose.yml        # 도커 컴포즈 설정
├── start_container.sh       # 컨테이너 시작 스크립트
├── README.md                # 이 파일
└── linux/
    ├── go/
    │   ├── main.go          # Go 메인 프로그램
    │   └── system_test.go   # Go 테스트 파일
    └── python/
        ├── system_info.py   # Python 시스템 정보 수집
        ├── test_system.py   # Python 테스트 파일
        └── requirements.txt # Python 의존성
```

## 사용법

### 1. 빠른 시작 (권장)

```bash
chmod +x start_container.sh
./start_container.sh
```

### 2. 수동 실행

#### 도커 이미지 빌드

```bash
docker-compose build
```

#### 컨테이너 실행

```bash
docker-compose up -d
```

#### 컨테이너에 접속

```bash
docker-compose exec linux-test bash
```

### 3. 학습용 코드 실행 예시

#### Go 프로그램 실행

```bash
docker-compose exec linux-test bash -c "cd /workspace/linux/go && go run main.go"
```

#### Python 프로그램 실행

```bash
docker-compose exec linux-test bash -c "cd /workspace/linux/python && python system_info.py"
```

#### Go 테스트 실행 (선택사항)

```bash
docker-compose exec linux-test bash -c "cd /workspace/linux/go && go test -v ."
```

#### Python 테스트 실행 (선택사항)

```bash
docker-compose exec linux-test bash -c "cd /workspace/linux/python && python -m pytest test_system.py -v"
```

## 학습 내용

### Go 예제

- 시스템 명령어 실행 (`uname`, `ps`, `ip` 등)
- 파일 시스템 작업
- 프로세스 정보 수집
- 네트워크 정보 확인

### Python 예제

- 운영체제 타입 확인
- 시스템 리소스 모니터링 (CPU, 메모리, 디스크)
- 프로세스 관리
- 네트워크 인터페이스 확인
- 환경 변수 검증

## 컨테이너 정리

```bash
# 컨테이너 중지 및 제거
docker-compose down

# 이미지까지 제거
docker-compose down --rmi all
```

## 학습 팁

- 컨테이너 내부에서 시스템 명령어를 실행하므로 일부 결과는 호스트 시스템과 다를 수 있습니다.
- `psutil` 라이브러리는 컨테이너 환경에서 시스템 정보에 접근할 수 있어 학습에 유용합니다.
- 책의 예제 코드를 `linux/go/` 또는 `linux/python/` 디렉토리에 저장하고 실행해보세요.
- 코드를 수정한 후에는 `go run` 또는 `python` 명령어로 즉시 실행해볼 수 있습니다.
