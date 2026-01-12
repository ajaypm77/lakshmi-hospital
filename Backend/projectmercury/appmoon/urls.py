
from django.urls import path,include
from.import views

urlpatterns = [
    
    path('',views.index,name="index"),
    path('department',views.department,name="department"),
    path('register',views.register,name="register"),
    path('login',views.login_view,name="login"),
    path('doctor',views.doctor,name="doctor"),
    path('book',views.bookdata,name="book"),
    path('book1',views.booktable,name="book1"),
]