#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import unittest
import subprocess
import os
import tempfile
import platform

# psutil이 없을 경우를 대비한 예외 처리
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False
    print("경고: psutil 패키지가 설치되지 않았습니다. 일부 테스트가 건너뛰어집니다.")

class TestLinuxSystem(unittest.TestCase):
    """리눅스 시스템 기능 테스트 클래스"""
    
    def test_os_type(self):
        """운영체제 타입 테스트"""
        self.assertEqual(platform.system(), "Linux")
    
    def test_uname_command(self):
        """uname 명령어 테스트"""
        result = subprocess.run(['uname'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn("Linux", result.stdout)
    
    def test_file_system_operations(self):
        """파일 시스템 작업 테스트"""
        # 임시 파일 생성
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            test_content = "테스트 내용"
            f.write(test_content)
            temp_file = f.name
        
        try:
            # 파일 읽기 테스트
            with open(temp_file, 'r') as f:
                content = f.read()
            self.assertEqual(content, test_content)
            
            # 파일 권한 테스트
            stat = os.stat(temp_file)
            self.assertTrue(stat.st_mode & 0o644)
            
        finally:
            # 임시 파일 정리
            os.unlink(temp_file)
    
    def test_process_management(self):
        """프로세스 관리 테스트"""
        if not PSUTIL_AVAILABLE:
            self.skipTest("psutil이 설치되지 않았습니다")
            
        # 현재 프로세스 정보
        current_process = psutil.Process()
        self.assertIsNotNone(current_process.pid)
        self.assertIsNotNone(current_process.name())
        
        # 시스템 프로세스 목록
        processes = list(psutil.process_iter(['pid', 'name']))
        self.assertGreater(len(processes), 0)
    
    def test_system_resources(self):
        """시스템 리소스 테스트"""
        if not PSUTIL_AVAILABLE:
            self.skipTest("psutil이 설치되지 않았습니다")
            
        # CPU 정보
        cpu_count = psutil.cpu_count()
        self.assertGreater(cpu_count, 0)
        
        # 메모리 정보
        memory = psutil.virtual_memory()
        self.assertGreater(memory.total, 0)
        self.assertGreater(memory.available, 0)
        
        # 디스크 정보
        disk = psutil.disk_usage('/')
        self.assertGreater(disk.total, 0)
        self.assertGreater(disk.free, 0)
    
    def test_network_interfaces(self):
        """네트워크 인터페이스 테스트"""
        try:
            result = subprocess.run(['ip', 'addr'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0)
            self.assertGreater(len(result.stdout), 0)
        except FileNotFoundError:
            self.skipTest("ip 명령어를 사용할 수 없습니다")
    
    def test_system_commands(self):
        """기본 시스템 명령어 테스트"""
        commands = [
            ['ls', '/'],
            ['pwd'],
            ['whoami'],
            ['date']
        ]
        
        for cmd in commands:
            with self.subTest(cmd=cmd):
                result = subprocess.run(cmd, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0)
    
    def test_environment_variables(self):
        """환경 변수 테스트"""
        self.assertIn('PATH', os.environ)
        self.assertIn('HOME', os.environ)
        self.assertIn('USER', os.environ)

if __name__ == '__main__':
    unittest.main(verbosity=2)
