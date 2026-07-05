import pandas as pd
import os

def preprocess_ground_observation():
    """
    This function preprocesses ground observation data from 2018 to 2021.
    It reads multiple Excel files, merges them, handles missing values,
    converts data types, removes duplicates, and saves the result to a new Excel file.
    Finally, it prints a summary of the preprocessing steps.
    """
    try:
        # Define the path to the directory containing the Excel files
        data_dir = '지상 관측'

        # Check if the directory exists
        if not os.path.isdir(data_dir):
            print(f"오류: '{data_dir}' 디렉토리를 찾을 수 없습니다.")
            print("현재 작업 디렉토리:", os.getcwd())
            return

        # List all Excel files in the directory for the specified years
        files = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.endswith('.xlsx') and any(year in f for year in ['2018', '2019', '2020', '2021'])]

        if not files:
            print(f"오류: '{data_dir}' 디렉토리에서 2018-2021년 Excel 파일을 찾을 수 없습니다.")
            return

        print("다음 파일들을 전처리합니다:")
        for f in files:
            print(f"- {f}")

        # Read and concatenate all Excel files
        all_data = pd.concat([pd.read_excel(f) for f in files], ignore_index=True)

        print("\n--- 전처리 전 데이터 정보 ---")
        all_data.info(verbose=False)
        print(f"초기 데이터 행 수: {len(all_data)}")
        print("\n초기 결측치 수:")
        print(all_data.isnull().sum())

        # --- Preprocessing Steps ---
        preprocessing_summary = []

        # 1. Handle Missing Values
        missing_before = all_data.isnull().sum().sum()
        # Fill missing numerical values with the median, and categorical with the mode.
        for col in all_data.columns:
            if pd.api.types.is_numeric_dtype(all_data[col]):
                if all_data[col].isnull().any():
                    median_val = all_data[col].median()
                    all_data[col].fillna(median_val, inplace=True)
            else:
                if all_data[col].isnull().any():
                    mode_val = all_data[col].mode()
                    if not mode_val.empty:
                        all_data[col].fillna(mode_val[0], inplace=True)
        missing_after = all_data.isnull().sum().sum()
        preprocessing_summary.append(f"결측치 처리: {missing_before - missing_after}개의 결측치를 각 열의 특성(숫자는 중앙값, 문자는 최빈값)에 따라 채웠습니다.")

        # 2. Correct Data Types
        # Convert '일시' (datetime) column to datetime objects
        if '일시' in all_data.columns:
            try:
                all_data['일시'] = pd.to_datetime(all_data['일시'])
                preprocessing_summary.append("'일시' 열을 날짜/시간 형식으로 변환했습니다.")
            except Exception as e:
                preprocessing_summary.append(f"'일시' 열을 날짜/시간 형식으로 변환하는 데 실패했습니다: {e}")


        # 3. Remove Duplicate Rows
        initial_rows = len(all_data)
        all_data.drop_duplicates(inplace=True)
        removed_duplicates = initial_rows - len(all_data)
        if removed_duplicates > 0:
            preprocessing_summary.append(f"중복 데이터 제거: {removed_duplicates}개의 중복된 행을 제거했습니다.")
        else:
            preprocessing_summary.append("중복 데이터 제거: 중복된 행이 없습니다.")


        # --- Post-processing Info ---
        print("\n--- 전처리 후 데이터 정보 ---")
        all_data.info(verbose=False)
        print(f"최종 데이터 행 수: {len(all_data)}")
        print("\n최종 결측치 수:")
        print(all_data.isnull().sum())


        # 4. Save the preprocessed data to a new Excel file
        output_filename = 'preprocessed_ground_observation.xlsx'
        all_data.to_excel(output_filename, index=False)

        print(f"\n전처리가 완료되었습니다. 결과는 '{output_filename}' 파일에 저장되었습니다.")

        # --- Print Preprocessing Summary ---
        print("\n--- 전처리 요약 ---")
        for i, summary in enumerate(preprocessing_summary, 1):
            print(f"{i}. {summary}")

    except FileNotFoundError:
        print(f"오류: '{data_dir}' 디렉토리를 찾을 수 없습니다. 파일 경로를 확인해주세요.")
    except Exception as e:
        print(f"전처리 중 오류가 발생했습니다: {e}")

if __name__ == '__main__':
    preprocess_ground_observation()
