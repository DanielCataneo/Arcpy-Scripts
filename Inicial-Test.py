import arcpy

# fc = r"C:\ArcGIS-Course\LPA-Data\ne_10m_admin_0_countries.shp"

def print_message(msg):
    print(msg)
    arcpy.AddMessage(msg)

# fc = feature class

# Para permitir a sobreescrita de arquivos
arcpy.env.overwriteOutput = True

# Criando um arquivo com os comandos para salvar os shapes
arcpy.env.workspace = r"C:\ArcGIS-Course\LPA-Data\Sample.gdb"

# GetParameterAsText --> para usar esse script dentro do arcgisPro
fc = arcpy.GetParameterAsText(0)
if fc =="":
    fc = r"C:\ArcGIS-Course\LPA-Data\ne_10m_admin_0_countries.shp"

numCountries = arcpy.GetCount_management(fc)
print_message(f'{fc} contém {numCountries} polygons')

##arcpy.CreateFileGDB_management(r"C:\ArcGIS-Course\LPA-Data","Sample")
##arcpy.Select_analysis(fc,'Libya',"NAME='Libya'")

print_message('Script completed!')

