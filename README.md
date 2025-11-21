"# Delft3D_ERA5" 
# Delft3D_ERA5
# Thessalia Meteo Extractor  
Extract and convert meteorological variables from **NetCDF** files into structured ASCII output formats for further environmental, hydrological, or GIS-based applications.

This tool was developed to process ERA5/WRF-style datasets on a **Cartesian / equidistant grid**, generating output files for temperature, humidity, wind, pressure, precipitation rate, and shortwave radiation. It allows users to specify a date range and automatically handles unit conversions, metadata generation, and NetCDF parsing.

---

## ✨ Features

- ✔️ Reads meteorological fields from NetCDF  
- ✔️ Converts units (°C, mbar, mm/h, W/m², etc.)  
- ✔️ Computes **Relative Humidity** from T2m and Dewpoint  
- ✔️ Extracts a **custom date interval**  
- ✔️ Exports data into standard ASCII `.am*` files  
- ✔️ Preserves spatial metadata (grid size, lat/lon spacing, nodata flags)  
- ✔️ Clean, repeatable processing workflow  

---

## 📂 Repository Structure

