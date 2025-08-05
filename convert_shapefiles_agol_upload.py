import os
import geopandas as gpd
import fiona
import pandas as pd
import datetime
from arcgis.gis import GIS
import zipfile as zp

#Step2: add folder paths
input_gdb = r"C:\Users\srhju\Downloads\ESRITRAINING\GIS AUTOMATION TOOL\Paramatta_data.gdb"
output_folder = r"C:\Users\srhju\Downloads\ESRITRAINING\GIS AUTOMATION TOOL\output_shapefiles"
log_file = r"C:\Users\srhju\Downloads\ESRITRAINING\GIS AUTOMATION TOOL\conversion_log_shp.csv"

#Step3: Connect to AGOL
gis = GIS("https://srhsiddiqui.maps.arcgis.com","srhsiddiqui","Muaazansari@1984")

# Step3: List layers in GDB
layers = fiona.listlayers(input_gdb)
print("Feature Classes found in the geodatabase:")
for fc in layers:
    print(f"- {fc}")

log_entries = []
os.makedirs(output_folder, exist_ok=True)

# Use first folder if available
folders = list(gis.users.me.folders)
target_folder = folders[0] if folders else None

# Step4: Process layers
for layer in layers:
    try:
        print(f"\n🔹 Processing: {layer}")

        # Read feature class
        gdf = gpd.read_file(input_gdb, layer=layer)

        # Export shapefile
        shp_path = os.path.join(output_folder, f"{layer}.shp")
        gdf.to_file(shp_path, driver="ESRI Shapefile")

        # Create zip
        zip_path = os.path.join(output_folder, f"{layer}.zip")
        with zp.ZipFile(zip_path, 'w') as z:
            for ext in ['.shp', '.shx', '.dbf', '.prj', '.cpg']:
                comp = os.path.splitext(shp_path)[0] + ext
                if os.path.exists(comp):
                    z.write(comp, os.path.basename(comp))

        # Define item properties
        props = {
            "title": layer,
            "tags": "automated upload, shapefile, gdb",
            "type": "Shapefile",
            "description": f"Uploaded from {input_gdb} using Python"
        }

        # Check if shapefile item exists
        existing_shp = gis.content.search(f'title:"{layer}" AND owner:{gis.users.me.username} AND type:"Shapefile"', max_items=1)
        if existing_shp:
            item = existing_shp[0]
            print(f"Shapefile '{layer}' already exists → overwriting...")
            try:
                item.update(item_properties=props, data=zip_path)
                print(f"Overwritten shapefile '{layer}'.")
            except Exception as e:
                print(f"Overwrite failed ({e}) → deleting and re-uploading.")
                try:
                    item.delete()
                except:
                    pass
                if target_folder:
                    item = target_folder.add(item_properties=props, file=zip_path)
                else:
                    item = gis.content.add(item_properties=props, data=zip_path)
        else:
            if target_folder:
                item = target_folder.add(item_properties=props, file=zip_path)
                print(f"Uploaded new shapefile '{layer}' to folder '{target_folder.name}'.")
            else:
                item = gis.content.add(item_properties=props, data=zip_path)
                print(f"Uploaded new shapefile '{layer}' to root folder.")

        # Auto-delete any old hosted layers for this feature
        old_services = gis.content.search(f'title:"{layer}" AND owner:{gis.users.me.username} AND type:"Feature Service"', max_items=10)
        for svc in old_services:
            try:
                print(f"Deleting old hosted layer '{svc.title}' ({svc.id})...")
                svc.delete()
            except Exception as del_err:
                print(f"Could not delete old layer '{svc.title}': {del_err}")

        # Publish hosted feature layer with a unique name
        published = None
        try:
            unique_name = f"{layer}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
            publish_params = {"name": unique_name}
            published = item.publish(publish_parameters=publish_params)
            print(f"Published hosted feature layer as '{unique_name}'.")
        except Exception as pub_err:
            print(f"Publishing failed for {layer}: {pub_err}")

        # Logging
        log_entries.append({
            "Layer": layer,
            "Status": "Uploaded + Published" if published else "Uploaded Only",
            "Output_file": shp_path,
            "AGOL_Item_ID": item.id,
            "AGOL_URL": published.url if published else item.homepage
        })

    except Exception as e:
        print(f"Processing failed for {layer}: {e}")
        log_entries.append({
            "Layer": layer,
            "Status": f"Failed: {str(e)}",
            "Output_file": "",
            "AGOL_Item_ID": "",
            "AGOL_URL": ""
        })

# Step5: Export log
pd.DataFrame(log_entries).to_csv(log_file, index=False)
print("\nAll processing completed successfully! Logs saved to:", log_file)