from .forms import PostForm
from .models import Topic, Post
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.template.defaultfilters import date
from django.urls import reverse

# Create your views here.

def show_post(request):
    return render(request, 'post_list.html')

def posts_api(request):
    q = request.GET.get('query', '').strip()
    topic = request.GET.get('topic', '').strip()
    page = request.GET.get('page', 1)
    posts = Post.objects.prefetch_related('topics').order_by('-created_at', '-pk')

    if q:
        posts = posts.filter(
            Q(title__icontains=q) |
            Q(content__icontains=q) |
            Q(topics__name__icontains=q)
        )

    if topic:
        posts = posts.filter(topics__name=topic)

    # Pagination
    paginator = Paginator(posts.distinct(), 10)
    page_obj = paginator.get_page(page)

    data = []
    for post in page_obj:
        data.append({
            'title': post.title,
            'url': reverse('blog:post', args=[post.slug]),
            'thumbnail': post.thumbnail.url if post.thumbnail else None,
            'date': date(post.created_at, 'd F Y'),
            'author': post.get_created_by_display(),
            'topics': [t.name for t in post.topics.all()],
        })

    return JsonResponse({
        'posts': data,
        'topics': list(Topic.objects.values_list('name', flat=True)),
        'page': page_obj.number,
        'total_pages': paginator.num_pages,
    })

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)

    return render(request, 'post.html', {
        'post': post,
        'url': request.build_absolute_uri(request.path),
        'thumbnail': request.build_absolute_uri(post.thumbnail.url) if post.thumbnail else None,
    })

def login_user(request):
    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('blog:post_list')

    return render(request, 'login.html', {'form': form})

def logout_user(request):
    logout(request)
    return redirect('blog:post_list')

@login_required(login_url='/login/')
def create_post(request):
    if not request.user.is_superuser:
        raise PermissionDenied

    form = PostForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
            form.save()
            return redirect('blog:post_list')

    return render(request, 'post_form.html', {'form': form})

@login_required(login_url='/login/')
def update_post(request, pk):
    if not request.user.is_superuser:
        raise PermissionDenied

    post = get_object_or_404(Post, pk=pk)
    form = PostForm(request.POST or None, request.FILES or None, instance=post)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('blog:post', slug=post.slug)

    return render(request, 'post_form.html', {'form': form, 'post': post})

@login_required(login_url='/login/')
def delete_post(request, pk):
    if not request.user.is_superuser:
        raise PermissionDenied

    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
        return redirect('blog:post_list')

    return render(request, 'post_delete_confirm.html', {'post': post})