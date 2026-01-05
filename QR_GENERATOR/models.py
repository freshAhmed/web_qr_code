from django.db import models
import pathlib
from helpers.qrgerenator.qr_generator import QRGENERATOR
import logging
import io
from django.core.files.base import ContentFile
log=logging.getLogger(__name__)
import uuid
# Create your models here.


def Qr_image_handler(instance,filename):
  instance_id=instance.id
  
  if  not instance_id:
     instance_id=-1
  filepath=pathlib.Path(filename).resolve()
  fname=str(uuid.uuid1())
  ext=filepath.suffix

  return f'QR_Image/{filename}'
def Image_handler(instance,filename):
  instance_id=instance.id
  if not instance_id:
    instance_id=-1
  
  filepath=pathlib.Path(filename).resolve()
  fname=str(uuid.uuid1())
  ext=filepath.suffix
  return f'QR_IMAGE/{fname}{ext}'  

def video_handler(instance,filename):
  instance_id=instance.id
  if not instance_id:
    instance_id=-1
  
  filepath=pathlib.Path(filename).resolve()
  fname=str(uuid.uuid1())
  ext=filepath.suffix
  return f'video/{fname}{ext}'  



class QrMODLE(models.Model):
    QRImage=models.ImageField(upload_to=Qr_image_handler,blank=False,null=False)
    def generatorQR(self,data):
      qr=QRGENERATOR()
      img_byte_arr=io.BytesIO()
      img=qr.generator_QR(data)
      img.save(img_byte_arr,'png')
      self.QRImage.save('message.png',ContentFile(img_byte_arr.getvalue()),save=True)

    def __str__(self):
     return str(self.QRImage) 