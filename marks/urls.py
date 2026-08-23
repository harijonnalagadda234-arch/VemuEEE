from django.urls import path

from .views import enter_marks


urlpatterns = [

    path(
        "enter/",
        enter_marks,
        name="enter_marks"
    ),

]