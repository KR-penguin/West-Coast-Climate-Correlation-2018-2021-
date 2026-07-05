import pandas as pd
import numpy as np
from datetime import datetime
import os

def preprocess_excel(filename):
    """
    엑셀 파일 전처리 함수
    - 결측치 처리
    - 이상치 제거 (IQR 방법)
    - 데이터 정렬
    - datetime 변환
    """
    print(f"\n{'='*60}")
    print(f"전처리 시작: {filename}")
    print(f"{'='*60}")
    
    # 파일 읽기
    df = pd.read_excel(filename)
    print(f"원본 데이터 크기: {df.shape}")
    print(f"컬럼: {df.columns.tolist()}")
    
    # 원본 데이터 정보
    print(f"\n[원본 데이터 요약]")
    print(df.describe())
    
    # 결측치 확인
    print(f"\n[결측치 확인]")
    missing = df.isnull().sum()
    if missing.sum() > 0:
        print(missing[missing > 0])
        print(f"총 결측치 개수: {missing.sum()}")
    else:
        print("결측치 없음")
    
    # DATE와 TIME을 합쳐서 datetime 객체로 변환
    try:
        df['datetime'] = pd.to_datetime(df['DATE'].astype(str) + ' ' + df['TIME'].astype(str))
        print(f"\n✓ datetime 컬럼 생성 완료")
    except Exception as e:
        print(f"✗ datetime 변환 실패: {e}")
        return None
    
    # 시간 순으로 정렬
    df = df.sort_values('datetime').reset_index(drop=True)
    print(f"✓ 시간순 정렬 완료")
    
    # 결측치 처리
    original_size = len(df)
    
    # P, T, S 컬럼의 결측치 확인
    for col in ['P', 'T', 'S']:
        if col in df.columns:
            null_count = df[col].isnull().sum()
            if null_count > 0:
                print(f"\n[{col} 결측치 처리]")
                print(f"  결측치 개수: {null_count}")
                # 선형 보간법으로 결측치 채우기
                df[col] = df[col].interpolate(method='linear', limit_direction='both')
                print(f"  ✓ 선형 보간법으로 결측치 처리 완료")
    
    # 이상치 제거 (IQR 방법)
    print(f"\n[이상치 제거 - IQR 방법]")
    for col in ['P', 'T', 'S']:
        if col in df.columns:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            outliers = ((df[col] < lower_bound) | (df[col] > upper_bound)).sum()
            if outliers > 0:
                print(f"  {col}: {outliers}개 이상치 발견")
                print(f"    범위: [{lower_bound:.2f}, {upper_bound:.2f}]")
                # 이상치를 NaN으로 변경 후 보간
                df.loc[(df[col] < lower_bound) | (df[col] > upper_bound), col] = np.nan
                df[col] = df[col].interpolate(method='linear', limit_direction='both')
                print(f"    ✓ 이상치 제거 및 보간 완료")
            else:
                print(f"  {col}: 이상치 없음")
    
    # 중복 제거
    duplicates = df.duplicated(subset=['datetime']).sum()
    if duplicates > 0:
        print(f"\n[중복 제거]")
        print(f"  중복 행 개수: {duplicates}")
        df = df.drop_duplicates(subset=['datetime'], keep='first')
        print(f"  ✓ 중복 제거 완료")
    
    # 최종 결과
    print(f"\n[전처리 결과]")
    print(f"원본 데이터: {original_size}행")
    print(f"전처리 후: {len(df)}행")
    print(f"제거된 데이터: {original_size - len(df)}행")
    
    # 전처리된 데이터 통계
    print(f"\n[전처리 후 데이터 요약]")
    print(df[['P', 'T', 'S']].describe())
    
    # 전처리된 파일 저장
    output_filename = filename.replace('.xlsx', '_preprocessed.xlsx')
    df.to_excel(output_filename, index=False)
    print(f"\n✓ 전처리 완료된 파일 저장: {output_filename}")
    
    # CSV 파일로도 저장
    csv_filename = filename.replace('.xlsx', '_preprocessed.csv')
    df.to_csv(csv_filename, index=False, encoding='utf-8-sig')
    print(f"✓ CSV 파일 저장: {csv_filename}")
    
    return df

def main():
    """메인 함수 - 4개의 xlsx 파일 전처리"""
    print("="*60)
    print("Excel 파일 전처리 프로그램")
    print("="*60)
    
    # 전처리할 파일 목록
    files = [
        '2901787.xlsx',
        '2901796.xlsx',
        '2901799.xlsx',
        '2901800.xlsx'
    ]
    
    # 각 파일이 존재하는지 확인
    existing_files = []
    for file in files:
        if os.path.exists(file):
            existing_files.append(file)
        else:
            print(f"⚠ 파일을 찾을 수 없습니다: {file}")
    
    if not existing_files:
        print("\n✗ 전처리할 파일이 없습니다.")
        return
    
    print(f"\n전처리할 파일: {len(existing_files)}개")
    print(f"파일 목록: {existing_files}")
    
    # 각 파일 전처리
    results = {}
    for file in existing_files:
        try:
            df = preprocess_excel(file)
            if df is not None:
                results[file] = df
        except Exception as e:
            print(f"\n✗ {file} 전처리 중 오류 발생: {e}")
    
    # 전체 결과 요약
    print("\n" + "="*60)
    print("전처리 완료 요약")
    print("="*60)
    print(f"총 처리된 파일: {len(results)}개")
    for file, df in results.items():
        print(f"  - {file}: {len(df)}행")
    
    # 모든 데이터 통합
    if len(results) > 0:
        print("\n[통합 데이터 생성]")
        all_data = []
        for file, df in results.items():
            df_copy = df.copy()
            df_copy['source_file'] = file.replace('.xlsx', '')
            all_data.append(df_copy)
        
        combined_df = pd.concat(all_data, ignore_index=True)
        combined_df = combined_df.sort_values('datetime').reset_index(drop=True)
        
        # 통합 파일 저장
        combined_df.to_excel('all_data_preprocessed.xlsx', index=False)
        combined_df.to_csv('all_data_preprocessed.csv', index=False, encoding='utf-8-sig')
        
        print(f"✓ 통합 데이터 저장 완료")
        print(f"  - all_data_preprocessed.xlsx ({len(combined_df)}행)")
        print(f"  - all_data_preprocessed.csv ({len(combined_df)}행)")
        
        print(f"\n[통합 데이터 요약]")
        print(combined_df.groupby('source_file').size())
    
    print("\n" + "="*60)
    print("모든 전처리 작업 완료!")
    print("="*60)

if __name__ == "__main__":
    main()
