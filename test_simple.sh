#!/bin/bash

echo "=== 간단한 테스트 실행 ==="

# 컨테이너가 실행 중인지 확인
if ! docker-compose ps | grep -q "linux-test"; then
    echo "컨테이너를 시작합니다..."
    docker-compose up -d
    sleep 5
fi

echo ""
echo "--- Go 테스트 ---"
docker-compose exec linux-test bash -c "cd /workspace/linux/go && go run main.go"

echo ""
echo "--- Python 테스트 ---"
docker-compose exec linux-test bash -c "cd /workspace/linux/python && python3 system_info.py"

echo ""
echo "테스트 완료!"
