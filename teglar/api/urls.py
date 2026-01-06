from django.urls import path
from .views import TegListCreate, TegRetrieveUpdateDelete

urlpatterns = [
    path("api/teglar/", TegListCreate.as_view()),
    path("api/teglar/<int:pk>/", TegRetrieveUpdateDelete.as_view()),
]