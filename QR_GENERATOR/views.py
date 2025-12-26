from django.shortcuts import render,redirect
from helpers.qrgerenator.qr_generator import QRGENERATOR
# from .forms import QRFORM
# from .models import QrMODLE
from django.db.models import Q
from django.core.files.uploadedfile import UploadedFile
from django.core.files.images import ImageFile
from helpers.qrgerenator.qr_generator import QRGENERATOR
import logging

log=logging.getLogger(__name__)
forms=[]
# Create your views here.
def home_QR_view(request,type_form):
   # form =QRFORM()
   if type_form in forms:
     form=forms.get(type_form)
   context={
      'titlePage':'home',
      
   }
   return render(request,'base.html',context)





def generate_Qr_view(request):
   # form =QRFORM((request.POST or None),request.FILES or None)
   # qr=QRGENERATOR()


   # if request.method =="POST":
   #    if form.is_valid():
 
   #     cleandata=form.clean()
   #    #  QR=QrMODLE(text=cleandata.get('text'),image=cleandata.get('image'),video=cleandata.get('video')
   #    #              )
   #    #  QR.save()
   #    #  data=QrMODLE.objects.filter(Q(pk=QR.id))[0] if len(QrMODLE.objects.filter(Q(pk=QR.id)))>0 else None
       
   #     if data:
   #      if data.image:
   #       QR.generatorQR(data.image.url)
   #      elif data.video:
   #       QR.generatorQR(data.video.url)
          
   #     return render(request,'response_api/detail_QR.html',{
   #       "QRIMAGE":QR.QRImage,
   #     })
   return render(request,'generator_QR.html',{})

def get_QR_view(request):
   return render(request,'base.html',{})

def delete_QR_view(request):
   return render(request,'base.html',{})


