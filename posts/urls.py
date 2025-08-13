from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_posts, name='lista_posts'),          # Página inicial - lista de posts
    path('post/<int:id>/', views.detalhe_post, name='detalhe_post'),  # Detalhe de um post
]
