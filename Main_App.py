import wx
from giao_dien.giao_dien_main import *

app = wx.App()
frame = wx.Frame(None, title = "Bài thi", size = (650, 600), pos = (500, 200))
panel = PanelBai_thi(frame)

panel.listctrl_cd.InsertColumn(0, "ID", wx.LIST_FORMAT_LEFT, 70)
panel.listctrl_cd.InsertColumn(1, "Mã số", wx.LIST_FORMAT_LEFT, 100)
panel.listctrl_cd.InsertColumn(2, "Chủ đề", wx.LIST_FORMAT_LEFT, 150)
panel.listctrl_cd.InsertColumn(3, "Tên ca sĩ", wx.LIST_FORMAT_LEFT, 150)

frame.Show()
app.MainLoop()