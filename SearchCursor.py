import arcpy

shp = r"C:\ArcGIS-Automacao\Projeto_Automacao\Projeto_Automacao.gdb\LIG_OS"

# Retorna uma lista de objects representando os campos dentro de um shape
# print(arcpy.ListFields(shp))

# print([field.name for field in arcpy.ListFields(shp)])

# Utilizando o Searchcursor
##with arcpy.da.SearchCursor(shp,'*','OBJECTID<10') as cursor:
##    for linha in cursor:
##        print(linha) # Pode usar [0] para puxar somente uma coluna

lines_list = []
with arcpy.da.SearchCursor(shp,['OBJECTID']) as cursor:
    for linha in cursor:
        lines_list.append(linha[0])

print(lines_list[0:3])
print(len(lines_list))

# Método mais rápido
line_list = [linha[0] for row in arcpy.da.SearchCursor(shp,['OBJECTID'])]
print(lines_list[0:5])
print(len(lines_list))

# Utilizando SearchCursor para criar um dictionary com compressão de dict
ObjectIdDict = {linha[0]:linha[1] for linha in arcpy.da.SearchCursor(
    shp,['OBJECTID','ID_PDE'], 'OBJECTID<5')}

print(ObjectIdDict)
print(ObjectIdDict[2])

print('\nScript Completed')
