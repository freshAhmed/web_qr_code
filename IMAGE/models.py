from django.db import models
from ..QR_GENERATOR.models import QrMODLE
from pathlib import Path
import uuid
# Create your models here.

def Image_handler(instance,filename):
    instance_id=instance.id
    if instance_id:
        instance_id=-1
    filepath=Path(filename).resolve()
    fname=str(uuid.uuid1())
    ext=filepath.suffix
    return f'Image/{instance_id}/{fname}{ext}'
class IMAGE_MODEL(models.Model,QrMODLE):
    Image=models.ImageField(upload_to=Image_handler,blank=False)