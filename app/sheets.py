import gspread


gc = gspread.service_account()


sh = gc.open("inventario_tecnologia")


worksheet = sh.sheet1


def obtener_inventario():

    datos = worksheet.get_all_records(head=2)

    return datos