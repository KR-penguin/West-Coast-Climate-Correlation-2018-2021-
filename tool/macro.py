import pyautogui
import time
from pynput import keyboard
import threading

# 전역 변수로 프로그램 종료 플래그
stop_flag = False

def on_press(key):
    """키보드 이벤트 리스너 - 'p' 키 누르면 프로그램 종료"""
    global stop_flag
    try:
        if key.char == 'p' or key.char == 'P':
            print("\n'P' 키가 눌렸습니다. 프로그램을 종료합니다.")
            stop_flag = True
            return False  # 리스너 종료
    except AttributeError:
        pass

def perform_action(x, y, number):
    """지정된 위치에서 액션 수행"""
    print(f"위치 ({x}, {y})에서 작업 {number:03d} 수행 중...")
    
    # 1. 클릭
    pyautogui.click(x, y)
    
    # 2. 0.3초 대기
    time.sleep(0.3)
    
    # 3. Ctrl + S 누르기
    pyautogui.hotkey('ctrl', 's')
    
    # 4. 0.3초 대기
    time.sleep(0.3)
    
    # 5. 숫자 입력 (001, 002, 003 형식)
    pyautogui.write(f"{number:03d}")
    
    # 6. Enter 키 누르기
    pyautogui.press('enter')
    
    print(f"작업 {number:03d} 완료!")

def main():
    global stop_flag
    
    print("=" * 60)
    print("매크로 프로그램 시작")
    print("=" * 60)
    
    # 시작 번호 입력받기
    while True:
        try:
            start_number = int(input("시작 번호를 입력하세요 (예: 1, 50, 100): "))
            if start_number < 1:
                print("1 이상의 숫자를 입력해주세요.")
                continue
            break
        except ValueError:
            print("올바른 숫자를 입력해주세요.")
    
    print(f"\n시작 번호: {start_number:03d}")
    print("5초 후에 시작됩니다. 시작 위치로 마우스를 이동해주세요.")
    print("프로그램 실행 중 'P' 키를 누르면 언제든지 종료됩니다.")
    print("=" * 60)
    
    # 5초 대기
    for i in range(5, 0, -1):
        if stop_flag:
            return
        print(f"{i}초 남음...")
        time.sleep(1)
    
    # 시작 위치 기록
    start_x, start_y = pyautogui.position()
    print(f"\n시작 위치: ({start_x}, {start_y})")
    print("매크로 실행을 시작합니다!\n")
    
    # 키보드 리스너 시작
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    
    # 무한 반복
    counter = start_number
    current_y = start_y
    repeat_count = 0  # 반복 횟수 카운터
    
    try:
        while not stop_flag:
            # 현재 위치에서 액션 수행
            perform_action(start_x, current_y, counter)
            
            # 다음 위치로 이동 (y 좌표 -70)
            counter += 1
            current_y -= 72
            repeat_count += 1
            
            # 짧은 대기 (다음 작업 전)
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        print("\n\n프로그램이 사용자에 의해 중단되었습니다.")
    
    listener.stop()
    print("\n프로그램을 종료합니다.")

if __name__ == "__main__":
    # pyautogui 설정
    pyautogui.PAUSE = 0.1  # 각 pyautogui 명령 사이 기본 대기 시간
    pyautogui.FAILSAFE = True  # 마우스를 화면 좌측 상단 모서리로 이동하면 긴급 종료
    
    main()
