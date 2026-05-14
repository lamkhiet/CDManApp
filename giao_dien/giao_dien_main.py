# -*- coding: utf-8 -*-

###########################################################################
## Python code generated with wxFormBuilder (version 3.10.1-0-g8feb16b3)
## http://www.wxformbuilder.org/
##
## PLEASE DO *NOT* EDIT THIS FILE!
###########################################################################

import wx
import wx.xrc

from thu_vien.xl_chung import *
from thu_vien.c_CD import *

###########################################################################
## Class PanelBai_thi
###########################################################################

class PanelBai_thi ( wx.Panel ):

    def __init__( self, parent, id = wx.ID_ANY, pos = wx.DefaultPosition, size = wx.Size( 650,500 ), style = wx.TAB_TRAVERSAL, name = wx.EmptyString ):
        wx.Panel.__init__ ( self, parent, id = id, pos = pos, size = size, style = style, name = name )

        bSizer1 = wx.BoxSizer( wx.VERTICAL )

        self.m_staticText1 = wx.StaticText( self, wx.ID_ANY, u"Thêm thông tin CD", wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText1.Wrap( -1 )

        self.m_staticText1.SetFont( wx.Font( 15, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD, False, wx.EmptyString ) )
        self.m_staticText1.SetForegroundColour( wx.SystemSettings.GetColour( wx.SYS_COLOUR_HIGHLIGHT ) )

        bSizer1.Add( self.m_staticText1, 0, wx.ALIGN_CENTER|wx.ALL, 5 )

        gbSizer1 = wx.GridBagSizer( 0, 0 )
        gbSizer1.SetFlexibleDirection( wx.BOTH )
        gbSizer1.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

        self.m_bitmap1 = wx.StaticBitmap( self, wx.ID_ANY, wx.Bitmap( u"images/Bia_CD.jpg", wx.BITMAP_TYPE_ANY ), wx.DefaultPosition, wx.DefaultSize, 0 )
        gbSizer1.Add( self.m_bitmap1, wx.GBPosition( 0, 0 ), wx.GBSpan( 6, 1 ), wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 5 )

        self.m_staticText2 = wx.StaticText( self, wx.ID_ANY, u"Mã số CD:", wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText2.Wrap( -1 )

        gbSizer1.Add( self.m_staticText2, wx.GBPosition( 0, 1 ), wx.GBSpan( 1, 1 ), wx.ALIGN_RIGHT|wx.ALL, 5 )

        self.m_staticText3 = wx.StaticText( self, wx.ID_ANY, u"Tên CD:", wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText3.Wrap( -1 )

        gbSizer1.Add( self.m_staticText3, wx.GBPosition( 1, 1 ), wx.GBSpan( 1, 1 ), wx.ALIGN_RIGHT|wx.ALL, 5 )

        self.m_staticText4 = wx.StaticText( self, wx.ID_ANY, u"Tên ca sĩ:", wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText4.Wrap( -1 )

        gbSizer1.Add( self.m_staticText4, wx.GBPosition( 2, 1 ), wx.GBSpan( 1, 1 ), wx.ALIGN_RIGHT|wx.ALL, 5 )

        self.m_staticText5 = wx.StaticText( self, wx.ID_ANY, u"Số bài hát:", wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText5.Wrap( -1 )

        gbSizer1.Add( self.m_staticText5, wx.GBPosition( 3, 1 ), wx.GBSpan( 1, 1 ), wx.ALIGN_RIGHT|wx.ALL, 5 )

        self.m_staticText6 = wx.StaticText( self, wx.ID_ANY, u"Giá thành:", wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText6.Wrap( -1 )

        gbSizer1.Add( self.m_staticText6, wx.GBPosition( 4, 1 ), wx.GBSpan( 1, 1 ), wx.ALIGN_RIGHT|wx.ALL, 5 )

        self.txtMa_cd = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.txtMa_cd.SetMinSize( wx.Size( 250,-1 ) )

        gbSizer1.Add( self.txtMa_cd, wx.GBPosition( 0, 2 ), wx.GBSpan( 1, 1 ), wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 5 )

        self.txtTen_cd = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.txtTen_cd.SetMinSize( wx.Size( 250,-1 ) )

        gbSizer1.Add( self.txtTen_cd, wx.GBPosition( 1, 2 ), wx.GBSpan( 1, 1 ), wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 5 )

        self.txtTen_ca_si = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.txtTen_ca_si.SetMinSize( wx.Size( 250,-1 ) )

        gbSizer1.Add( self.txtTen_ca_si, wx.GBPosition( 2, 2 ), wx.GBSpan( 1, 1 ), wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 5 )

        self.txtSo_bai_hat = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.txtSo_bai_hat.SetMinSize( wx.Size( 250,-1 ) )

        gbSizer1.Add( self.txtSo_bai_hat, wx.GBPosition( 3, 2 ), wx.GBSpan( 1, 1 ), wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 5 )

        self.txtGia_thanh = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.txtGia_thanh.SetMinSize( wx.Size( 250,-1 ) )

        gbSizer1.Add( self.txtGia_thanh, wx.GBPosition( 4, 2 ), wx.GBSpan( 1, 1 ), wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 5 )

        self.btnDoc_ds_cd = wx.Button( self, wx.ID_ANY, u"Đọc danh sách CD", wx.DefaultPosition, wx.DefaultSize, 0 )
        self.btnDoc_ds_cd.SetFont( wx.Font( wx.NORMAL_FONT.GetPointSize(), wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD, False, wx.EmptyString ) )

        gbSizer1.Add( self.btnDoc_ds_cd, wx.GBPosition( 5, 1 ), wx.GBSpan( 1, 1 ), wx.ALL, 5 )

        self.btnThem = wx.Button( self, wx.ID_ANY, u"Thêm", wx.DefaultPosition, wx.DefaultSize, 0 )
        self.btnThem.SetFont( wx.Font( wx.NORMAL_FONT.GetPointSize(), wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD, False, wx.EmptyString ) )

        gbSizer1.Add( self.btnThem, wx.GBPosition( 5, 2 ), wx.GBSpan( 1, 1 ), wx.ALL, 5 )

        self.listctrl_cd = wx.ListCtrl( self, wx.ID_ANY, wx.DefaultPosition, wx.Size( 500,200 ), wx.LC_REPORT )
        gbSizer1.Add( self.listctrl_cd, wx.GBPosition( 6, 0 ), wx.GBSpan( 1, 3 ), wx.ALIGN_CENTER_HORIZONTAL|wx.ALL, 5 )


        bSizer1.Add( gbSizer1, 1, wx.EXPAND, 5 )


        self.SetSizer( bSizer1 )
        self.Layout()

        # Connect Events
        self.btnDoc_ds_cd.Bind( wx.EVT_BUTTON, self.btnDoc_ds_cd_click )
        self.btnThem.Bind( wx.EVT_BUTTON, self.btnThem_click )

    def __del__( self ):
        pass


    # Virtual event handlers, override them in your derived class
    def btnDoc_ds_cd_click( self, event ):
        self.listctrl_cd.DeleteAllItems()
        
        cd = CD(duong_dan_ql_cd)
        ds_ket_qua = cd.doc_danh_sach_cd()
        index = 0
        for ket_qua in ds_ket_qua:
            self.listctrl_cd.InsertItem(index, str(ket_qua[0]))
            self.listctrl_cd.SetItem(index, 1, ket_qua[1])
            self.listctrl_cd.SetItem(index, 2, ket_qua[2])
            self.listctrl_cd.SetItem(index, 3, ket_qua[3])

    def btnThem_click( self, event ):
        ma_so_cd = self.txtMa_cd.GetValue()
        ten_cd = self.txtTen_cd.GetValue()
        ca_si = self.txtTen_ca_si.GetValue()
        so_bai_hat = self.txtSo_bai_hat.GetValue()
        gia_thanh = self.txtGia_thanh.GetValue()
        
        if ma_so_cd == "" or ten_cd == "" or ca_si == "" or so_bai_hat == "" or gia_thanh == "":
            wx.MessageBox("Dữ liệu chưa đầy đủ, vui lòng bổ sung", "Thông báo", wx.OK | wx.ICON_ERROR)
            return
        
        cd = CD(duong_dan_ql_cd)
        ket_qua = cd.them_cd(ma_so_cd, ten_cd, ca_si, so_bai_hat, gia_thanh)
        if ket_qua != 0:
            self.txtMa_cd.SetValue("")
            self.txtTen_cd.SetValue("")
            self.txtTen_ca_si.SetValue("")
            self.txtSo_bai_hat.SetValue("")
            self.txtGia_thanh.SetValue("")
            wx.MessageBox("Thêm dữ liệu thành công", "Thông báo", wx.OK | wx.ICON_INFORMATION)
        else:
            wx.MessageBox("Thêm dữ liệu thất bại", "Thông báo", wx.OK | wx.ICON_ERROR)