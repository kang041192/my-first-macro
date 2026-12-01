import time

def start_program():
    print("=== 자동화 프로그램 v1.0 시작 ===")

    for i in range(1, 4):
        print(f"{i}번째 작업 실행 중...")
        time.sleep(1)  # 1초 대기

    print("=== 모든 작업이 완료되었습니다 ===")

if __name__ == "__main__":
    start_program()
