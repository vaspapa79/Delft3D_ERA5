import numpy as np
import netCDF4 as nc
import datetime

# === 1️⃣  File name ===
ncfile = 'Thessalia_SEP_2023_cartesian.nc'   # << Change if needed

# === 2️⃣  Define your extraction period ===
start_date = '2023-09-01'
end_date = '2023-09-30'

# === 3️⃣  Compute epoch for valid_time ===
epoch_valid = datetime.datetime(1970, 1, 1)
start_time_sec = (datetime.datetime.strptime(start_date, '%Y-%m-%d') - epoch_valid).total_seconds()
end_time_sec = (datetime.datetime.strptime(end_date, '%Y-%m-%d') - epoch_valid).total_seconds() + 24 * 3600

# === 4️⃣  Open NetCDF ===
dataset = nc.Dataset(ncfile)

# Read coordinate variables
longitude = dataset.variables['longitude'][:]
latitude = dataset.variables['latitude'][:]

# ✅ Read valid_time (in seconds since 1970-01-01)
valid_time = dataset.variables['valid_time'][:]

# === 5️⃣  Read meteorological variables ===
u10 = dataset.variables['u10'][:]
v10 = dataset.variables['v10'][:]
mslpressure = dataset.variables['msl'][:] / 100  # Pa to mbar
surfpressure = dataset.variables['sp'][:] / 100  # Pa to mbar
tcc = dataset.variables['tcc'][:]
t2m = dataset.variables['t2m'][:] - 273.15  # K to °C
d2m = dataset.variables['d2m'][:] - 273.15  # K to °C
avg_snswrf = dataset.variables['avg_snswrf'][:]
tp = dataset.variables['tp'][:] * 1000  # m to mm
avg_tprate = dataset.variables['avg_tprate'][:] * 3600  # kg m-2 s-1 to mm/h

# === 6️⃣  Compute relative humidity ===
RH = 100 * (np.exp((17.625 * d2m) / (243.04 + d2m)) / np.exp((17.625 * t2m) / (243.04 + t2m)))

# === 7️⃣  Output file metadata ===
FileVersion = '1.03'
filetype = 'meteo_on_equidistant_grid'
NODATA_value = -999.000
n_cols = len(longitude)
n_rows = len(latitude)
grid_unit = 'm'
x_llcenter = np.min(longitude)
y_llcenter = np.min(latitude)
dx = abs(longitude[1] - longitude[0])
dy = abs(latitude[1] - latitude[0])
n_quantity = 1

# === 8️⃣  Organize data ===
datacell = []
for i in range(len(valid_time)):
    datacell.append([
        valid_time[i], t2m[i], RH[i], surfpressure[i], u10[i], v10[i], tcc[i], avg_tprate[i], avg_snswrf[i]
    ])

# Sort by valid_time (should be sorted already, but safe!)
datacell = sorted(datacell, key=lambda x: x[0])

# === 9️⃣  Define output files ===
output_files = [
    ('air_temperature.amt', 'air_temperature', 'Celsius', 1),
    ('relative_humidity.amr', 'relative_humidity', '%', 2),
    ('air_pressure.amp', 'air_pressure', 'mbar', 3),
    ('x_wind.amu', 'x_wind', 'm s-1', 4),
    ('y_wind.amv', 'y_wind', 'm s-1', 5),
    ('cloudiness.amc', 'cloudiness', '%', 6),
    ('precipitation.ampr', 'precipitation', 'mm/h', 7),
    ('sw_radiation_flux.ams', 'sw_radiation_flux', 'W/m2', 8)
]

# === 🔟  Write output files ===
for filename, quantity, unit, idx in output_files:
    with open(filename, 'w') as file:
        file.write(f"FileVersion = {FileVersion}\n")
        file.write(f"filetype = {filetype}\n")
        file.write(f"NODATA_value = {NODATA_value}\n")
        file.write(f"n_cols = {n_cols}\n")
        file.write(f"n_rows = {n_rows}\n")
        file.write(f"grid_unit = {grid_unit}\n")
        file.write(f"x_llcenter = {x_llcenter:.2f}\n")
        file.write(f"y_llcenter = {y_llcenter:.2f}\n")
        file.write(f"dx = {dx:.2f}\n")
        file.write(f"dy = {dy:.2f}\n")
        file.write(f"n_quantity = {n_quantity}\n")
        file.write(f"quantity1 = {quantity}\n")
        file.write(f"unit1 = {unit}\n")

        for row in datacell:
            # Check if in desired range
            if start_time_sec <= row[0] <= end_time_sec:
                # Convert to hours since start_date
                hours_since_start = (row[0] - start_time_sec) / 3600
                file.write(f"TIME = {hours_since_start:.3f} hours since {start_date} 00:00:00 +00:00\n")
                np.savetxt(file, row[idx], fmt='%.3f', delimiter='\t')

# === ✅  Close file ===
dataset.close()
