import qrcode




class QRGENERATOR(qrcode.QRCode):
 def __init__(self,version=1, error_correction=qrcode.ERROR_CORRECT_L,box_size=10,border=4):
  super().__init__(version,error_correction,box_size,border)
  
 def generator_QR(self,data,fill_color=(0,0,0),back_color=(255,255,255)):
  self.add_data(data)
  self.make(fit=True)
  return self.make_image(back_color=back_color,fill_color=fill_color)
 