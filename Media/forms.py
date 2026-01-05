from .models import ImageModel,VideoModel,QrMODLE
from django.forms import Form
from django import forms
import logging

log=logging.getLogger(__name__)

class Media_FORM():
 class IMAGE(forms.ModelForm):
   class Meta:
     model=ImageModel
     fields=['Image']
   def save(self, ):
    if self.is_valid():
      image=self.cleaned_data.get('Image')
      IM=ImageModel(Image=image)
      IM.save()
      QR=QrMODLE()
      QR.generatorQR(IM.Image.url)
      return QR
    return None
 class VIDEO(forms.ModelForm):
   class Meta:
     model=VideoModel
     fields=['Video']
     widgets={
       'Video':forms.FileInput(attrs={'accept':'.mov,video/*'})
     }
   def save(self):
    if self.is_valid():
      
      video=self.clean().get('Video')
      VD=VideoModel(Video=video)
      VD.save()
      QR=QrMODLE()
      QR.generatorQR(VD.Video.url)
      return QR 
      
 typesform={
  'image':IMAGE,
  'video':VIDEO
 }
 def __init__(sel,*args,**kwargs):
   super().__init__(*args,**kwargs)
 
 def get_FORM(self,typeform):
    return self.typesform.get(typeform)
 


 def get_FORMS(self):
   return self.typesform