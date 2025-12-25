import arcpy

data_path = r"C:\ArcGIS-Automacao\Projeto_Automacao\Projeto_Automacao.gdb\LIG_OS"
desc = arcpy.Describe(data_path)
print('Describing {0}...'.format(data_path))
print('Name: ', desc.name)
print('DataType: ', desc.dataType)
print('CatalogPath: ', desc.catalogPath)

for child in desc.children:
    if hasattr(child,'shapeType'):
        print('{0} is a {1} of shapeType {2}'.format(child.name,child.dataType,
                                                     child.shapeType))
    else:
        print('{0} is a {1}'.format(child.name,child.dataType,
                                                     ))
    print( 'and Fields:')
    for f in child.fields:
        print('     {0} of type {1}'.format(f.name,f.type)) 

print('\nScript completed')
