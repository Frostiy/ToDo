
from django.contrib import admin
from django.urls import path
from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', Home),
    path('studentlar/', Studentlarview),
    path('rejalar/', Rejalarview),
    path('bajarilmaganrejalar/', Bajarilmagan_rejaview),
    path('kamidakurs/', Kamidakursview),
    path('reja/<int:reja_id>/delete', Rejaochirishview),
    path('studentlar/katta', Studentkatta),
    path('student/<int:student_id>/', Studentinfoview)

]
