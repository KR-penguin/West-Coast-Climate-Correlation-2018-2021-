import pandas as pd
import numpy as np
import os

def reduce_data_size():
    """
    전처리된 지상 관측 데이터의 크기를 줄입니다.
    1. 데이터 타입 최적화 (Downcasting)
    2. 범주형 데이터 변환
    3. 일별 평균으로 리샘플링
    """
    try:
        # 1. 데이터 로드
        input_filename = 'preprocessed_ground_observation.xlsx'
        if not os.path.exists(input_filename):
            print(f"오류: '{input_filename}' 파일을 찾을 수 없습니다.")
            return
            
        print(f"'{input_filename}' 파일을 읽는 중... (시간이 걸릴 수 있습니다)")
        df = pd.read_excel(input_filename)
        
        original_mem_usage = df.memory_usage(deep=True).sum() / (1024**2)
        print(f"\n--- 원본 데이터 정보 ---")
        print(f"초기 메모리 사용량: {original_mem_usage:.2f} MB")
        print(f"초기 데이터 행 수: {len(df)}")

        reduction_summary = []

        # 2. 데이터 타입 최적화 (Downcasting)
        print("\n1. 숫자형 데이터 타입 최적화 중...")
        for col in df.select_dtypes(include=['int', 'float']).columns:
            if df[col].dtype.kind == 'i': # 정수형
                df[col] = pd.to_numeric(df[col], downcast='integer')
            elif df[col].dtype.kind == 'f': # 실수형
                df[col] = pd.to_numeric(df[col], downcast='float')
        
        mem_after_downcast = df.memory_usage(deep=True).sum() / (1024**2)
        reduction_summary.append(f"데이터 타입 최적화(Downcasting): 숫자 열들을 더 작은 타입(예: float64 -> float32)으로 변환하여 메모리 사용량을 줄였습니다. (메모리: {original_mem_usage:.2f}MB -> {mem_after_downcast:.2f}MB)")

        # 3. 범주형 데이터 변환
        print("2. 문자열 데이터 타입 최적화 중...")
        for col in df.select_dtypes(include=['object']).columns:
            if df[col].nunique() / len(df) < 0.5: # 고유값 비율이 50% 미만인 경우
                df[col] = df[col].astype('category')

        mem_after_category = df.memory_usage(deep=True).sum() / (1024**2)
        reduction_summary.append(f"범주형 데이터 변환: 반복적인 문자열 열을 'category' 타입으로 변환하여 메모리를 추가로 최적화했습니다. (메모리: {mem_after_downcast:.2f}MB -> {mem_after_category:.2f}MB)")

        # 4. 일별 평균으로 리샘플링
        if '일시' in df.columns:
            print("3. 데이터를 일별 평균으로 리샘플링 중...")
            df['일시'] = pd.to_datetime(df['일시'])
            df.set_index('일시', inplace=True)
            
            # 숫자형 데이터는 평균으로, 범주형 데이터는 최빈값으로 집계
            numeric_cols = df.select_dtypes(include=np.number).columns
            categorical_cols = df.select_dtypes(exclude=np.number).columns

            agg_dict = {}
            for col in numeric_cols:
                agg_dict[col] = 'mean'
            for col in categorical_cols:
                agg_dict[col] = lambda x: x.mode()[0] if not x.mode().empty else np.nan

            df_resampled = df.resample('D').agg(agg_dict).reset_index()
            
            rows_before = len(df)
            rows_after = len(df_resampled)
            reduction_summary.append(f"데이터 리샘플링: 시간별 데이터를 '일별 평균'으로 재집계하여 데이터 행 수를 크게 줄였습니다. (행 수: {rows_before} -> {rows_after})")
            df_to_save = df_resampled
        else:
            reduction_summary.append("리샘플링 건너뜀: '일시' 열을 찾을 수 없습니다.")
            df_to_save = df

        final_mem_usage = df_to_save.memory_usage(deep=True).sum() / (1024**2)
        print(f"\n--- 최종 데이터 정보 ---")
        print(f"최종 메모리 사용량: {final_mem_usage:.2f} MB")
        print(f"최종 데이터 행 수: {len(df_to_save)}")

        # 5. 결과 저장
        output_filename = 'reduced_ground_observation.xlsx'
        print(f"\n결과를 '{output_filename}' 파일로 저장하는 중...")
        df_to_save.to_excel(output_filename, index=False)
        
        print(f"\n데이터 크기 축소가 완료되었습니다. 결과는 '{output_filename}' 파일에 저장되었습니다.")

        # --- Print Reduction Summary ---
        print("\n--- 데이터 크기 축소 방법 요약 ---")
        for i, summary in enumerate(reduction_summary, 1):
            print(f"{i}. {summary}")

    except Exception as e:
        print(f"데이터 크기 축소 중 오류가 발생했습니다: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    reduce_data_size()
