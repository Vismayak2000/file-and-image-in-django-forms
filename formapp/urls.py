from django.urls import  path

from formapp import views

urlpatterns = [
    path('',views.upload_view,name='upload_view'),
    path('viewpage',views.viewpage,name='viewpage'),
    path('edit/<int:pk>/', views.edit_upload, name='edit_upload'),
    path('delete/<int:pk>/', views.delete_upload, name='delete_upload'),

]
