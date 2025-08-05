from django.urls import path
from . import views

urlpatterns = [
    path('', views.Login, name='testerApplication'),
    path('Login/', views.Login, name='testerApplication'),
    path('Register/', views.Register, name='testerApplication'),
    path('MyHistories/', views.MyHistories, name='testerApplication'),
    path('AddNewAccounts/', views.AddNewAccounts, name='testerApplication'),
    path('Logout/', views.Logout, name='testerApplication'),
    path('LoginOperation/', views.LoginOperation, name='testerApplication'),
    path('Login/LoginOperation/', views.LoginOperation, name='testerApplication'),
    path('Register/Register_Request', views.Register_Request, name='testerApplication'),
    path('AddNewAccounts/AddingAccount', views.AddingAccount, name='testerApplication'),
    path('RemoveAccount/<int:num>/', views.RemoveAccount, name='testerApplication'),
]