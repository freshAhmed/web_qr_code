from django.shortcuts import render
import logging
from django.http import Http404
from django.contrib import messages
from .forms import Media_FORM
log=logging.getLogger(__name__)
# Create your views here.
def Media_views(request,typeform):
   
    context={}
    form=Media_FORM().get_FORM(typeform)
    context['form']=form((request.POST or None),request.FILES or None) if form else None
    if not context['form'] : 
     messages.error(request,f'we dont suport this type {typeform} of media ')
     context={}
     context['forms']= list(Media_FORM().get_FORMS().keys())
     return render(request,'base.html',context) 
    context['formtype']=typeform
    if request.method=='POST':
     QR_IMAGE=context['form'].save() 
     context['QRIMAGE']=QR_IMAGE.QRImage
     return render (request,'response_api/detail_QR.html',context)
    return render(request,'generator_QR.html',context)


def Home_views(request):
   context={}
   context['forms']=list(Media_FORM().get_FORMS().keys())
   return render(request,'base.html',context)