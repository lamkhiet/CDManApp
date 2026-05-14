from thu_vien.c_Database import *

class CD(Database):
    def __init__(self, path_db):
        Database.__init__(self, path_db)
        
    def doc_danh_sach_cd(self):
        chuoi_sql = "SELECT * FROM CD"
        danh_sach = Database.get_all(self, chuoi_sql)
        return danh_sach
    
    def them_cd(self, Maso, ten_cd, ca_si, so_bai_hat, gia_thanh):
        sql_kiem_tra = "SELECT * FROM CD WHERE Maso = ?"
        kiem_tra = Database.get_all(self, sql_kiem_tra, (Maso,))
        if len(kiem_tra) != 0:
            ket_qua = 0
        else:
            chuoi_sql = "INSERT INTO CD(Maso, Ten_cd, Ca_si, So_bai_hat, Gia_thanh) VALUES(?, ?, ?, ?, ?)"
            ket_qua = Database.execute_q(self, chuoi_sql, (Maso, ten_cd, ca_si, so_bai_hat, gia_thanh))
        return ket_qua
        