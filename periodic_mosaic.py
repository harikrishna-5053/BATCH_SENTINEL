'''import os
import re
import calendar
from collections import defaultdict
from datetime import datetime
from osgeo import gdal

gdal.UseExceptions()


def create_periodic_mosaics(output_root):
    
    groups = defaultdict(list)

    # ---------------------------------------------------
    # Find every NDVI TIFF
    # ---------------------------------------------------

    for root, dirs, files in os.walk(output_root):

        for file in files:

            if not file.endswith("_NDVI.tif"):
                continue

            match = re.search(r"(\d{8})T", file)

            if match is None:
                continue

            date = datetime.strptime(match.group(1), "%Y%m%d")

            year = date.year
            month = date.month
            day = date.day

            if day <= 10:
                interval = "01_10"

            elif day <= 20:
                interval = "11_20"

            else:
                last_day = calendar.monthrange(year, month)[1]
                interval = f"21_{last_day}"

            key = (year, month, interval)

            groups[key].append(os.path.join(root, file))

    # ---------------------------------------------------
    # Create mosaics
    # ---------------------------------------------------

    mosaic_root = os.path.join(output_root, "MOSAIC")

    os.makedirs(mosaic_root, exist_ok=True)

    for (year, month, interval), tif_list in sorted(groups.items()):

        month_name = calendar.month_name[month].upper()

        save_folder = os.path.join(
            mosaic_root,
            str(year),
            month_name
        )

        os.makedirs(save_folder, exist_ok=True)

        output_file = os.path.join(
            save_folder,
            f"{interval}_{month_name}_{year}_NDVI_MOSAIC.tif"
        )

        print("\n=======================================")
        print("Creating Mosaic")
        print("---------------------------------------")
        print("Period :", interval)
        print("Tiles  :", len(tif_list))
        print(output_file)

        gdal.Warp(
            destNameOrDestDS=output_file,
            srcDSOrSrcDSTab=tif_list,

            format="GTiff",

            srcNodata=-9999,
            dstNodata=-9999,

            resampleAlg="bilinear",

            multithread=True,

            creationOptions=[
                "COMPRESS=LZW",
                "TILED=YES",
                "BIGTIFF=YES"
            ]
        )

        print("Done.")'''