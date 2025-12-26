from .models import IMAGE_MODEL
from django.forms import Form





class IMAGE_FORM(Form):
 class Meta:
  model=IMAGE_MODEL
  field=['Image']

