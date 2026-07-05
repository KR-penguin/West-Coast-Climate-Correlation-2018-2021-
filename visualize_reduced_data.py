import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import os

def visualize_reduced_data():
    """
    축소된 지상 관측 데이터를 사용하여 시계열 그래프를 생성합니다.
    """
    try:
        # 1. 데이터 로드
        filename = 'reduced_ground_observation.xlsx'
        if not os.path.exists(filename):
            print(f"오류: '{filename}' 파일을 찾을 수 없습니다.")
            return

        print(f"'{filename}' 파일을 읽는 중...")
        df = pd.read_excel(filename)

        # 한글 폰트 설정
        plt.rcParams['font.family'] = 'Malgun Gothic'
        plt.rcParams['axes.unicode_minus'] = False

        # 2. 데이터 준비
        if '일시' not in df.columns:
            print("오류: '일시' 열을 찾을 수 없습니다. 시계열 그래프를 그릴 수 없습니다.")
            return
            
        # '일시' 열을 datetime 객체로 변환
        df['일시'] = pd.to_datetime(df['일시'])
        df = df.sort_values('일시')

        # 숫자형 열 선택 (상위 3개)
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        if len(numeric_cols) == 0:
            print("오류: 그래프로 표현할 숫자 데이터가 없습니다.")
            return
        
        cols_to_plot = numeric_cols[:3]
        print(f"\n다음 변수들에 대한 그래프를 생성합니다: {cols_to_plot}")

        # 3. 그래프 생성
        fig, axes = plt.subplots(len(cols_to_plot), 1, figsize=(14, 4 * len(cols_to_plot)), sharex=True)
        if len(cols_to_plot) == 1:
            axes = [axes]

        for i, col in enumerate(cols_to_plot):
            axes[i].plot(df['일시'], df[col], marker='o', linestyle='-', linewidth=1.5, markersize=3, alpha=0.8)
            axes[i].set_title(f'{col}의 일별 평균 변화', fontsize=16, fontweight='bold', pad=15)
            axes[i].set_ylabel(f'{col} (일 평균)', fontsize=12)
            axes[i].grid(True, alpha=0.4, linestyle='--')
            axes[i].tick_params(axis='y', labelsize=10)

        # 마지막 그래프에만 x축 라벨 설정
        axes[-1].set_xlabel('날짜', fontsize=12)
        axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        axes[-1].xaxis.set_major_locator(mdates.MonthLocator(interval=3))
        plt.setp(axes[-1].get_xticklabels(), rotation=30, ha="right")

        # 4. 레이아웃 조정 및 저장
        plt.tight_layout(pad=2.0)
        output_filename = 'reduced_data_graphs.png'
        plt.savefig(output_filename, dpi=150, bbox_inches='tight')
        
        print(f"\n그래프 저장이 완료되었습니다: '{output_filename}'")

    except Exception as e:
        print(f"그래프 생성 중 오류가 발생했습니다: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    visualize_reduced_data()
