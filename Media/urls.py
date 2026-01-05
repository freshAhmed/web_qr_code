
from django.urls import path
from .views import Media_views,Home_views
urlpatterns=[
 path('create/<str:typeform>',Media_views),
 path('',Home_views)
]