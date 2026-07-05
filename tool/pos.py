from pynput import mouse
import pyautogui

def on_click(x, y, button, pressed):
    if pressed:
        print(f"클릭 감지됨! 위치: ({x}, {y})")

# 마우스 리스너 실행
with mouse.Listener(on_click=on_click) as listener:
    print("마우스를 클릭하면 좌표가 표시됩니다. (종료하려면 Ctrl+C)")
    listener.join()
