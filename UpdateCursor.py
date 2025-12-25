import arcpy


# shp = r'C:\ArcGIS-Course\LPA-Data\ne_10m_admin_0_countries.shp'
fc = r"C:\ArcGIS-Course\Projects\TestProject\TestProject.gdb\Countries"


arcpy.management.overwriteOutput = True
arcpy.management.AddField(fc,'GDPperPerson','float')

with arcpy.da.UpdateCursor(fc,['NAME','GDP_MD','POP_EST','GDPperPerson']) as cursor:
    for linha in cursor:
        if linha[2] == 0:
            linha[3] = 0
        else:
            linha[0] = linha[0].upper()
            linha[3] = (linha[1]*1000000)/ linha[2]
        if linha[3] >= 10000:
            cursor.deleteRow()
        else:
            cursor.updateRow(linha) # necessário colocar essa linha para funcionar
            print('{0} GDPPP: US${1}'.format(linha[0],int(linha[3])))
        # print(linha[0])

print('\nScript Completed')
