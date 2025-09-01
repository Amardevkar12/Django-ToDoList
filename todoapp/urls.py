from django.urls import path
from .import views

urlpatterns = [
       path('',views.index,name='index'),
       path('add/',views.addpage,name='add'),
       path('show/',views.showpage,name='showpage'),
       path('edit<int:id>/',views.editpage,name='edit'),
       path('delete/<int:id>/',views.deletepage,name='delete'),
]
