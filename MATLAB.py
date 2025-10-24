import scipy.io as sio
import numpy as np
import pandas as pd
from openpyxl import Workbook

# Load the matlab file :
path = r"C:\Users\Wijdan\OneDrive - just.edu.jo\Desktop\SESAME\Code Python\Compersion_IAXD_Ph\BPMx_BPMy_2025-10-07_09-26-00.mat"
mat = sio.loadmat(path)

# Extract data from MATLAB structures:
D1 = mat['Data1'][0, 0]   # X data
D2 = mat['Data2'][0, 0]   # Y data

X = D1['Data'][()].flatten()   # X positions in mm
Y = D2['Data'][()].flatten()   # Y positions in mm

DeviceList = D1['DeviceList'][()]
cell = DeviceList[:, 0].astype(int)
bpm_id = DeviceList[:, 1].astype(int)

# Compute derived quantities :
r_mm = np.sqrt(X**2 + Y**2)                 # Radial distance
theta_rad = np.arctan2(Y, X)               # Angle in radians
theta_mrad = theta_rad * 1000.0            # Convert to milliradians

# Combine all results into a single DataFrame :
df = pd.DataFrame({
    "Cell": cell,
    "BPM_ID": bpm_id,
    "X_mm": X,
    "Y_mm": Y,
    "r_mm": r_mm,
    "theta_rad": theta_rad,
    "theta_mrad": theta_mrad
}).sort_values(["Cell", "BPM#"]).reset_index(drop=True)

# Save results to Excel file :
output_path = r"C:\Users\Wijdan\OneDrive - just.edu.jo\Desktop\SESAME\Code Python\Compersion_IAXD_Ph\BPM_angles_analysis.xlsx"
wb = Workbook()
ws = wb.active
ws.title = "BPM_Angles"

# Write headers :
ws.append(list(df.columns))

# Write data rows :
for _, row in df.iterrows():
    ws.append(row.tolist())


# save file in the output path :
wb.save(output_path)
print(" DONE : ", output_path)
print (theta_rad)