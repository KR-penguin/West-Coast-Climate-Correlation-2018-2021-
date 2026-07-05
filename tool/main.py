import xarray as xr

# 파일 열기
ds = xr.open_dataset(r"C:\KoreaPenguin\earth science\R5907070_035.nc", engine="netcdf4")
print(ds)

# 주요 변수 출력
print(ds["TEMP"])  # 수온
print(ds["PSAL"])  # 염분
print(ds["PRES"])  # 압력
