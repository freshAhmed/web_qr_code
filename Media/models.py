from django.db import models
from QR_GENERATOR.models import QrMODLE
import uuid
from pathlib import Path


# Create your models here.

def IMAGE_handler(instance,filename):
  instance_id=instance.id
  if instance_id:
   instance_id=-1

  filepath=Path(filename).resolve()
  ext=filepath.suffix
  fname=str(uuid.uuid1()) 

  return f'IMAGE/{instance_id}/{fname}{ext}'
def Video_handler(instance,filename):
  instance_id=instance.id
  if instance_id:
   instance_id=-1

  filepath=Path(filename).resolve()
  ext=filepath.suffix
  fname=str(uuid.uuid1()) 

  return f'VIDEO/{instance_id}/{fname}{ext}'
 


def pdf_handler(instance,filename):
 instance_id=instance.id
 if instance_id:
  instance_id=-1
 filepath=Path(filename).resolve()
 ext=filepath.suffix
 fname=str(uuid.uuid1)
 return f'PDF/{instance_id}/{fname}{ext}' 
class ImageModel(models.Model):
 Image=models.ImageField(upload_to=IMAGE_handler,blank=False)


class VideoModel(models.Model):
 Video=models.FileField(upload_to=Video_handler,blank=False)


class PdfModel(models.Model):
 Pdf=models.FileField(upload_to=pdf_handler,blank=False)