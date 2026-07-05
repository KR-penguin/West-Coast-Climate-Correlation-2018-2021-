import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import os

# 한글 폰트 설정
matplotlib.rcParams['font.family'] = 'Malgun Gothic'  # Windows
matplotlib.rcParams['axes.unicode_minus'] = False  # 마이너스 기호 깨짐 방지

# xlsx 파일 목록
excel_files = [
    '2901787.xlsx',
    '2901796.xlsx',
    '2901799.xlsx',
    '2901800.xlsx'
]

# 각 파일의 데이터 확인 및 시각화
for filename in excel_files:
    if os.path.exists(filename):
        print(f"\n{'='*50}")
        print(f"파일: {filename}")
        print('='*50)
        
        # 엑셀 파일 읽기
        df = pd.read_excel(filename)
        
        # 데이터 정보 출력
        print(f"\n데이터 형태: {df.shape}")
        print(f"\n컬럼: {df.columns.tolist()}")
        print(f"\n처음 5행:")
        print(df.head())
        
        # 숫자형 컬럼만 추출
        numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
        
        if len(numeric_columns) > 0:
            # 그래프 생성
            fig, axes = plt.subplots(len(numeric_columns), 1, 
                                    figsize=(12, 4*len(numeric_columns)))
            
            if len(numeric_columns) == 1:
                axes = [axes]
            
            for idx, col in enumerate(numeric_columns):
                axes[idx].plot(df.index, df[col], marker='o', linewidth=2)
                axes[idx].set_title(f'{filename} - {col}', fontsize=14, fontweight='bold')
                axes[idx].set_xlabel('Index', fontsize=12)
                axes[idx].set_ylabel(col, fontsize=12)
                axes[idx].grid(True, alpha=0.3)
            
            plt.tight_layout()
            
            # 그래프 저장
            output_filename = filename.replace('.xlsx', '_graph.png')
            plt.savefig(output_filename, dpi=150, bbox_inches='tight')
            print(f"\n그래프 저장: {output_filename}")
            
            plt.show()
        else:
            print("숫자형 데이터가 없습니다.")
    else:
        print(f"파일을 찾을 수 없습니다: {filename}")

print("\n\n모든 파일 처리 완료!")
