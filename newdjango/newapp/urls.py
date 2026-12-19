from django.urls import path
from . import views
urlpatterns = [
    path("home/",views.home,name="startpage"),
    path("two/",views.second,name="newpage"),
    path("for/",views.third,name="forloop"),
    path("form/",views.fourth,name="formpage"),
    path('edit/<int:id>/', views.edit, name='edit'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('',views.register,name="signup"),
    path('login/',views.user_login,name='login'),
    path('logout/',views.user_logout,name='logout')
]