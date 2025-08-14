package main

import (
	"os"
	"os/exec"
	"testing"
	"strings"
)

func TestSystemCommands(t *testing.T) {
	// uname 명령어 테스트
	output, err := exec.Command("uname").Output()
	if err != nil {
		t.Errorf("uname 명령어 실행 실패: %v", err)
	}
	if !strings.Contains(string(output), "Linux") {
		t.Errorf("예상된 Linux가 출력에 포함되지 않음: %s", string(output))
	}
}

func TestFileSystem(t *testing.T) {
	// 파일 시스템 테스트
	testFile := "/tmp/test_file"
	
	// 파일 생성
	err := os.WriteFile(testFile, []byte("테스트 내용"), 0644)
	if err != nil {
		t.Errorf("테스트 파일 생성 실패: %v", err)
	}
	defer os.Remove(testFile)
	
	// 파일 읽기
	content, err := os.ReadFile(testFile)
	if err != nil {
		t.Errorf("테스트 파일 읽기 실패: %v", err)
	}
	
	if string(content) != "테스트 내용" {
		t.Errorf("파일 내용이 일치하지 않음. 예상: '테스트 내용', 실제: '%s'", string(content))
	}
}

func TestProcessInfo(t *testing.T) {
	// 프로세스 정보 테스트
	output, err := exec.Command("ps", "aux").Output()
	if err != nil {
		t.Errorf("ps 명령어 실행 실패: %v", err)
	}
	
	if len(output) == 0 {
		t.Error("프로세스 정보가 비어있음")
	}
}

func TestNetworkInfo(t *testing.T) {
	// 네트워크 정보 테스트
	output, err := exec.Command("ip", "addr").Output()
	if err != nil {
		t.Errorf("ip addr 명령어 실행 실패: %v", err)
	}
	
	if len(output) == 0 {
		t.Error("네트워크 정보가 비어있음")
	}
}
