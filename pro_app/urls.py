from django.urls import path
from . import views
urlpatterns = [
    path('',views.signup_view,name='signup'),
    path('login/',views.login_view,name='login'),
    path('dashboard/',views.dashboard_view,name='base'),
    path('logout/',views.logout_view,name='logout'),
    path('delete/<int:task_id>/',views.delete_task,name='delete'),
    path('update/<int:task_id>/', views.update_task, name='update_task'),
]
