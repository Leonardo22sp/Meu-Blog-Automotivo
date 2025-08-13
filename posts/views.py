from django.shortcuts import render, get_object_or_404
from .models import Post

def lista_posts(request):
    posts = Post.objects.all().order_by('-data_publicacao')
    return render(request, 'posts/lista_posts.html', {'posts': posts})

def detalhe_post(request, id):
    post = get_object_or_404(Post, id=id)
    posts = Post.objects.all().order_by('-data_publicacao')  # Para sidebar
    return render(request, 'posts/detalhe_post.html', {'post': post, 'posts': posts})
