import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 한글 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

def visualize_ground_observation():
    """
    전처리된 지상 관측 데이터를 시각화합니다.
    """
    try:
        # 데이터 로드
        filename = 'preprocessed_ground_observation.xlsx'
        
        if not os.path.exists(filename):
            print(f"오류: '{filename}' 파일을 찾을 수 없습니다.")
            return
        
        print(f"'{filename}' 파일을 읽는 중...")
        df = pd.read_excel(filename)
        
        print("\n--- 데이터 기본 정보 ---")
        print(df.info())
        print("\n--- 데이터 처음 5행 ---")
        print(df.head())
        print("\n--- 데이터 열 목록 ---")
        print(df.columns.tolist())
        
        # 숫자형 열만 선택
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        if not numeric_cols:
            print("시각화할 숫자형 데이터가 없습니다.")
            return
        
        print(f"\n숫자형 열: {numeric_cols}")
        
        # 그래프 생성
        num_cols = len(numeric_cols)
        
        # 1. 시계열 그래프 (일시 열이 있는 경우)
        if '일시' in df.columns:
            print("\n시계열 그래프 생성 중...")
            df['일시'] = pd.to_datetime(df['일시'])
            df_sorted = df.sort_values('일시')
            
            cols_to_plot = min(4, num_cols)
            fig, axes = plt.subplots(cols_to_plot, 1, figsize=(15, 4 * cols_to_plot))
            if cols_to_plot == 1:
                axes = [axes]
            
            for i, col in enumerate(numeric_cols[:cols_to_plot]):
                axes[i].plot(df_sorted['일시'], df_sorted[col], linewidth=0.5, alpha=0.7)
                axes[i].set_title(f'{col} 시계열 변화', fontsize=12, fontweight='bold')
                axes[i].set_xlabel('일시', fontsize=10)
                axes[i].set_ylabel(col, fontsize=10)
                axes[i].grid(True, alpha=0.3)
            
            plt.tight_layout()
            plt.savefig('ground_observation_timeseries.png', dpi=300, bbox_inches='tight')
            print("✓ 시계열 그래프를 'ground_observation_timeseries.png'로 저장했습니다.")
            plt.close()
        
        # 2. 분포 히스토그램
        print("\n분포 히스토그램 생성 중...")
        cols_to_plot = min(6, num_cols)
        fig, axes = plt.subplots(cols_to_plot, 1, figsize=(12, 4 * cols_to_plot))
        if cols_to_plot == 1:
            axes = [axes]
        
        for i, col in enumerate(numeric_cols[:cols_to_plot]):
            axes[i].hist(df[col].dropna(), bins=50, edgecolor='black', alpha=0.7, color='steelblue')
            axes[i].set_title(f'{col} 분포', fontsize=12, fontweight='bold')
            axes[i].set_xlabel(col, fontsize=10)
            axes[i].set_ylabel('빈도', fontsize=10)
            axes[i].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig('ground_observation_distribution.png', dpi=300, bbox_inches='tight')
        print("✓ 분포 히스토그램을 'ground_observation_distribution.png'로 저장했습니다.")
        plt.close()
        
        # 3. 박스플롯 (이상치 확인)
        print("\n박스플롯 생성 중...")
        fig, ax = plt.subplots(figsize=(15, 8))
        cols_to_plot = numeric_cols[:10]
        df[cols_to_plot].boxplot(ax=ax, vert=False)
        ax.set_title('주요 변수들의 박스플롯 (이상치 확인)', fontsize=14, fontweight='bold')
        ax.set_xlabel('값', fontsize=12)
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('ground_observation_boxplot.png', dpi=300, bbox_inches='tight')
        print("✓ 박스플롯을 'ground_observation_boxplot.png'로 저장했습니다.")
        plt.close()
        
        # 4. 상관관계 히트맵
        if len(numeric_cols) > 1:
            print("\n상관관계 히트맵 생성 중...")
            fig, ax = plt.subplots(figsize=(14, 12))
            cols_to_plot = numeric_cols[:15]
            correlation = df[cols_to_plot].corr()
            sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm', 
                       center=0, ax=ax, square=True, linewidths=1, cbar_kws={"shrink": 0.8})
            ax.set_title('변수 간 상관관계 히트맵', fontsize=14, fontweight='bold', pad=20)
            plt.tight_layout()
            plt.savefig('ground_observation_correlation.png', dpi=300, bbox_inches='tight')
            print("✓ 상관관계 히트맵을 'ground_observation_correlation.png'로 저장했습니다.")
            plt.close()
        
        # 5. 기초 통계량 출력
        print("\n--- 기초 통계량 ---")
        print(df[numeric_cols].describe())
        
        print("\n\n=== 모든 그래프 생성이 완료되었습니다! ===")
        print("생성된 파일 목록:")
        if '일시' in df.columns:
            print("  - ground_observation_timeseries.png")
        print("  - ground_observation_distribution.png")
        print("  - ground_observation_boxplot.png")
        if len(numeric_cols) > 1:
            print("  - ground_observation_correlation.png")
        
    except Exception as e:
        print(f"시각화 중 오류가 발생했습니다: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    visualize_ground_observation()
