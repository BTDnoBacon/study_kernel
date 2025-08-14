#!/bin/bash

echo "=== 리눅스 학습 환경 시작 ==="
echo "책을 보면서 코드를 입력하고 실행해보세요!"

# 도커 이미지 빌드 (처음 한 번만)
if [[ "$(docker images -q linux-test-env 2> /dev/null)" == "" ]]; then
    echo "도커 이미지를 빌드합니다... (처음 실행 시에만 필요)"
    docker-compose build
fi

# 컨테이너 실행
echo "컨테이너를 시작합니다..."
docker-compose up -d

echo ""
echo "✅ 컨테이너가 실행되었습니다!"
echo ""
echo "📚 사용 방법:"
echo "1. 컨테이너에 접속: docker-compose exec linux-test bash"
echo "2. Go 코드 실행: cd /workspace/linux/go"
echo "3. Python 코드 실행: cd /workspace/linux/python"
echo "4. 컨테이너 종료: docker-compose down"
echo ""
echo "🚀 컨테이너에 접속하려면 아래 명령어를 입력하세요:"
echo "docker-compose exec linux-test bash"
