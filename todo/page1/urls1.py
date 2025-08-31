from django.urls import path
from . import views
urlpatterns = [
    path("" , views.page2_web , name = "page2"),
     path("delete/<int:task_id>/", views.delete_task, name="delete_task")
]
