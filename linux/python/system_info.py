#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
import platform
import json

# psutil이 없을 경우를 대비한 예외 처리
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False
    print("경고: psutil 패키지가 설치되지 않았습니다. 일부 정보가 표시되지 않습니다.")

def run_command(cmd):
    """명령어를 실행하고 결과를 반환합니다."""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.stdout, result.stderr, result.returncode
    except Exception as e:
        return "", str(e), -1

def get_system_info():
    """시스템 기본 정보를 수집합니다."""
    print("=== 리눅스 시스템 정보 (Python) ===")
    
    # Python 정보
    print(f"Python 버전: {platform.python_version()}")
    print(f"OS: {platform.system()}")
    print(f"OS 버전: {platform.release()}")
    print(f"아키텍처: {platform.machine()}")
    
    if PSUTIL_AVAILABLE:
        # CPU 정보
        print(f"CPU 개수: {psutil.cpu_count()}")
        print(f"CPU 사용률: {psutil.cpu_percent(interval=1)}%")
        
        # 메모리 정보
        memory = psutil.virtual_memory()
        print(f"총 메모리: {memory.total // (1024**3)} GB")
        print(f"사용 가능한 메모리: {memory.available // (1024**3)} GB")
        print(f"메모리 사용률: {memory.percent}%")
        
        # 디스크 정보
        disk = psutil.disk_usage('/')
        print(f"총 디스크 공간: {disk.total // (1024**3)} GB")
        print(f"사용 가능한 디스크 공간: {disk.free // (1024**3)} GB")
        print(f"디스크 사용률: {((disk.total - disk.free) / disk.total) * 100:.1f}%")
    else:
        print("psutil이 설치되지 않아 상세한 시스템 정보를 표시할 수 없습니다.")

def run_system_commands():
    """시스템 명령어들을 실행합니다."""
    commands = [
        "uname -a",
        "cat /etc/os-release",
        "free -h",
        "df -h",
        "ps aux | head -10",
        "ip addr show",
        "systemctl status --no-pager -l | head -20"
    ]
    
    for cmd in commands:
        print(f"\n--- {cmd} ---")
        stdout, stderr, returncode = run_command(cmd)
        
        if returncode == 0:
            print(stdout)
        else:
            print(f"오류 (코드: {returncode}): {stderr}")

def main():
    try:
        get_system_info()
        run_system_commands()
    except Exception as e:
        print(f"오류 발생: {e}")

if __name__ == "__main__":
    main()
