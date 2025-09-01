import pyautogui
import time
import os
import random
import tkinter as tk

def main():
    """
    미리 지정된 설정으로 화면 캡처와 마우스 클릭을 반복하는 프로그램입니다.
    시작 전 캡처 영역을 오버레이로 미리 보여줍니다.
    """
    # --- 미리 지정된 설정 값 ---
    DELAY_SECONDS = 0.4
    CAPTURE_X1, CAPTURE_Y1 = 459, 302
    CAPTURE_X2, CAPTURE_Y2 = 2199, 1233
    # --- 설정 끝 ---

    print("--- 화면 자동 캡처 및 마우스 클릭 프로그램 (배치 반복 모드) ---")
    print("미리 저장된 설정으로 작업을 시작합니다.")
    print(f"  - 기본 대기 시간: {DELAY_SECONDS}초")
    print(f"  - 캡처 영역: ({CAPTURE_X1}, {CAPTURE_Y1}) 부터 ({CAPTURE_X2}, {CAPTURE_Y2}) 까지")

    # --- 캡처 영역 미리보기 오버레이 표시 ---
    try:
        preview_window = tk.Tk()
        preview_window.attributes('-alpha', 0.3)  # 창 투명도 (30%)
        preview_window.attributes('-topmost', True) # 항상 위에 표시
        preview_window.configure(bg='red') # 배경색
        preview_window.overrideredirect(True) # 창 테두리 및 제목 표시줄 제거

        capture_width = CAPTURE_X2 - CAPTURE_X1
        capture_height = CAPTURE_Y2 - CAPTURE_Y1
        preview_window.geometry(f'{capture_width}x{capture_height}+{CAPTURE_X1}+{CAPTURE_Y1}')
        
        label = tk.Label(preview_window, text="캡처 영역 미리보기", bg='red', fg='white', font=("Malgun Gothic", 16, "bold"))
        label.pack(expand=True)
        
        print("\n[알림] 화면에 캡처될 영역이 붉은 색으로 표시됩니다.")
        input("▶ 확인 후 Enter 키를 누르면 미리보기가 사라지고 프로그램이 시작됩니다...")
        
        preview_window.destroy() # 미리보기 창 닫기
    except tk.TclError:
        print("\n[경고] GUI 환경이 아니거나 권한 문제로 미리보기를 표시할 수 없습니다. 그대로 진행합니다.")
    except Exception as e:
        print(f"\n[오류] 미리보기 중 오류가 발생했습니다: {e}")

    batch_count = 1
    # 프로그램을 무한 반복시키기 위한 외부 루프
    while True:
        print(f"\n--- 🚀 배치 {batch_count} 시작 ---")

        # --- 1. 반복 횟수만 입력 받기 ---
        try:
            num_repeats_str = input(f"▶ 배치 {batch_count}에서 반복할 횟수를 입력하세요 (종료하려면 0 또는 Enter): ")
            if not num_repeats_str or int(num_repeats_str) <= 0:
                print("프로그램을 종료합니다.")
                break
            num_repeats = int(num_repeats_str)
        except ValueError:
            print("잘못된 입력입니다. 프로그램을 종료합니다.")
            break

        # --- 2. 지정된 값으로 캡처 영역 계산 ---
        capture_width = CAPTURE_X2 - CAPTURE_X1
        capture_height = CAPTURE_Y2 - CAPTURE_Y1
        
        if capture_width <= 0 or capture_height <= 0:
            print("오류: 코드에 지정된 좌표값이 올바르지 않습니다. 확인해주세요.")
            return
            
        capture_region = (CAPTURE_X1, CAPTURE_Y1, capture_width, capture_height)

        # --- 3. 배치별 캡처 파일 저장 폴더 생성 ---
        folder_name = f"captures_batch_{batch_count}"
        os.makedirs(folder_name, exist_ok=True)
        print(f"'{folder_name}' 폴더에 캡처 파일이 저장됩니다.\n")

        # --- 4. 작업 시작 전 카운트다운 ---
        print("잠시 후 작업을 시작합니다. 준비해주세요!")
        print("[중요] 5초 안에 클릭할 위치로 마우스 커서를 이동시키세요!")
        for i in range(5, 0, -1):
            print(f"{i}...")
            time.sleep(1)
        print("\n--- 작업 시작! ---")

        # --- 5. 메인 루프: 캡처 및 클릭 반복 ---
        try:
            for i in range(1, num_repeats + 1):
                filename = os.path.join(folder_name, f"capture_{i:03d}.png")
                
                pyautogui.screenshot(filename, region=capture_region)
                time.sleep(0.1) 
                pyautogui.click()
                
                print(f"[{i}/{num_repeats}] {filename} 저장 완료, 마우스 클릭 완료.")
                
                random_factor = random.uniform(0.88, 1.12) 
                actual_delay = DELAY_SECONDS * random_factor
                actual_delay = max(0.1, actual_delay) 
                
                print(f"  > 다음 작업까지 {actual_delay:.2f}초 대기 (기본 {DELAY_SECONDS}초)")
                
                time.sleep(actual_delay)

        except pyautogui.FailSafeException:
            print("\n** 비상 정지! ** 사용자가 마우스를 화면 구석으로 이동하여 프로그램을 종료합니다.")
            break 
        except Exception as e:
            print(f"\n오류가 발생하여 프로그램을 종료합니다: {e}")
            break 
        
        print(f"\n--- ✅ 배치 {batch_count} 완료 ---")
        input("▶ 다음 배치를 시작하려면 Enter 키를 누르세요...")
        batch_count += 1


if __name__ == "__main__":
    main()

