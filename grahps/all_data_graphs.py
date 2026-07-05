import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

# 한글 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# 엑셀 파일 읽기
df = pd.read_excel('all_data_preprocessed.xlsx')

# datetime 열이 문자열인 경우 datetime 객체로 변환
if not pd.api.types.is_datetime64_any_dtype(df['datetime']):
    df['datetime'] = pd.to_datetime(df['datetime'])

# 시간 순으로 정렬
df = df.sort_values('datetime')

# 3개의 서브플롯 생성 (P, T, S)
fig, axes = plt.subplots(3, 1, figsize=(14, 12))

# P (압력) 그래프
axes[0].plot(df['datetime'], df['P'], marker='o', linewidth=2, markersize=4, color='#1f77b4')
axes[0].set_title('압력(P)', fontsize=16, fontweight='bold', pad=15)
axes[0].set_ylabel('압력 (P)', fontsize=12)
axes[0].grid(True, alpha=0.3, linestyle='--')
axes[0].xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d %H:%M'))
axes[0].tick_params(axis='x', rotation=45, labelsize=10)

# T (온도) 그래프
axes[1].plot(df['datetime'], df['T'], marker='o', linewidth=2, markersize=4, color='#ff7f0e')
axes[1].set_title('온도(T)', fontsize=16, fontweight='bold', pad=15)
axes[1].set_ylabel('온도 (T)', fontsize=12)
axes[1].grid(True, alpha=0.3, linestyle='--')
axes[1].xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d %H:%M'))
axes[1].tick_params(axis='x', rotation=45, labelsize=10)

# S (염분) 그래프
axes[2].plot(df['datetime'], df['S'], marker='o', linewidth=2, markersize=4, color='#2ca02c')
axes[2].set_title('염분(S)', fontsize=16, fontweight='bold', pad=15)
axes[2].set_xlabel('날짜 및 시간', fontsize=12)
axes[2].set_ylabel('염분 (S)', fontsize=12)
axes[2].grid(True, alpha=0.3, linestyle='--')
axes[2].xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d %H:%M'))
axes[2].tick_params(axis='x', rotation=45, labelsize=10)

# 레이아웃 조정
plt.tight_layout()

# 그래프 저장
plt.savefig('all_data_graphs.png', dpi=150, bbox_inches='tight')
print("그래프 저장 완료: all_data_graphs.png")

# 그래프 표시
plt.show()
