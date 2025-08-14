FROM ubuntu:22.04

# 환경 변수 설정
ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Asia/Seoul

# 시스템 패키지 업데이트 및 필요한 패키지 설치
RUN apt-get update && apt-get install -y \
    curl \
    wget \
    git \
    build-essential \
    python3 \
    python3-pip \
    vim \
    nano \
    htop \
    && rm -rf /var/lib/apt/lists/*

# Go 설치
RUN wget https://go.dev/dl/go1.21.5.linux-amd64.tar.gz \
    && tar -C /usr/local -xzf go1.21.5.linux-amd64.tar.gz \
    && rm go1.21.5.linux-amd64.tar.gz

# Go 환경 변수 설정
ENV PATH=$PATH:/usr/local/go/bin
ENV GOPATH=/go
ENV PATH=$PATH:$GOPATH/bin

# 작업 디렉토리 생성
WORKDIR /workspace

# Python 패키지 전역 설치
RUN pip3 install psutil pytest

# 테스트 파일들을 복사
COPY linux/ ./linux/

# Go 모듈 초기화 (go.mod 파일이 없을 때만)
RUN cd linux/go && \
    if [ ! -f go.mod ]; then \
        go mod init linux-test; \
    fi

# 기본 명령어 설정
CMD ["/bin/bash"]
