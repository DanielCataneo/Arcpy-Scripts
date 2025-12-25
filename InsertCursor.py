import arcpy

arcpy.env.overwriteOutput = True    
fgdb = r'C:\ArcGIS-Course\Projects\TestProject\TestProject.gdb'
tableName = 'TestTable'
fgdbTable = r'{0}\{1}'.format(fgdb,tableName)
arcpy.management.CreateTable(fgdb,tableName)
arcpy.management.AddField(fgdbTable,'TextField','text',field_length =5)
arcpy.management.AddField(fgdbTable,'IntField','SHORT')
arcpy.management.AddField(fgdbTable,'FloatField','FLOAT')

fieldList = ['TextField','IntField','FloatField']
cursor = arcpy.da.InsertCursor(fgdbTable,fieldList)
cursor.insertRow(['A',1,0.0])
cursor.insertRow(['B',2,5.5])
cursor.insertRow(['C',3,9.9])
del cursor

with arcpy.da.SearchCursor(fgdbTable,fieldList) as cursor:
    for linha in cursor:
        print(linha)

print('\nScript Completed')



