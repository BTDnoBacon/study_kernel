package main

import (
	"fmt"
	"os/exec"
	"runtime"
)

func main() {
	fmt.Println("=== 리눅스 시스템 정보 테스트 ===")
	
	// Go 런타임 정보
	fmt.Printf("Go 버전: %s\n", runtime.Version())
	fmt.Printf("OS: %s\n", runtime.GOOS)
	fmt.Printf("아키텍처: %s\n", runtime.GOARCH)
	
	// 시스템 명령어 실행
	commands := []string{
		"uname -a",
		"cat /etc/os-release",
		"free -h",
		"df -h",
		"ps aux | head -10",
	}
	
	for _, cmd := range commands {
		fmt.Printf("\n--- %s ---\n", cmd)
		output, err := exec.Command("bash", "-c", cmd).Output()
		if err != nil {
			fmt.Printf("오류: %v\n", err)
		} else {
			fmt.Print(string(output))
		}
	}
}
