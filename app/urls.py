from django.urls import path 
from . import views 

urlpatterns = [
    path('home/',views.home,name="home"),
    path('signup/',views.signup_view,name="signup"),
    path('login/',views.login_view,name="login"),
    path('logout/',views.logout_view,name="logout"),
    path('dashboard/',views.dashboard_view,name="dashboard"),
    path('admin_dashboard/',views.admin_dashboard_view,name='admin_dashboard'),
    path('testing/',views.testing,name="testing"),
]